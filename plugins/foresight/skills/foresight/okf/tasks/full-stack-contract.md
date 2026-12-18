---
type: task
title: Wire a feature across tiers (FE / API / worker): shared fields, params, enums
tags: [cross-cutting, contract, frontend, backend, api, payload, field, param, enum, shape, wire]
domains: [cross-cutting]
resource: full-stack-contract
timestamp: 2026-10-14
---

# Task · Wire a feature across tiers (FE / API / worker): shared fields, params, enums

Cross-tier work where producer and consumer must agree: payload field names, list filter params, response shapes, duplicated business rules, UI built for backend capability (or vice versa), markup through sanitizers.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-15](../patterns/fs-15.md) Producer and consumer of the same data disagree (28)
- [FS-19](../patterns/fs-19.md) Behavior change leaves dependent tests, drivers and mocks stale (8)
- [FS-22](../patterns/fs-22.md) Capability built in one layer but never connected to the next (5)
- [FS-51](../patterns/fs-51.md) Code handles one of several representations of the same fact (4)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (3)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (2)
- [FS-23](../patterns/fs-23.md) Shared identifier changed or claimed without enumerating its users (2)
- [FS-07](../patterns/fs-07.md) Parallel code paths for one operation diverge (2)
- [FS-36](../patterns/fs-36.md) Ambiguous or constraint-bearing ask resolved without asking (2)
