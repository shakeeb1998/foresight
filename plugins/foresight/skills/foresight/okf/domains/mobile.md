---
type: domain
title: mobile
tags: [mobile]
resource: mobile
timestamp: 2026-10-14
---

# Domain · mobile

React Native / Expo / Flutter / native apps: navigation, device APIs, builds, OTA

tasks:
- [mobile-device-verify](../tasks/mobile-device-verify.md) Verify mobile behavior on a device, simulator or emulator
- [mobile-native-build](../tasks/mobile-native-build.md) Build the native mobile app locally (Xcode, Gradle, prebuild, pods)
- [mobile-offline-sync](../tasks/mobile-offline-sync.md) Build offline sync, connectivity detection or local DB in the mobile app
- [mobile-screen](../tasks/mobile-screen.md) Add or change a mobile screen, flow or interaction (layout, keyboard, RTL, boot)
- [mobile-store-release](../tasks/mobile-store-release.md) Release a mobile build or change store-facing config (upload, signing, listing, in-app purchases)

patterns (most frequent first):
- [FS-18](../patterns/fs-18.md) Shell and CLI step semantics assumed (143)
- [FS-03](../patterns/fs-03.md) Code written against an assumed interface instead of the real one (113)
- [FS-09](../patterns/fs-09.md) Green signal whose scope doesn't cover the claim (102)
- [FS-26](../patterns/fs-26.md) Boundary values and NULL/join semantics not exercised (90)
- [FS-07](../patterns/fs-07.md) Parallel code paths for one operation diverge (87)
- [FS-10](../patterns/fs-10.md) Interaction verified only on the mouse happy path (71)
- [FS-42](../patterns/fs-42.md) Third-party system semantics not honored (71)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (69)
- [FS-13](../patterns/fs-13.md) Styling correct only in the context that was eyeballed (63)
- [FS-08](../patterns/fs-08.md) E2E locator or assertion coupled to incidental page content (51)
- [FS-36](../patterns/fs-36.md) Ambiguous or constraint-bearing ask resolved without asking (49)
- [FS-53](../patterns/fs-53.md) Known fix or learned rule not made durable, so the same trap recurs (31)
- [FS-71](../patterns/fs-71.md) Store build inputs taken from local state instead of asserted against the release target (21)
- [FS-69](../patterns/fs-69.md) Store purchase, offer or redemption flow built on assumed platform semantics (13)
- [FS-67](../patterns/fs-67.md) On-device check runs a stale JS bundle or a dev-client path unlike the shipped build (12)
- [FS-73](../patterns/fs-73.md) Native build started without a host preflight (SDK path, UTF-8 locale, disk, gitignored config) (11)
- [FS-68](../patterns/fs-68.md) User-facing copy, enum labels or digits bypass the localization layer (10)
- [FS-70](../patterns/fs-70.md) Mobile behavior verified on one OS or only on the Simulator (10)
- [FS-76](../patterns/fs-76.md) Native capability added without its signing, entitlement, packaging or store-policy counterpart (9)
- [FS-72](../patterns/fs-72.md) Bottom clearance (safe area, tab bar, keyboard) applied zero times or twice (7)
- [FS-75](../patterns/fs-75.md) Generated native project or build cache not regenerated after a config, asset or cache change (6)
- [FS-77](../patterns/fs-77.md) Gated app flow (onboarding, paywall, restore) kept consistent only by navigation order (6)
- [FS-79](../patterns/fs-79.md) Sync or offline state decided from an empty, transient or proxy remote signal (6)
- [FS-74](../patterns/fs-74.md) Fixed lineHeight near fontSize clips Arabic and display glyphs (5)
- [FS-87](../patterns/fs-87.md) Non-standard account persona (store reviewer, shared demo, service) not modelled (5)
- [FS-88](../patterns/fs-88.md) Mobile OAuth client bound to a signing key or cloud project other than the one real installs use (5)
- [FS-78](../patterns/fs-78.md) Manual RTL flip stacked on a layer that already auto-mirrors (3)
- [FS-80](../patterns/fs-80.md) Temporary debug bypass or backdoor left in a shipped auth path (3)
