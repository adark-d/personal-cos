import asyncio

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from cos.config import settings

engine = create_async_engine(
    settings.database_url, pool_pre_ping=True, pool_size=5, max_overflow=5
)
DDL = [
    "CREATE TABLE IF NOT EXISTS tasks (id text PRIMARY KEY, objective text NOT NULL, execute_at timestamptz NOT NULL, status text NOT NULL DEFAULT 'pending', result text)",
    "CREATE TABLE IF NOT EXISTS inbox (id text PRIMARY KEY, body text NOT NULL, created_at timestamptz DEFAULT now())",
    "CREATE TABLE IF NOT EXISTS decisions (id text PRIMARY KEY, payload jsonb NOT NULL, created_at timestamptz DEFAULT now())",
    "CREATE TABLE IF NOT EXISTS events (id text PRIMARY KEY, source text NOT NULL, payload jsonb NOT NULL, created_at timestamptz DEFAULT now())",
    "CREATE TABLE IF NOT EXISTS messages (id text PRIMARY KEY, role text NOT NULL, body text NOT NULL, created_at timestamptz DEFAULT now())",
    "CREATE TABLE IF NOT EXISTS approvals (id text PRIMARY KEY, payload jsonb NOT NULL, status text NOT NULL DEFAULT 'pending')",
    "CREATE TABLE IF NOT EXISTS commitments (id text PRIMARY KEY, objective text NOT NULL, status text NOT NULL)",
]


async def init():
    async with engine.begin() as c:
        await c.execute(text("SELECT pg_advisory_xact_lock(1823401)"))
        for sql in DDL:
            await c.execute(text(sql))
        await c.execute(
            text(
                "CREATE INDEX IF NOT EXISTS tasks_status_due ON tasks(status, execute_at)"
            )
        )
        await c.execute(
            text("CREATE INDEX IF NOT EXISTS inbox_created ON inbox(created_at DESC)")
        )


async def execute(sql, **params):
    async with engine.begin() as c:
        result = await c.execute(text(sql), params)
        return [dict(row) for row in result.mappings()] if result.returns_rows else []


if __name__ == "__main__":
    asyncio.run(init())
