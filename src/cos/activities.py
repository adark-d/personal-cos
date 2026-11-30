from temporalio import activity

from cos import agent, db
from cos.policy import validate


@activity.defn
async def plan(args: dict) -> dict:
    key = args["id"]
    rows = await db.execute("SELECT payload FROM decisions WHERE id=:id", id=key)
    if rows:
        return rows[0]["payload"]
    decision = validate(await agent.decide(await agent.observe(), args["objective"]))
    await db.execute(
        "INSERT INTO decisions(id,payload) VALUES (:id,CAST(:payload AS jsonb)) ON CONFLICT DO NOTHING",
        id=key,
        payload=decision.model_dump_json(),
    )
    return (await db.execute("SELECT payload FROM decisions WHERE id=:id", id=key))[0][
        "payload"
    ]


@activity.defn
async def notify(args: dict):
    await db.execute(
        "INSERT INTO inbox(id,body) VALUES (:id,:body) ON CONFLICT DO NOTHING",
        id=args["id"],
        body=args["body"],
    )


@activity.defn
async def save_task(args: dict):
    from datetime import datetime

    await db.execute(
        "INSERT INTO tasks(id,objective,execute_at) VALUES (:id,:objective,:when) ON CONFLICT DO NOTHING",
        id=args["id"],
        objective=args["objective"],
        when=datetime.fromisoformat(args["execute_at"]),
    )


@activity.defn
async def finish(args: dict):
    await db.execute(
        "UPDATE tasks SET status=:status,result=:result WHERE id=:id",
        id=args["id"],
        status=args["status"],
        result=args.get("result"),
    )
