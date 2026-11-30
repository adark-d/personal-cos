import asyncio
import json
import os
from typing import Protocol


class Workplace(Protocol):
    async def snapshot(self) -> dict: ...


class DemoWorkplace:
    async def snapshot(self):
        return {
            "meetings": [{"id": "meeting-1", "title": "Project review tomorrow"}],
            "issues": [{"id": "DEMO-12", "status": "blocked"}],
            "email": [],
            "pull_requests": [],
        }


class MCPWorkplace:
    async def snapshot(self):
        from mcp import ClientSession
        from mcp.client.streamable_http import streamablehttp_client

        config = json.loads(os.environ["COS_MCP_READS_JSON"])
        if not config:
            raise ValueError("Configure read-only MCP tools")

        async def fetch(name, spec):
            token = os.getenv(spec.get("token_env", "COS_MCP_TOKEN"))
            headers = {"Authorization": "Bearer " + token} if token else {}
            async with asyncio.timeout(30):
                async with (
                    streamablehttp_client(spec["url"], headers=headers) as (r, w, _),
                    ClientSession(r, w) as session,
                    ClientSession(r, w) as session,
                ):
                    await session.initialize()
                    result = await session.call_tool(
                        spec["tool"], spec.get("arguments", {})
                    )
                    if result.isError:
                        raise RuntimeError("MCP read failed: " + name)
                    return name, result.model_dump(mode="json")

        return dict(await asyncio.gather(*(fetch(n, s) for n, s in config.items())))
