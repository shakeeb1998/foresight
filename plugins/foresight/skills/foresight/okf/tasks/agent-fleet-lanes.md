---
type: task
title: Run or supervise a fleet of coding bots in delivery lanes (implement, review, QA) that merge PRs into a shared branch
tags: [cross-cutting, bots, fleet, overnight, unattended, implementer, parallel, dev, supervise, lanes, wake]
resource: agent-fleet-lanes
timestamp: 2026-10-14
---

# Task · Run or supervise a fleet of coding bots in delivery lanes (implement, review, QA) that merge PRs into a shared branch

Autonomous multi-bot delivery: implementer, reviewer and QA bots woken per ticket, parallel PRs merged into a shared dev/integration branch, overnight unattended runs, wake delivery, result callbacks, lane prompts, supervision and recovery.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-105](../patterns/fs-105.md) Unattended agent fleet loses work at runtime boundaries with no durable replay, liveness sweep or idempotent recovery (6)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (3)
- [FS-101](../patterns/fs-101.md) Verification and review gates applied uniformly across a large multi-agent run (3)
- [FS-45](../patterns/fs-45.md) Agent turn ends waiting on an unverified async mechanism (2)
- [FS-111](../patterns/fs-111.md) Branches merged inside a worktree that a running dev stack serves (1)
- [FS-39](../patterns/fs-39.md) Parallel agents dispatched onto overlapping files or allocators (1)
- [FS-125](../patterns/fs-125.md) Merge-order constraint on a lane that has not started holds a finished lane (1)
- [FS-126](../patterns/fs-126.md) Merge gate's scope map has no rule for a test kind, so a lane's new tests never run before merge (1)
- [FS-127](../patterns/fs-127.md) Parallel dependency installs in sibling worktrees race on the shared git config (1)
- [FS-128](../patterns/fs-128.md) Watchdog classifies processes by command-line text and flags a waiting agent as a hung test (1)
- [FS-129](../patterns/fs-129.md) Status board parses the orchestrator's control file differently from the orchestrator (1)
