---
type: task
title: Accept or parse untrusted input (bot / LLM payload, CSV, HTML, client JSON)
tags: [backend, validate, validator, input, json, payload, csv, parse, sanitize, html, bot]
domains: [backend]
resource: untrusted-input-validation
timestamp: 2026-10-14
---

# Task · Accept or parse untrusted input (bot / LLM payload, CSV, HTML, client JSON)

Serializer validators or parsers that ingest client, bot, CSV, HTML or free-form input: type guards, bounds, max_length, sanitization, date sanity checks.

in-domain: [backend](../domains/backend.md)

predicts (incidents while doing this task):
- [FS-21](../patterns/fs-21.md) External or untrusted input accepted without bounds, sanitization or isolation (37)
- [FS-26](../patterns/fs-26.md) Boundary values and NULL/join semantics not exercised (6)
- [FS-99](../patterns/fs-99.md) Document-parsing heuristic tuned on synthetic or single sample documents (6)
- [FS-15](../patterns/fs-15.md) Producer and consumer of the same data disagree (3)
- [FS-51](../patterns/fs-51.md) Code handles one of several representations of the same fact (2)
- [FS-07](../patterns/fs-07.md) Parallel code paths for one operation diverge (2)
