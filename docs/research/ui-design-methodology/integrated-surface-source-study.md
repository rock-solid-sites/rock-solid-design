# Integrated surface source study — 2026-12-06

Continuation of [comparative precedents](integrated-surface-precedents.md) and [zone integration](zone-integration.md). Public repository tree and targeted source regions inspected at pinned revisions; not a complete audit, execution, or port. No third-party code copied. Licenses reported by upstream API: WaveFox MIT; Firefox GX MPL-2.0; Blinc Apache-2.0. Review specific file notices before reuse.

## WaveFox (Nova)
Revision d37f05502d122041db6041053d212556390b9e5d.
- [wavefox_tabs.css lines 3–15](https://github.com/QNetITQ/WaveFox/blob/d37f05502d122041db6041053d212556390b9e5d/chrome/modules/horizontal_tabs/wavefox_tabs.css#L3-L15): selected fill and text inherit toolbar roles.
- [Lines 157–242](https://github.com/QNetITQ/WaveFox/blob/d37f05502d122041db6041053d212556390b9e5d/chrome/modules/horizontal_tabs/wavefox_tabs.css#L157-L242): overflow policy, pinned/regular scrollbox margins, collapsed groups and split view.
- [Lines 250–309](https://github.com/QNetITQ/WaveFox/blob/d37f05502d122041db6041053d212556390b9e5d/chrome/modules/horizontal_tabs/wavefox_tabs.css#L250-L309): clamp radius against half minimum height, negative inline background margins, active/multiselected/inactive z-order, shape() path with concave and convex arcs.
- [Lines 313–547](https://github.com/QNetITQ/WaveFox/blob/d37f05502d122041db6041053d212556390b9e5d/chrome/modules/horizontal_tabs/wavefox_tabs.css#L313-L547): five custom geometry presets, one parameterized path template using segments, cubic/smooth curves. Earlier README mentioned four; source at this revision has five plus the default attached contour.
- Takeaway: declarative geometry parameters alone are not enough; reserve paint extents, edge margins, stacking and clipping policy. Distinguish paint bounds from hit target. Do not automatically adopt removal of outlines or changes to close control sizes; preserve independent accessible focus.

## Firefox GX
Revision ad6ca0cd03458d645121df260454ec3e52138edc.
- [ogx_tabs-bar.css lines 51–132](https://github.com/Godiesc/firefox-gx/blob/ad6ca0cd03458d645121df260454ec3e52138edc/chrome/components/ogx_tabs-bar.css#L51-L132): strip-wide separator pseudo-element, selected tab elevated over it, clipped selected border layer on tab stack, separately painted tab background using coordinated fixed imagery and theme roles.
- [ogx_tab-shapes.css lines 125–150](https://github.com/Godiesc/firefox-gx/blob/ad6ca0cd03458d645121df260454ec3e52138edc/chrome/components/ogx_tab-shapes.css#L125-L150) and [248–301](https://github.com/Godiesc/firefox-gx/blob/ad6ca0cd03458d645121df260454ec3e52138edc/chrome/components/ogx_tab-shapes.css#L248-L301): optional lower corner extensions via SVG/clip paths and before/after pseudo-elements; overflow clip margin and split-view exception; hover fill transition.
- Takeaway: a visible unified boundary can be rendered as several layers. Make seam/stroke ownership explicit, account for imagery coordinate alignment and group-specific color. A single geometric path is another possible renderer, not what GX necessarily uses.

## Blinc
Revision b734e54dd3f2e3bdbeb6372f49dc5cf7b98e1928.
- [notch.rs lines 1–209](https://github.com/project-blinc/Blinc/blob/b734e54dd3f2e3bdbeb6372f49dc5cf7b98e1928/crates/blinc_layout/src/notch.rs#L1-L209): corner configuration separates radius/depth and style (convex, concave, step); signed radii support animated transitions. Center edge modifiers also exist.
- [sdf_notch.rs lines 100–151](https://github.com/project-blinc/Blinc/blob/b734e54dd3f2e3bdbeb6372f49dc5cf7b98e1928/crates/blinc_gpu/src/sdf_russl/shared/sdf_notch.rs#L100-L151): render bounds explicitly expanded per edge to account for concave protrusion and shadow blur. Dedicated SDF primitive supports edge modifiers. Repository includes notch join tests and display-list fixtures for clipping, shadows, gradients, borders and transforms (inventory only; tests not executed).
- [chrome_tabs_demo.rs lines 126–206](https://github.com/project-blinc/Blinc/blob/b734e54dd3f2e3bdbeb6372f49dc5cf7b98e1928/examples/blinc_app_examples/examples/chrome_tabs_demo.rs#L126-L206): overlapping paint order deliberately specified, toolbar first, tabs second, taller tab-row paint container avoids clipping outward flares, matching toolbar fill. [Interactive demo](https://blinc.rs/docs/dev/web/example-gallery/chrome_tabs_demo).
- Takeaway: use a general edge/corner operation, with per-edge paint extents and explicit ordering; do not introduce GPU runtime for a static Firefox theme. SVG/CSS native output sufficient to test.

## Opposing anchors search

[Mozilla Firefox 3 Mac theme design discussion, comments 74–83](https://bugzilla.mozilla.org/show_bug.cgi?id=397723#c74) explicitly discusses upper hanging tabs, lower attached tabs and detached button-like alternatives. Historical lead for Safari/Firefox contrast. This is evidence that the attachment direction has been consciously debated, not evidence that active and inactive tabs were simultaneously attached to opposite edges. A [GNOME discussion](https://discourse.gnome.org/t/tab-bar-in-light-mode-the-active-tab-is-the-only-darkened-one-and-inactive-tabs-match-the-content-area/39942) raises inverted luminance as a state-recognition problem; luminance inversion is not geometry inversion. [Aid Design](https://www.aidbrowser.com/en/design/) search snippet describes active tab joining a content card that also contains toolbar/bookmarks/new tab page; full page inaccessible via web tool, unverified lead. No exact opposing state-dependent anchor example confirmed. Search results for tabs-on-bottom commonly mean relocation of the whole strip, not the attachment relationship.

## Proposed independent construction contract

- Host planes (upper/lower or logical near/far): fill, material, seam owner.
- Per-state anchor: upper/lower/both/none; state mapping independent of contour and color.
- Per-corner style: square, convex, concave, step; radius/depth. Edge contour: straight, sloped, cubic, arc. Local geometry in a canonical orientation; reflect or rotate geometry only (not labels, glyphs, focus order).
- Compute paint envelope per side and reserve/clip explicitly, with separate visual, layout, hit and semantic bounds. Clamp dimensions against real width/height, group separators and neighboring controls.
- Union/interrupt/trace shared seam; enforce color/material coordinate agreement, stroke weight and z-order. If fills differ deliberately, mark boundary as visible transition rather than seamless join.
- Selection, focus, multiselection, hover, group color, pinned, split view, dragging and inactive window are separate states; no state communication solely by color. Keep keyboard focus outline and native hit targets.
- Renderer-independent contract, export SVG specimen and target-specific CSS shape() / layered fallback. Mechanical tests: reflection involution, bounds and non-self-intersection, edge continuity, fill/stroke contrast, clipped/overflow scenarios, fixed interaction geometry, actual screenshot comparison.

Next: original zone-level specimen generator (not a port of these themes), compare both opposing anchors and continuous traces against conventional lower attachment using fixed labels, then combine with visual worlds and validate native Firefox. No implementation or live theme test performed in this research pass.
