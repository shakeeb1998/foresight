---
type: task
title: Run or supervise a fleet of coding bots in delivery lanes (implement, review, QA) that merge PRs into a shared branch
tags: [cross-cutting, bots, fleet, overnight, unattended, implementer, parallel, dev, supervise, lanes, wake]
domains: [cross-cutting]
resource: agent-fleet-lanes
timestamp: 2026-10-14
---

# Task · Run or supervise a fleet of coding bots in delivery lanes (implement, review, QA) that merge PRs into a shared branch

Autonomous multi-bot delivery: implementer, reviewer and QA bots woken per ticket, parallel PRs merged into a shared dev/integration branch, overnight unattended runs, wake delivery, result callbacks, lane prompts, supervision and recovery.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-131](../patterns/fs-131.md) Home-grown orchestrator or watchdog daemons mishandle their own lifecycle and state files (11)
- [FS-105](../patterns/fs-105.md) Unattended agent fleet loses work at runtime boundaries with no durable replay, liveness sweep or idempotent recovery (8)
- [FS-45](../patterns/fs-45.md) Agent turn ends waiting on an unverified async mechanism (7)
- [FS-101](../patterns/fs-101.md) Verification and review gates applied uniformly across a large multi-agent run (6)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (4)
- [FS-39](../patterns/fs-39.md) Parallel agents dispatched onto overlapping files or allocators (4)
- [FS-132](../patterns/fs-132.md) Parallel work plan shape: undeclared dependencies, over-splitting and serial tails (4)
- [FS-55](../patterns/fs-55.md) Rule keyed on a proxy signal instead of the defining type, status or link (3)
- [FS-18](../patterns/fs-18.md) Shell and CLI step semantics assumed (3)
- [FS-90](../patterns/fs-90.md) Repo tooling bound to one machine's interpreter or to an unprovisioned worktree (2)
