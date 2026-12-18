---
type: task
title: Write or extend a Playwright e2e spec, driver or proof screenshot
tags: [cross-cutting, e2e, playwright, spec, driver, locator, testid, selector, assertion, screenshot, fixture]
domains: [cross-cutting]
resource: write-e2e-spec
timestamp: 2026-10-14
---

# Task · Write or extend a Playwright e2e spec, driver or proof screenshot

Browser test authoring: locators and testids, driver classes, persistence assertions, stubbed responses and timing, seeded data dependencies, proof screenshots.

in-domain: [cross-cutting](../domains/cross-cutting.md)

predicts (incidents while doing this task):
- [FS-08](../patterns/fs-08.md) E2E locator or assertion coupled to incidental page content (43)
- [FS-34](../patterns/fs-34.md) Nondeterministic test timing and ordering (41)
- [FS-35](../patterns/fs-35.md) Test depends on uncontrolled shared data or unrealistic setup (26)
- [FS-04](../patterns/fs-04.md) Tests pass without proving the requirement (23)
- [FS-19](../patterns/fs-19.md) Behavior change leaves dependent tests, drivers and mocks stale (17)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (16)
- [FS-09](../patterns/fs-09.md) Green signal whose scope doesn't cover the claim (13)
- [FS-23](../patterns/fs-23.md) Shared identifier changed or claimed without enumerating its users (10)
- [FS-33](../patterns/fs-33.md) Test double or harness silently diverges from the real runtime (7)
- [FS-53](../patterns/fs-53.md) Known fix or learned rule not made durable, so the same trap recurs (4)
