---
type: task
title: Style or lay out UI: CSS, theming, dark mode, responsive, print, formatting
tags: [web-frontend, css, style, layout, theme, dark, responsive, class, classname, z-index, spacing]
domains: [web-frontend]
resource: fe-styling-layout
timestamp: 2026-10-14
---

# Task · Style or lay out UI: CSS, theming, dark mode, responsive, print, formatting

Visual work: CSS cascade and shared classes, dark-mode tokens, overlays' stacking, master-detail layouts, hand-rolled CSS geometry, print/PDF layouts, number/date display formatting.

in-domain: [web-frontend](../domains/web-frontend.md)

predicts (incidents while doing this task):
- [FS-13](../patterns/fs-13.md) Styling correct only in the context that was eyeballed (44)
- [FS-86](../patterns/fs-86.md) Hand-rolled CSS geometry trusted without a real render (14)
- [FS-83](../patterns/fs-83.md) Shared CSS class, combinator or container rule reused beyond the shape it was written for (12)
- [FS-10](../patterns/fs-10.md) Interaction verified only on the mouse happy path (5)
- [FS-27](../patterns/fs-27.md) Existing primitive or house pattern bypassed (3)
- [FS-11](../patterns/fs-11.md) Enumerable scope silently shrinks between ask and done (3)
- [FS-62](../patterns/fs-62.md) Bug class fixed in one template-copied sibling survives in the others (3)
- [FS-04](../patterns/fs-04.md) Tests pass without proving the requirement (2)
