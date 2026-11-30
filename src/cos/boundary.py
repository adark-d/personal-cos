"""Local HTTP boundary controls; not a substitute for user authorization."""

import json
import logging
import os
import re
import secrets
import time
import uuid

log = logging.getLogger("portfolio.http")


class Boundary:
    def __init__(self, app, limit=1048576):
        self.app = app
        self.limit = limit
        if os.getenv("PORTFOLIO_TRACE_CONSOLE") == "1":
            from opentelemetry import trace
            from opentelemetry.sdk.trace import TracerProvider
            from opentelemetry.sdk.trace.export import (
                ConsoleSpanExporter,
                SimpleSpanProcessor,
            )

            provider = TracerProvider()
            provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
            trace.set_tracer_provider(provider)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        from opentelemetry import trace
        from opentelemetry.propagate import extract

        carrier = {k.decode("latin1"): v.decode("latin1") for k, v in scope["headers"]}
        with trace.get_tracer(__name__).start_as_current_span(
            "HTTP " + scope["method"],
            context=extract(carrier),
            kind=trace.SpanKind.SERVER,
        ):
            return await self.handle(scope, receive, send)

    async def handle(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        headers = dict(scope["headers"])
        raw = headers.get(b"x-request-id", b"").decode("ascii", "ignore")
        rid = raw if re.fullmatch(r"[A-Za-z0-9_-]{1,64}", raw) else uuid.uuid4().hex
        start = time.monotonic()
        status = 500

        async def emit(message):
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
                from opentelemetry import trace

                trace.get_current_span().set_attribute(
                    "http.response.status_code", status
                )
                message["headers"] = [
                    (k, v)
                    for k, v in message.get("headers", [])
                    if k.lower()
                    not in (
                        b"x-request-id",
                        b"x-content-type-options",
                        b"cache-control",
                    )
                ] + [
                    (b"x-request-id", rid.encode()),
                    (b"x-content-type-options", b"nosniff"),
                    (b"cache-control", b"no-store"),
                ]
            await send(message)

        async def reject(status, detail):
            body = json.dumps({"detail": detail}).encode()
            await emit(
                {
                    "type": "http.response.start",
                    "status": status,
                    "headers": [(b"content-type", b"application/json")],
                }
            )
            await emit({"type": "http.response.body", "body": body})

        try:
            token = os.getenv("PORTFOLIO_SERVICE_TOKEN")
            if (
                token
                and scope["path"] != "/health"
                and not secrets.compare_digest(
                    headers.get(b"authorization", b""), ("Bearer " + token).encode()
                )
            ):
                return await reject(401, "Unauthorized")
            if scope["method"] in ("POST", "PUT", "PATCH", "DELETE"):
                chunks = []
                size = 0
                while True:
                    msg = await receive()
                    if msg["type"] == "http.disconnect":
                        return
                    size += len(msg.get("body", b""))
                    if size > self.limit:
                        return await reject(413, "Payload too large")
                    chunks.append(msg)
                    if not msg.get("more_body", False):
                        break

                async def replay():
                    return chunks.pop(0) if chunks else await receive()

                await self.app(scope, replay, emit)
            else:
                await self.app(scope, receive, emit)
        finally:
            log.info(
                json.dumps(
                    {
                        "request_id": rid,
                        "method": scope["method"],
                        "status": status,
                        "duration_ms": round((time.monotonic() - start) * 1000, 2),
                    }
                )
            )
