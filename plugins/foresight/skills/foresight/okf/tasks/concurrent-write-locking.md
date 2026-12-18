---
type: task
title: Add or change row locking / concurrent write paths (lock order, select_for_update, advisory locks)
tags: [backend, lock, locking, deadlock, select_for_update, concurrent, race, advisory, transaction, lock order, atomic]
domains: [backend]
resource: concurrent-write-locking
timestamp: 2026-10-14
---

# Task · Add or change row locking / concurrent write paths (lock order, select_for_update, advisory locks)

Any write path that takes row, parent-row, counter or advisory locks, or that must stay correct under concurrent requests, workers or bot callbacks: adding a lock, reordering locks, or adding a new operation to an entity family that other paths already lock.

in-domain: [backend](../domains/backend.md)

predicts (incidents while doing this task):
- [FS-40](../patterns/fs-40.md) Invariant enforced in app code without a lock or DB constraint (18)
- [FS-33](../patterns/fs-33.md) Test double or harness silently diverges from the real runtime (2)
- [FS-07](../patterns/fs-07.md) Parallel code paths for one operation diverge (2)
