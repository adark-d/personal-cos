import asyncio

import httpx


class HTTPWorkplace:
    def __init__(self, endpoints, transport=None):
        self.endpoints = endpoints
        self.transport = transport

    async def snapshot(self):
        async with httpx.AsyncClient(
            timeout=10, transport=self.transport, follow_redirects=False
        ) as c:

            async def fetch(name, url):
                r = await c.get(url)
                r.raise_for_status()
                data = r.json()
                if not isinstance(data, list):
                    raise TypeError("expected records")
                return name, data

            return dict(
                await asyncio.gather(*(fetch(n, u) for n, u in self.endpoints.items()))
            )
