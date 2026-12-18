---
type: task
title: Start or resume work on a branch or worktree (sync base, check existing work)
tags: [cross-cutting, start, branch, worktree, checkout, rebase, sync, base, staging, fetch, resume]
domains: [cross-cutting]
resource: start-work-branch
timestamp: 2026-10-14
---

# Task · Start or resume work on a branch or worktree (sync base, check existing work)

The opening move of a task: choosing an isolated worktree vs the shared checkout, syncing with the latest base, checking whether the work already exists elsewhere, provisioning deps in a fresh worktree.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-20](../patterns/fs-20.md) Concurrent sessions share one working tree or branch (18)
- [FS-30](../patterns/fs-30.md) Working from a stale base or without checking existing work (13)
- [FS-114](../patterns/fs-114.md) Git commit, reset or push run without checking the current branch and PR state (11)
- [FS-02](../patterns/fs-02.md) Verification against an environment not running the code under test (6)
- [FS-90](../patterns/fs-90.md) Repo tooling bound to one machine's interpreter or to an unprovisioned worktree (4)
- [FS-46](../patterns/fs-46.md) Stage branch merged into a feature branch or promotion hop bypassed (2)
- [FS-124](../patterns/fs-124.md) Parallel lanes create test DBs, pools or ports named per lane, and nobody owns teardown (2)
