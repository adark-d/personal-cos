"""Run against the local API and real worker after setup."""

import asyncio
from datetime import UTC, datetime, timedelta

import httpx


async def main():
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8000", timeout=10) as c:
        for path in ("/health", "/ready"):
            (await c.get(path)).raise_for_status()
        r = await c.post("/chat", json={"message": "What is blocked?"})
        r.raise_for_status()
        assert r.json()["answer"]
        r = await c.post(
            "/tasks",
            json={
                "objective": "Smoke follow-up",
                "execute_at": (datetime.now(UTC) + timedelta(seconds=5)).isoformat(),
            },
        )
        r.raise_for_status()
        key = r.json()["workflow_id"]
        for _ in range(60):
            rows = (await c.get("/tasks")).json()
            if any(x["id"] == key and x["status"] == "completed" for x in rows):
                print(
                    "PASS: API, database, Temporal worker, durable timer and task completion"
                )
                return
            await asyncio.sleep(2)
        raise RuntimeError("Task did not complete")


if __name__ == "__main__":
    asyncio.run(main())
