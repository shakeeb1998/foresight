---
type: task
title: Dispatch, monitor or resume parallel agents, subagents or worktrees
tags: [cross-cutting, dispatch, parallel, agents, subagent, worktree, orchestrate, background, resume, sendmessage, fleet]
resource: dispatch-parallel-agents
timestamp: 2026-10-14
---

# Task · Dispatch, monitor or resume parallel agents, subagents or worktrees

Orchestration: fanning work out to agents/worktrees, allocating shared ids and files, pinning base SHAs, liveness checks on background agents, resuming vs re-dispatching, cleanup.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-45](../patterns/fs-45.md) Agent turn ends waiting on an unverified async mechanism (31)
- [FS-39](../patterns/fs-39.md) Parallel agents dispatched onto overlapping files or allocators (20)
- [FS-05](../patterns/fs-05.md) Concurrent sessions contend for one local DB, port, cache or CPU (15)
- [FS-124](../patterns/fs-124.md) Parallel lanes create test DBs, pools or ports named per lane, and nobody owns teardown (3)
- [FS-30](../patterns/fs-30.md) Working from a stale base or without checking existing work (5)
- [FS-18](../patterns/fs-18.md) Shell and CLI step semantics assumed (4)
- [FS-64](../patterns/fs-64.md) Destructive or prod-wide write started without an explicit go-ahead for that scope (4)
- [FS-20](../patterns/fs-20.md) Concurrent sessions share one working tree or branch (3)
- [FS-36](../patterns/fs-36.md) Ambiguous or constraint-bearing ask resolved without asking (3)
- [FS-101](../patterns/fs-101.md) Verification and review gates applied uniformly across a large multi-agent run (4)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (2)
- [FS-111](../patterns/fs-111.md) Branches merged inside a worktree that a running dev stack serves (1)
- [FS-125](../patterns/fs-125.md) Merge-order constraint on a lane that has not started holds a finished lane (1)
- [FS-126](../patterns/fs-126.md) Merge gate's scope map has no rule for a test kind, so a lane's new tests never run before merge (1)
- [FS-127](../patterns/fs-127.md) Parallel dependency installs in sibling worktrees race on the shared git config (1)
- [FS-128](../patterns/fs-128.md) Watchdog classifies processes by command-line text and flags a waiting agent as a hung test (1)
- [FS-129](../patterns/fs-129.md) Status board parses the orchestrator's control file differently from the orchestrator (1)
