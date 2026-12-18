---
type: task
title: Release a mobile build or change store-facing config (upload, signing, listing, in-app purchases)
tags: [mobile, release, testflight, play, store, upload, aab, signing, version, listing, app-store]
domains: [mobile]
resource: mobile-store-release
timestamp: 2026-10-14
---

# Task · Release a mobile build or change store-facing config (upload, signing, listing, in-app purchases)

Anything that goes through App Store Connect / Play Console: store uploads and release scripts, build numbers, signing keys and OAuth SHA-1s, listing assets and privacy labels, offer-code/promo redemption and sandbox vs production purchases.

in-domain: [mobile](../domains/mobile.md)

predicts (incidents while doing this task):
- [FS-71](../patterns/fs-71.md) Store build inputs taken from local state instead of asserted against the release target (17)
- [FS-69](../patterns/fs-69.md) Store purchase, offer or redemption flow built on assumed platform semantics (11)
- [FS-42](../patterns/fs-42.md) Third-party system semantics not honored (8)
- [FS-76](../patterns/fs-76.md) Native capability added without its signing, entitlement, packaging or store-policy counterpart (6)
- [FS-88](../patterns/fs-88.md) Mobile OAuth client bound to a signing key or cloud project other than the one real installs use (5)
- [FS-53](../patterns/fs-53.md) Known fix or learned rule not made durable, so the same trap recurs (5)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (3)
- [FS-18](../patterns/fs-18.md) Shell and CLI step semantics assumed (2)
- [FS-45](../patterns/fs-45.md) Agent turn ends waiting on an unverified async mechanism (2)
- [FS-87](../patterns/fs-87.md) Non-standard account persona (store reviewer, shared demo, service) not modelled (2)
