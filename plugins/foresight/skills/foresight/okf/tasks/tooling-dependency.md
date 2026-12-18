---
type: task
title: Add or upgrade a dependency, or change dev tooling, hooks or agent memory
tags: [cross-cutting, dependency, upgrade, package, requirements, npm, pip, toolchain, hook, tooling, interpreter]
domains: [cross-cutting]
resource: tooling-dependency
timestamp: 2026-10-14
---

# Task · Add or upgrade a dependency, or change dev tooling, hooks or agent memory

Toolchain changes: adding/removing packages and transitive deps, major tool bumps, git/agent hooks, interpreter pinning, shared memory/config files, heavy local tooling jobs.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-84](../patterns/fs-84.md) Dependency or toolchain change not resolved against what actually installs and runs (31)
- [FS-29](../patterns/fs-29.md) Code assumes the host environment it was written on (11)
- [FS-02](../patterns/fs-02.md) Verification against an environment not running the code under test (7)
- [FS-90](../patterns/fs-90.md) Repo tooling bound to one machine's interpreter or to an unprovisioned worktree (5)
- [FS-05](../patterns/fs-05.md) Concurrent sessions contend for one local DB, port, cache or CPU (2)
- [FS-20](../patterns/fs-20.md) Concurrent sessions share one working tree or branch (2)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (2)
- [FS-27](../patterns/fs-27.md) Existing primitive or house pattern bypassed (2)
- [FS-23](../patterns/fs-23.md) Shared identifier changed or claimed without enumerating its users (2)
