from contextlib import asynccontextmanager
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import HTMLResponse
from temporalio.client import Client

from cos import agent, db
from cos.config import QUEUE, settings
from cos.domain import ChatRequest, TaskRequest


@asynccontextmanager
async def lifespan(app):
    app.state.temporal = await Client.connect(settings.temporal_address)
    await db.execute("SELECT 1")
    yield
    await db.engine.dispose()


app = FastAPI(title="Personal COS", lifespan=lifespan)
app.add_middleware(
    TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "testserver"]
)


@app.middleware("http")
async def local_origin(request: Request, call_next):
    from fastapi.responses import JSONResponse

    if request.method not in ("GET", "HEAD", "OPTIONS"):
        origin = request.headers.get("origin")
        if origin and origin not in ("http://localhost:8000", "http://127.0.0.1:8000"):
            return JSONResponse({"detail": "Origin rejected"}, status_code=403)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/ready")
async def ready(request: Request):
    await db.execute("SELECT 1")
    if not await request.app.state.temporal.service_client.check_health():
        raise HTTPException(503, "Temporal unavailable")
    return {"status": "ready"}


@app.get("/", response_class=HTMLResponse)
async def home():
    return (Path(__file__).parent / "ui.html").read_text()


@app.get("/health")
async def health():
    return {"status": "ok", "mode": settings.mode}


@app.get("/inbox")
async def inbox():
    return await db.execute("SELECT * FROM inbox ORDER BY created_at DESC LIMIT 100")


@app.get("/tasks")
async def tasks():
    return await db.execute("SELECT * FROM tasks ORDER BY execute_at LIMIT 100")


@app.post("/cycle", status_code=202)
async def cycle(request: Request):
    c = request.app.state.temporal
    key = str(uuid4())
    await c.start_workflow(
        "CycleWorkflow", "Review priorities and risks", id=key, task_queue=QUEUE
    )
    return {"workflow_id": key}


@app.post("/tasks", status_code=202)
async def schedule(req: TaskRequest, request: Request):
    now = datetime.now(UTC)
    if not now < req.execute_at < now + timedelta(days=30):
        raise HTTPException(422, "Task must be within the next 30 days")
    c = request.app.state.temporal
    key = str(uuid4())
    await c.start_workflow(
        "TaskWorkflow",
        {"id": key, **req.model_dump(mode="json")},
        id=key,
        task_queue=QUEUE,
    )
    return {"workflow_id": key}


@app.post("/chat")
async def chat(req: ChatRequest):
    answer = await agent.chat(req.message)
    await db.execute(
        "INSERT INTO messages(id,role,body) VALUES (:id,:role,:body)",
        id=str(uuid4()),
        role="user",
        body=req.message,
    )
    await db.execute(
        "INSERT INTO messages(id,role,body) VALUES (:id,:role,:body)",
        id=str(uuid4()),
        role="assistant",
        body=answer,
    )
    return {"answer": answer}


from .boundary import Boundary

app.add_middleware(Boundary)
