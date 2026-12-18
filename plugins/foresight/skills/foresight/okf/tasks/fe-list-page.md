---
type: task
title: Add or change a list page or table with search, filter, sort or pagination
tags: [web-frontend, list, page, table, filter, search, sort, pagination, infinite, scroll, empty]
domains: [web-frontend]
resource: fe-list-page
timestamp: 2026-10-14
---

# Task · Add or change a list page or table with search, filter, sort or pagination

List/table screens: server round-trip filtering/sorting, pagination controls, infinite scroll, empty states, column rendering of API fields.

in-domain: [web-frontend](../domains/web-frontend.md)

predicts (incidents while doing this task):
- [FS-41](../patterns/fs-41.md) Client derives answers from one page of a paginated list (12)
- [FS-22](../patterns/fs-22.md) Capability built in one layer but never connected to the next (4)
- [FS-10](../patterns/fs-10.md) Interaction verified only on the mouse happy path (3)
- [FS-26](../patterns/fs-26.md) Boundary values and NULL/join semantics not exercised (3)
- [FS-06](../patterns/fs-06.md) Per-row queries and unbounded fetches invisible at seed scale (3)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (2)
- [FS-85](../patterns/fs-85.md) Status-gated behavior written for the states in view, not every value of the enum (2)
- [FS-04](../patterns/fs-04.md) Tests pass without proving the requirement (2)
- [FS-27](../patterns/fs-27.md) Existing primitive or house pattern bypassed (2)
