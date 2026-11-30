import asyncio

import httpx

from cos.providers import HTTPWorkplace


def test_snapshot():
    w = HTTPWorkplace(
        {"issues": "http://local/issues"},
        httpx.MockTransport(lambda r: httpx.Response(200, json=[{"id": "1"}])),
    )
    assert asyncio.run(w.snapshot()) == {"issues": [{"id": "1"}]}
