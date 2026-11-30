# Stage 4: reliability baseline

HTTP boundary: optional operator bearer token, bounded request body, request IDs, no-store and structured access logs. Token is service-level only; unset means local demo. Never expose publicly. No automatic POST retries.

Outstanding: per-user authorization, TLS, secret rotation, dependency locks, distributed tracing, load tests and deployment verification. See root STAGE-4-README.md.
