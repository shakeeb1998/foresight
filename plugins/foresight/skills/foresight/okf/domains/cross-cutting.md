---
type: domain
title: cross-cutting
tags: [cross-cutting]
resource: cross-cutting
timestamp: 2026-10-14
---

# Domain · cross-cutting

Tests, environments, CI, deploy, git, agent process, requirements

tasks:
- [agent-fleet-lanes](../tasks/agent-fleet-lanes.md) Run or supervise a fleet of coding bots in delivery lanes (implement, review, QA) that merge PRs into a shared branch
- [ci-pipeline](../tasks/ci-pipeline.md) Change a CI workflow, test gate or build pipeline
- [commit-push](../tasks/commit-push.md) Commit and push changes (hooks, staged files, push automation)
- [deploy-release](../tasks/deploy-release.md) Deploy or release the web / backend to staging or prod
- [dispatch-parallel-agents](../tasks/dispatch-parallel-agents.md) Dispatch, monitor or resume parallel agents, subagents or worktrees
- [env-server-config](../tasks/env-server-config.md) Change env vars, settings, secrets or live server / container config
- [full-stack-contract](../tasks/full-stack-contract.md) Wire a feature across tiers (FE / API / worker): shared fields, params, enums
- [merge-promote-branch](../tasks/merge-promote-branch.md) Merge, rebase or promote a branch (integration branches, conflicts, PRs)
- [plan-scope](../tasks/plan-scope.md) Plan or scope work from a requirement, mockup or reference UI
- [refactor-rename-shared](../tasks/refactor-rename-shared.md) Refactor, rename or bulk-replace a shared symbol, component, type, label or format
- [run-local-verification](../tasks/run-local-verification.md) Run the app, dev server, tests or e2e stack locally to verify a change
- [shell-scripting](../tasks/shell-scripting.md) Run shell commands or write a shell / CLI script
- [start-work-branch](../tasks/start-work-branch.md) Start or resume work on a branch or worktree (sync base, check existing work)
- [test-result-reporting](../tasks/test-result-reporting.md) Run QA tests and push results (JUnit, evidence) into test management; ingest and report results per case
- [tooling-dependency](../tasks/tooling-dependency.md) Add or upgrade a dependency, or change dev tooling, hooks or agent memory
- [triage-failure](../tasks/triage-failure.md) Debug a failure or triage red tests to a root cause
- [wrap-up-report](../tasks/wrap-up-report.md) Wrap up: report done / pushed / deployed, or write docs and claims
- [write-e2e-spec](../tasks/write-e2e-spec.md) Write or extend a Playwright e2e spec, driver or proof screenshot
- [write-unit-tests](../tasks/write-unit-tests.md) Write or change unit / integration tests (pytest, vitest)

patterns (most frequent first):
- [FS-18](../patterns/fs-18.md) Shell and CLI step semantics assumed (143)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (113)
- [FS-09](../patterns/fs-09.md) Green signal whose scope doesn't cover the claim (102)
- [FS-29](../patterns/fs-29.md) Code assumes the host environment it was written on (95)
- [FS-14](../patterns/fs-14.md) Failure cause attributed without a controlled comparison (93)
- [FS-26](../patterns/fs-26.md) Boundary values and NULL/join semantics not exercised (90)
- [FS-04](../patterns/fs-04.md) Tests pass without proving the requirement (89)
- [FS-06](../patterns/fs-06.md) Per-row queries and unbounded fetches invisible at seed scale (88)
- [FS-07](../patterns/fs-07.md) Parallel code paths for one operation diverge (87)
- [FS-19](../patterns/fs-19.md) Behavior change leaves dependent tests, drivers and mocks stale (76)
- [FS-15](../patterns/fs-15.md) Producer and consumer of the same data disagree (75)
- [FS-05](../patterns/fs-05.md) Concurrent sessions contend for one local DB, port, cache or CPU (73)
- [FS-42](../patterns/fs-42.md) Third-party system semantics not honored (71)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (69)
- [FS-02](../patterns/fs-02.md) Verification against an environment not running the code under test (66)
- [FS-34](../patterns/fs-34.md) Nondeterministic test timing and ordering (65)
- [FS-27](../patterns/fs-27.md) Existing primitive or house pattern bypassed (64)
- [FS-23](../patterns/fs-23.md) Shared identifier changed or claimed without enumerating its users (61)
- [FS-12](../patterns/fs-12.md) Deploy pipeline doesn't carry or match what the change needs (58)
- [FS-45](../patterns/fs-45.md) Agent turn ends waiting on an unverified async mechanism (56)
- [FS-08](../patterns/fs-08.md) E2E locator or assertion coupled to incidental page content (51)
- [FS-25](../patterns/fs-25.md) Errors swallowed, conflated or silently defaulted (51)
- [FS-36](../patterns/fs-36.md) Ambiguous or constraint-bearing ask resolved without asking (49)
- [FS-39](../patterns/fs-39.md) Parallel agents dispatched onto overlapping files or allocators (49)
- [FS-90](../patterns/fs-90.md) Repo tooling bound to one machine's interpreter or to an unprovisioned worktree (49)
- [FS-35](../patterns/fs-35.md) Test depends on uncontrolled shared data or unrealistic setup (45)
- [FS-30](../patterns/fs-30.md) Working from a stale base or without checking existing work (43)
- [FS-20](../patterns/fs-20.md) Concurrent sessions share one working tree or branch (42)
- [FS-22](../patterns/fs-22.md) Capability built in one layer but never connected to the next (39)
- [FS-31](../patterns/fs-31.md) Cache identity or invalidation misses a dependency (39)
- [FS-55](../patterns/fs-55.md) Rule keyed on a proxy signal instead of the defining type, status or link (38)
- [FS-84](../patterns/fs-84.md) Dependency or toolchain change not resolved against what actually installs and runs (35)
- [FS-123](../patterns/fs-123.md) Data type, unit, layout or source assumed from a name or sample instead of read from the producer (34)
- [FS-33](../patterns/fs-33.md) Test double or harness silently diverges from the real runtime (31)
- [FS-53](../patterns/fs-53.md) Known fix or learned rule not made durable, so the same trap recurs (31)
- [FS-112](../patterns/fs-112.md) Change exceeds or deviates from the explicit ask (31)
- [FS-24](../patterns/fs-24.md) Pushed, merged or deployed state assumed instead of checked (30)
- [FS-46](../patterns/fs-46.md) Stage branch merged into a feature branch or promotion hop bypassed (28)
- [FS-66](../patterns/fs-66.md) Session-scoped cloud or CLI credentials assumed still valid (28)
- [FS-63](../patterns/fs-63.md) Entity identity matched on a non-identifying attribute (27)
- [FS-50](../patterns/fs-50.md) Live-data fix applied without re-detecting and confirming the exact target rows (17)
- [FS-97](../patterns/fs-97.md) Base branch changes behaviour a feature branch relies on, with no textual conflict (17)
- [FS-65](../patterns/fs-65.md) Which host, checkout or branch serves an environment assumed (16)
- [FS-113](../patterns/fs-113.md) Capacity, concurrency or quota set without the platform's resource math (16)
- [FS-62](../patterns/fs-62.md) Bug class fixed in one template-copied sibling survives in the others (15)
- [FS-101](../patterns/fs-101.md) Verification and review gates applied uniformly across a large multi-agent run (15)
- [FS-124](../patterns/fs-124.md) Parallel lanes create test DBs, pools or ports named per lane, and nobody owns teardown (15)
- [FS-69](../patterns/fs-69.md) Store purchase, offer or redemption flow built on assumed platform semantics (13)
- [FS-114](../patterns/fs-114.md) Git commit, reset or push run without checking the current branch and PR state (13)
- [FS-131](../patterns/fs-131.md) Home-grown orchestrator or watchdog daemons mishandle their own lifecycle and state files (12)
- [FS-61](../patterns/fs-61.md) Startup path echoes production credentials into captured output (11)
- [FS-73](../patterns/fs-73.md) Native build started without a host preflight (SDK path, UTF-8 locale, disk, gitignored config) (11)
- [FS-81](../patterns/fs-81.md) Next.js build output (.next) shared between dev and e2e, or served stale by next start (11)
- [FS-91](../patterns/fs-91.md) Written claim in docs, comments or commit prose not re-derived from what it cites (11)
- [FS-70](../patterns/fs-70.md) Mobile behavior verified on one OS or only on the Simulator (10)
- [FS-93](../patterns/fs-93.md) Live service config edited without a parse check and a post-restart re-read (10)
- [FS-116](../patterns/fs-116.md) IAM policy written from SDK names or memory instead of the client's actual API calls (10)
- [FS-58](../patterns/fs-58.md) One financial total computed by independent code paths that disagree (8)
- [FS-64](../patterns/fs-64.md) Destructive or prod-wide write started without an explicit go-ahead for that scope (8)
- [FS-102](../patterns/fs-102.md) Performance lever chosen or credited without profiling, mechanism check or a controlled quiet-host A/B (8)
- [FS-105](../patterns/fs-105.md) Unattended agent fleet loses work at runtime boundaries with no durable replay, liveness sweep or idempotent recovery (8)
- [FS-117](../patterns/fs-117.md) Refactor or rewrite silently drops behavior the original had (8)
- [FS-130](../patterns/fs-130.md) Build, test or review runs write into tracked or unignored paths (8)
- [FS-132](../patterns/fs-132.md) Parallel work plan shape: undeclared dependencies, over-splitting and serial tails (8)
- [FS-118](../patterns/fs-118.md) Sibling module copied wholesale without auditing what it carries (7)
- [FS-89](../patterns/fs-89.md) Derived counts, id lists and census docs not updated with their source collection (6)
- [FS-106](../patterns/fs-106.md) Test-result reporting collapses, filters or duplicates results so the run's verdict misstates what executed (5)
- [FS-120](../patterns/fs-120.md) Cost or rate metric computed with the wrong denominator, tier or components (5)
- [FS-94](../patterns/fs-94.md) CI fan-out multiplies load on a shared resource the single job never stressed (4)
- [FS-122](../patterns/fs-122.md) Integration or tool declared unavailable without discovering configured tools (4)
- [FS-109](../patterns/fs-109.md) Waiting state with no deadline when its resolver disappears (3)
- [FS-110](../patterns/fs-110.md) Admission gate decides on a load sample that lags admitted work (3)
- [FS-96](../patterns/fs-96.md) Extracted document value trusted without a field-format check and an independent control total (2)
- [FS-104](../patterns/fs-104.md) Smoke or verification write run against a live production target (1)
- [FS-111](../patterns/fs-111.md) Branches merged inside a worktree that a running dev stack serves (1)
- [FS-125](../patterns/fs-125.md) Merge-order constraint on a lane that has not started holds a finished lane (1)
- [FS-126](../patterns/fs-126.md) Merge gate's scope map has no rule for a test kind, so a lane's new tests never run before merge (1)
- [FS-127](../patterns/fs-127.md) Parallel dependency installs in sibling worktrees race on the shared git config (1)
- [FS-128](../patterns/fs-128.md) Watchdog classifies processes by command-line text and flags a waiting agent as a hung test (1)
- [FS-129](../patterns/fs-129.md) Status board parses the orchestrator's control file differently from the orchestrator (1)
