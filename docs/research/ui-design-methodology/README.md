# General UI design methodology — research checkpoint 01

**Date:** 2026-12-06 · **Status:** exploratory research; stages 1–5 consolidated.  
**Scope:** general-purpose UI design methodology, with Firefox desktop as the controlled experimental surface. This is NOT a proposal to apply the RSS visual identity to Firefox and does not modify the approved RSS website or schematic standards.

## Owner direction and research lineage

The owner explicitly corrected the initial interpretation: transfer the lessons of the RSS research, not its chosen visual details. No palette, font, shape vocabulary, historical style, theme name or final aesthetic is mandated. Earlier RSS work is a methodological antecedent only: [geometric design research](../game-informed-geometry/README.md). Distinguish research, speculative specimens, selected visual directions, implementation and verified results.

The transferable approach is: study construction techniques rather than copy appearances; isolate primitives; compare equivalent specimens; identify meaningful relationships; compose visual grammars; test them across contexts; automate routine deterministic operations; retain agent judgment for identity and exceptions; deliver native, editable artifacts without an unnecessary runtime. Firefox supplies relatively stable functions and interface content, allowing appearance to vary independently of product design.

## Stage 1 — reference inventory

Research leads from the conversation, not a completed source-code audit. Project/version compatibility and links should be checked before implementation. Screenshots were illustrative references, not assets licensed for reuse.

| Source | Extractable research question |
|---|---|
| [WaveFox](https://github.com/QNetITQ/WaveFox) | Parameterized tab contours, separators, shadows, icon treatments and independent configuration. |
| [ShyFox](https://github.com/Naezr/ShyFox) | Visibility, spatial allocation and collapsible browser panels. |
| [FoxOne](https://github.com/Firnschnee/FoxOne) | Single-row composition under dimensional constraints. |
| [Boring Fox](https://github.com/ycatsh/boring-fox) | Retro conventions and coherent stylistic integration. |
| [Stillfox](https://firefoxcss-store.github.io/themes/stillfox/) | Adaptive color and horizontal/vertical orientation. |
| [Firefox Living Themes](https://github.com/Karam-al-takrity/firefox-living-themes-css) | Expressive palettes, motion and loading indicators. |
| [FirefoxCSS Store](https://firefoxcss-store.github.io/) | Comparative source inventory; older designs remain useful even if incompatible. |
| [Lepton](https://github.com/black7375/Firefox-UI-Fix) | Compatibility handling and extensive browser customization. |
| [MaterialFox](https://github.com/muckSponge/MaterialFox) | Translating an existing design system into browser chrome. |
| [Firefox Mod Blur](https://github.com/datguypiko/Firefox-Mod-Blur) | Modular independently configurable CSS treatments. |
| [Catppuccin](https://github.com/catppuccin/firefox) | Consistent palette mapping across surfaces. |
| [Haiku](https://i18n.haiku-os.org/userguide/data/export/docs/userguide/en/gui.html) | Attached partial-width title bars, stack/tile relationships. |
| [Ableton Live](https://www.ableton.com/en/live/learn-live/interface/) | Density, alignment, functional color coding. |
| [Teenage Engineering OP-1](https://teenage.engineering/products/op-1/original/overview) | Visual metaphors, playful graphics, functional animation. |
| [Blender](https://docs.blender.org/manual/en/latest/editors/preferences/interface.html) | Modular regions, configurable editors and density. |
| [Windows 95 usability case study](https://chi1996.acm.org/proceedings/desbrief/Sullivan/kds_txt.html) | Relief, recessed fields, low-cost two-tone edges; investigate original UI separately. |
| [IBM Carbon](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview) | Contextual color tokens and systematic layering. |
| [Vivaldi](https://vivaldi.com/features/tab-management/) | Nested navigation, grouping and relationships among simultaneous content regions. |
| [GNOME HIG](https://developer.gnome.org/hig/guidelines/adaptive.html) | Adaptation, progressive disclosure, consistent responsive behavior. |
| Shape grammars: George Stiny and James Gips, “Shape Grammars and the Generative Specification of Painting and Sculpture” (1972) | Generating design languages through explicit vocabularies and spatial rewrite rules. Bibliographic lead, not a claim of implementing formal shape grammars. |
| [Mozilla Acorn](https://acorn.firefox.com/) | Raw/base/application/component tokens, interaction and motion guidance, native platform constraints. |
| [MDN theme manifest](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/theme) | Supported theme colors, images and properties; verify current version and Nova behavior. |

Sources are to be investigated for construction techniques regardless of license; independent implementation, attribution and rights review before redistribution. Do not copy third-party graphics or distinctive screen arrangements.

## Stages 1–2 — primitive vocabulary

| Dimension | Independent parameters and initial specimens |
|---|---|
| Geometry | Square, rounded, cut/chamfered, sheared, curved, sloped; per-corner treatment, curvature, slope, proportion, contour, stroke weight, terminals. True affine shear differs from taper/trapezoid. |
| Surface/material | Flat, gradient, texture, relief, transparency/glass simulation; opacity, fill, edge weights, shadows. |
| Color | Monochromatic, analogous, complementary, polychromatic, high-saturation; hue, saturation, lightness and semantic color assignments. |
| Selection | Fill, underline, outline, marker, relief; maintain an identifiable state without motion or color alone. |
| Spatial organization | Attached, floating, segmented, nested, overlapping. |
| Typography | Sans, serif, mono, condensed; family, weight, width, tracking, size, case, baseline, alignment, truncation. Native browser typography is a separate implementation constraint. |
| Icons | Fine/heavy line, solid, geometric, enclosed; stroke, caps, joins, optical size, enclosure and corner treatment. |
| Density | Compact, standard, spacious; separate control targets, whitespace, label visibility and grouping instead of scaling everything. |
| Depth | Separated, recessed, raised, layered; boundary, elevation, containment and occlusion. |
| Texture | Smooth, stipple, grid, hatch, scanlines; compare static rendering and more costly effects only if useful. |
| Interaction | Resting, hover, pressed, selected, focused, disabled; focus and selection are separate. |
| Motion | Duration, delay, easing, displacement, opacity, deformation, sequencing; state remains understandable without animation. |

Early laboratory: 4 shapes × 3 surfaces × 4 selection treatments × 4 palettes = 192 parameter combinations. It was an illustrative interactive specimen, not a validated theme engine. Its palette choices (Ocean, Warm Paper, Violet, Industrial) were provisional and must not constrain future exploration.

Six manually composed comparative worlds used identical browser content and shared dark/light, density and orientation controls: Instrument (planar precision), Soft Volume (continuous curves), Editorial (typography and space), Molded (relief), Signal (color blocks), Atmospheric (floating regions/gradient simulation). They were not final theme candidates.

## Stage 3 — composition operations

A composition operation describes relationships rather than local appearance. Specify parameters and invariants explicitly.

| Operation | Parameters | Invariant / concern |
|---|---|---|
| Attach | Edge, anchor, offset | Intended shared boundary remains connected. |
| Nest | Padding, alignment, depth | Child fits parent; overflow policy explicit. |
| Overlap | Distance, stacking order | No essential control or focus indicator obscured. |
| Clip | Boundary, mask | No essential information clipped. |
| Repeat | Count, interval, axis | Predictable rhythm and spacing. |
| Separate / negative space | Gap, direction | Intended grouping remains recognizable. |
| Align | Axis, anchor, baseline | Alignment survives resizing. |
| Transform | Angle, scale, shear, origin | Content remains readable; transform decoration separately if appropriate. |
| Segment | Count, proportions | Distinct functions remain recognizable. |
| Subtract | Position, dimensions | Remaining structure stays valid. |

The composition specimen varied attachment, floating, segmentation and overlap; separation/overlap amount; active tab; nested navigation controls; construction guides. Palette and content were held fixed. Complex character can emerge from simple relationships.

Keep **four structures** separate: visible geometry; layout/reserved space; interaction/hit geometry; semantic role, state, reading and focus order. Example: shear a tab's background, not its text; overlap decorative edges, not close buttons. CSS visual ordering is not equivalent to logical navigation order.

## Stage 4 — visual grammar

Tokens are values; a grammar defines how values, shapes, relationships and operations are applied.

Grammar categories: vocabulary, syntax, hierarchy, semantics, variation, exceptions, transformation, invariants. Three rule classes: functional/accessibility invariants; identity rules (recognizable construction); free parameters (allowed variability). Family resemblance rather than uniformity. Exceptional shapes must have a reason, e.g. distinct status indicator in a rectilinear system.

Four component-family specimens: Continuous (nested curves), Planar (aligned fine boundaries), Mechanical (fitted relief), Typographic (hierarchy and selective rules). Common components: tab, input, button, toggle, notification. Five manually drawn comparative browser grammars: Joinery (shared edges), Strata (recessed planes), Chromatic (semantic color blocks), Typeset (editorial alignment), Ribbon (continuous navigation). Common states: normal, focused URL, menu open, light/dark. Names and appearance remain research hypotheses, not approvals.

Validation tasks:
- Reconstruction: reproduce an existing component from rules.
- Extension: unfamiliar agent constructs a withheld component from rules alone.
- Transformation: change orientation, density, color mode while preserving identity.
- Mutation: change one decision without unrelated changes.
- Accessibility: actual text contrast, focus, target geometry, native behavior.
- Independence: transfer to an interface other than Firefox without copying its layout.

Additional evaluation: recognition of active state, legibility at native size, coherence, adaptability, range of expressiveness, implementation cost, maintenance durability, successful design changes per unit of agent effort. Compare against direct native CSS/SVG authoring and manually designed interfaces with equal tasks/content. Aesthetic judgment is not reducible to contrast tests.

## Stage 5 — executable grammar proof of concept

The conversation implemented a deterministic interactive generator (not a persistent app) using four families: Joinery (attached top rule), Islands (independent rounded outlines), Rail (segmented/underline), Shingle (overlapping sloped edge). See [generator-core.mjs](generator-core.mjs) for the preserved calculation and export core. UI mockup itself was authored in chat; the file is not the original interactive renderer or a Firefox installer.

Inputs: integer seed 0–63, family, light/dark, compact/normal/spacious, independent hue rotation 0–359; active tab and normal/URL focus/download panel state in preview. Outputs: frame/bar/active/field/panel colors and text roles, selection/focus indicators, tab dimensions and contour parameters, JSON and preliminary manifest. Same inputs produce same output; hue mutation leaves geometry intact. Seed is deterministic variation, not a measure of aesthetic quality.

Batch design: 64 × 4 × 2 × 3 = 1,536 configurations at hue shift 0. Numeric checks: five text pairings at 4.5:1, selection and focus pairings at 3:1, approximate fixed-width tab fit, minimum tab height, approximate close-control visibility. Intentional bad text pairing and exaggerated width should fail. These are limited model checks, not accessibility certification or actual browser rendering tests.

Known limitations discovered on checkpoint review:
- The preview uses frame text on inactive Shingle tabs filled with toolbar color; original checks evaluate frame text against frame color, not the actual pair. Verify actual rendered color pairings.
- Original selection check compares against active fill only; adjacent surfaces and every state need checking.
- Fixed-width fit and close-control tests are arithmetic proxies, not real layout, hit-target or occlusion tests. Real text widths, clipping, menu focus and keyboard order are not checked.
- The original 600×260 SVG viewport may clip the downloads panel at spacious density; validate complete rendered bounds.
- No actual Firefox version was tested; native theme property mapping, manifest compatibility, Nova behavior and fallback need verification.
- Four manually authored grammar families do not yet establish that an unfamiliar agent can author new grammars or that the representation covers broad aesthetic diversity.
- Hue shift and responsive layouts are not included in the 1,536-case batch. No claims of WCAG compliance or passing browser tests.
- No exact archived screenshots or full original interactive SVG renderer are included here. Preserve the prototypes' concepts and algorithm, then build a persistent preview.

## Architecture and decision register

Proposed layers: intent → vocabulary + composition operations → grammar (rules and constraints) → component construction (visual, layout, interaction, semantic) → platform-specific output. Keep authoring representation independent from delivery format. Structured data and simple deterministic operations are enough for the next experiment; no new DSL, runtime, framework, or external service selected.

Deterministic responsibilities: geometry, palette derivation, contrast, constraint checking, known state construction. Agent judgment: visual metaphor, identity, exceptions, hierarchy, aesthetic coherence and functional appropriateness. Retain inspectable editable output and low-level escape hatches. Measure authoring effort, revisions, verification, bytes/DOM complexity and runtime cost.

Firefox output tracks:
- Native theme manifest: supported palette, images and light/dark variants; verify current documentation.
- Optional userChrome.css: contour, attachment, spacing, typography, overlap and deeper geometry. Unsupported customization can break on browser updates. Keep native theme usable independently.
- Preserve native browser functions, keyboard behavior, accessibility, private browsing indicators, security affordances, horizontal/vertical tabs, narrow windows and groups. Do not style arbitrary webpage content.

## Resume here — production experiment

1. Preserve this research and generator core; establish a versioned, standalone preview with explicit grammar schema and component renderer.
2. Verify Firefox version-specific supported properties and inspect current native UI structure, then define baseline screenshots and fixtures. Do not assume older Proton or newer Nova-specific claims without verifying target release.
3. Expand grammars into genuinely different visual worlds, not only palette or rounded-corner permutations. Hold content and states constant; include non-geometric sources and distinct composition, typography, material and motion.
4. Generate complete theme specimens: tabs (horizontal/vertical, pinned/grouped/overflow), navigation, address bar and suggestions, bookmarks, menus, popups, downloads, sidebar, dialogs, context menus, private/inactive/focus states.
5. Produce native manifest and optional CSS; validate actual browser rendering at native scale, both modes, multiple densities and widths, Windows first. Test keyboard navigation, contrast, focus visibility, hit targets, occlusion, disabled state and reduced motion.
6. Run withheld-component and cross-platform extension tests against equivalent manual authoring; measure quality, human/agent effort and maintenance cost. Only then choose a design, implementation dependencies or public theme release.

**Stop condition at this checkpoint:** research consolidated; no theme identity approved, no complete theme built, no real-browser acceptance tests completed. Do not resume by re-cataloguing the same primitives or importing the RSS aesthetic.


## Stage 6 — standalone laboratory v0.2 (2026-12-06)

[Offline laboratory](lab-v02.html) · [Numerical results](validation-v02.json). Save the raw HTML and open it locally; no server or package installation. The laboratory is an HTML fixture, not a Firefox extension. Six families (Joinery, Islands, Rail, Shingle, Editorial, Enamel), independent seed/hue/mode/density controls, horizontal/vertical tabs, example tab selection and keyboard navigation, menu/download/group specimens, focus state, and exports of grammar JSON, native theme manifest and provisional userChrome.css. The CSS exporter intentionally covers corner radii only; actual attachment, overlap, typography, state indicators and geometry require native-selector validation. Shingle overlap is limited to decorative backgrounds. No actual theme installed or user profile modified.

Numerical checks executed: 18,432 cases, zero failures in defined pair checks, including actual inactive fill and multiple neighboring backgrounds. Determinism, isolated hue mutation and injected contrast defect checks passed. Eight hue shifts sampled, not all 360. Committed HTML fetched by immutable revision 5dddfeb0f72f1206d639211f946cdeb8dd9e92ad and parsed with Node; both-mode manifest and CSS generation smoke checks passed. These checks do not certify browser layout, keyboard behavior, screenshot fidelity or Firefox compatibility. No actual browser render was performed. The original checkpoint core remains unchanged for reproducibility.

Next: obtain a current Firefox desktop test environment with isolated profiles; record native fixtures and selector/property coverage; test the exported palette before extending CSS; capture actual screenshots in both orientations, densities and modes; compare them against the fixture. Expand into truly distinct complete themes, then run withheld-component and cross-platform tests. No visual identity selected. Sources: [MDN theme](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/theme), [dark_theme](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/dark_theme), [Mozilla advanced customization](https://support.mozilla.org/en-US/kb/firefox-advanced-customization-and-configuration).


## Stage 7 — Firefox 161 native palette and fixture verification (2026-12-06)

[Reusable harness](verify-firefox.py), revision 580509433b8bbd288222f69c88bba0bb6197bbd6. Firefox 161.0, Nova enabled, Linux headless, temporary Geckodriver profile. A temporary library overlay resolved missing GTK 3 and other shared libraries; no system packages or live profiles modified. The earlier Chromium cache also lacked dependencies; native Firefox worked with the overlay. Original fixture: 360 cases at 1280×814 and 360 cases at 500×754 (requested 420px window was clamped by Firefox), no failures in tab bounds/targets, selection, address target, panel clipping, model contrast, horizontal overflow. Synthetic arrow-navigation/focus and URL-focus checks passed. A temporary Editorial seed 17 native theme installed, both variants applied. Observed frame/toolbar/address field/text colors matched expected values: light #d2dde4/#eff3f6/#fcfdfd/#111111; dark #19232a/#283843/#13181a/#ffffff. Exit 0. This is a reconstructed summary from the previous execution record, not a verbatim raw log. No screenshots, native sidebar/menu acceptance, Windows testing, or full accessibility checks.

## Stage 8 — Nova geometry adapter and standalone v0.3 (2026-12-06)

[Updated offline lab](lab-v03.html) · [Native adapter](nova-geometry.mjs) · [Geometry verification harness](verify-geometry.py) · [Raw structured test result](native-geometry-run-01.json).

Six existing grammar families now export a bounded experimental user-origin CSS treatment. The native implementation intentionally covers only radius, selected-tab inset rules/relief, Shingle background clipping, and Editorial tab-label font. It does not implement full attachment, actual overlap, density/gap changes, editorial unboxed tabs, or native menu/sidebar styling. Native palette export remains separate. CSS is not an officially supported Firefox customization API; the lab does not alter user profiles.

Firefox 161.0 native geometry run: six temporarily installed native palettes, light/dark variants, twelve grammar-mode cases, five boolean checks each, 60/60 passed; exit 0. CSS applied as a temporary USER_SHEET through the style-sheet service (equivalent user-origin declarations, not startup loading of userChrome.css). Actual tab background was a vbox (221×32px), selected tab 225×44px, close control 20×20px; tab and close dimensions preserved in this test. The outer address element was moz-urlbar, 814.3×32px; #urlbar-background absent. Radius computed correctly on outer element but visible shadow-DOM contour not established. Tab label computed Georgia, serif for Editorial; font availability and glyph rendering unverified. Selected-tab rule/shadow presence is a weak assertion (not exact appearance/contrast); measured values are retained in the JSON. Baseline tabs horizontal; native vertical, grouped, pinned, crowded, private and focused/hovered controls not yet tested. No actual screenshots or visual acceptance. Do not interpret these results as proving safe hit-testing, keyboard focus, full grammar fidelity or accessibility. Fixture visual geometry and layout remain deliberately independent. Research on Nova token overrides: [Mozilla theme changes](https://blog.mozilla.org/addons/2026/09/29/nova-is-here-what-changes-for-your-firefox-theme/), [Mozilla bug 2078334](https://bugzilla.mozilla.org/show_bug.cgi?id=2078334), [firefox-better-nova](https://github.com/Mangozaur/firefox-better-nova) as an investigation lead, not copied code.

Lab v0.3 read back and syntax checked using Node: all 2,304 combinations (six families × 64 seeds × two modes × three densities, hue shift 0) produced identical grammar data to v0.2 and byte-identical CSS to the standalone tested adapter. Only exporter/version text changed; v0.3 preview was not separately rendered. Prior v0.2 checkpoint and validation remain intact. Temporary Firefox/library downloads were cleaned up after tests; no persistent VPS service or package installation.

Next: native visual capture (headed isolated Firefox, preferably Windows plus Linux) with actual chrome screenshots; inspect URL bar's shadow DOM and current Nova tokens, menu/sidebar controls, native vertical/pinned/grouped and keyboard states; verify startup userChrome loading; compare actual rendering against fixture. Then broaden the grammar library using distinct visual mechanisms, and add native translations only where they can preserve interaction and state. Avoid treating the six bounded treatments as complete or selected themes.


## Stage 9 — whole-zone surface construction and efficiency (2026-12-08)

[Standalone surface laboratory](zone-lab-01.html) · [Generator](zone-engine.mjs) · [First benchmark](zone-benchmark-01.json) · [Firefox fixture results](zone-firefox-run-01.json) · [Lazy benchmark](zone-lazy-benchmark-01.json) · [Reproduction script](zone-lazy-benchmark.mjs).

Independent active/inactive attachment anchors, seven topology presets, five junctions, three color systems in two modes. Construct continuous upper/lower planes with protruding tab contours rather than treating tabs as isolated shapes; keep geometry independent of palettes and text. The shared-path and separate-background modes are equivalent-work alternatives. Bounded cache (16 selected states); current implementation creates per-tab profiles lazily. No native Firefox chrome adapter for these zone constructions yet. Preview retains HTML controls outside SVG and exports static SVG and geometry JSON; fixed SVG fixture is scaled to viewport, not a native tab-overflow implementation.

Initial eager generator verification (Node 24.23 Linux): 1,260 selected geometry cases, 7,560 rendered cases, 52,920 color-pair checks, six rejected invalid inputs, injected seam failure detected. Full SVG generation 3,000 warm iterations, median seven rounds: 3/12/48 tabs uncached 71.234/167.512/647.621 ms versus cached 18.191/34.029/120.139 ms. Merged versus individual outputs: 17→14, 35→23, 107→59 SVG elements; 2,086→2,007, 5,520→5,191, 20,185→18,848 bytes. Gzip sizes also recorded. CPU generation only, not browser painting or actual memory measurement. Eager first-frame compilation overhead prompted lazy experiment.

Firefox 161.0 headless isolated profile, eager lab at pinned revision 2a1a03021966f181cd9e7ed4e45d2e44a0c21130: 210 fixture configurations each at 1280×814 and 500×754, zero failures; palette reused cache, tab selection and renderer toggle worked. SVG image raster comparison 35 cases: zero pixels with any channel difference above 2; maximum mean channel difference 0.000567 on 0–255 scale. Not exact pixel equality, full accessibility, visual acceptance or native chrome testing. Temporary browser and libraries removed.

Lazy profile experiment: 2,485 deep-equivalent frame comparisons versus eager revision 511f5b6c8deeebadf58fe5167fc4377707900b5c. Median 7 rounds, 1,000 cold compiler + frame iterations each. Single-state speedup 1.57×/1.99×/2.09× (3/12/48 tabs), first up to four states 0.96×/1.46×/1.68×. Adopted lazy construction in standalone engine and embedded lab at revision 917943139667374cace0decc64734f1600be263e. Browser results apply to pre-lazy revision; exact model equivalence checked separately. Keep bounded cache; avoid full-state precomputation for large tab counts. Future optimization: patch stable SVG nodes and palette variables rather than replacing full trees, avoid duplicate metric serialization on interaction, measure end-to-end paint, memory and cold costs before choosing further changes. Native application should emit static CSS/theme values without shipping a generator runtime. MDN references: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/shape and https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path.

Next: use the zone topology primitives to extend full visual worlds across frame, tabs, toolbar, side regions and popups; inspect current Nova geometry and translate native attachments with preserved interaction geometry, including grouped/pinned/vertical/overflow states. No theme identity chosen.


## Stage 10 — retained rendering and adjacent surfaces (2026-12-08)

[Surface laboratory v0.2](zone-lab-02.html) · [Retained renderer](zone-retained.mjs) · [Verification and benchmark harness](verify-zone-retained.py) · [Measured results](zone-retained-run-01.json).

Keep the original full SVG serializer as an independent reference and static export route. The retained renderer creates a stable SVG tree, maps color roles to inherited CSS custom properties, and updates only relevant contour paths and selection label attributes. Palette-only changes reuse the same compiled geometry and SVG nodes. Changed geometry updates all affected positions; changed structural counts (tabs or loose profiles) or switching strategies may rebuild the tree. The preview supports retained, merged replacement, and individual background replacement strategies. Palette role values are treated as immutable objects; they are not mutated in place. Adjacent regions add a sidebar with an active item joined to the page, a toolbar-colored menu, and an upper-plane-colored status band. Index uses editorial rules, Switchboard fitted relief, and Register stronger color boundaries. These are browser-content mockups, not native Firefox chrome modifications, and not yet a full visual acceptance review. The existing static SVG export remains the tab-zone specimen, not the expanded HTML interface.

Tested on Firefox 161.0 Linux headless, isolated temporary profile. 420 fixture combinations (seven presets, five junctions, three visible counts, two modes, two viewport widths), alternating menu and sidebar; no failures in SVG presence, horizontal overflow, panel visibility, and root/first-child identity checks. 105 pixel comparisons (seven presets × five junctions × three selection/palette states) against the independent replacement serializer had exact pixel equality in the decoded 720×116 SVGs. Deliberately corrupting an upper path changed 14.23% of pixels; the negative control was detected. Raster tests cover Index and the top zone, not all expanded surface appearances or native browser chrome.

Retained renderer benchmark: 150 alternating updates per round, one warmup and five measured rounds, median elapsed milliseconds, alternating strategy order, 3/12/48 tabs. With synchronous SVG geometry and computed-style reads, palette replacement 90/158/539 ms versus retained 23/34/93 ms; selection replacement 64/147/452 ms versus retained 31/36/67 ms. Without forced reads, palette replacement 23/41/112 ms versus retained 8/6/5 ms; selection replacement 20/54/173 ms versus retained 4/8/36 ms. Mutation observation performed separately from timing: replacement added and removed 150 SVG roots per 150 updates; retained added/removed zero nodes in these fixed-topology workloads, with 2,250 palette attribute records or 1,650 selection attribute records. This is synchronous update/style/geometry cost, not frame presentation, compositor timing, memory or power measurements. Single Linux headless run; small timings have millisecond clock granularity and should not be treated as universal speedups.

Native SVG export remains static and dependency-free; no need for a runtime generator in delivered Firefox CSS. [Mozilla front-end performance guidance](https://firefox-source-docs.mozilla.org/performance/bestpractices.html) and [MDN SVG scripting](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/Scripting) support the separation of DOM updates from layout reads. Temporary browser and dependency files removed after run; no system package installation or user profile modification.

Next priority: a native Nova zone-level attachment adapter with actual screenshots and focus/overflow/pinned/grouped/vertical state verification, then visual system composition across frame, tab strip, toolbar, sidebar and popup. Avoid spending further time optimizing the lab unless real end-to-end measurements reveal a remaining bottleneck. No aesthetic approved.


## Stage 11 — native opposing surface attachment on Firefox 162 (2026-12-08)

[Static native exporter](native-zone.mjs) · [Generated Index example](native-example/) · [Native harness](verify-native-zone.py) · [Geometry and pixel results](native-zone-run-01.json) · [Startup harness](verify-native-zone-startup.py) · [Startup results](native-zone-startup-run-01.json).

Measured Firefox 162.0 Nova baseline: horizontal tab toolbar 44px high, painted background 32px high with 6px block margins, baseline tab target 225×44, background 221×32, close control 20×20. The native adapter retains total 12px block margins but moves the background to either host edge, rounds its exposed corners, and assigns host fill and matching content ink. A shared upper band is drawn as a simple CSS gradient; nav-bar is the lower host. Opposing, reverse-opposing and conventional lower attachment are independent of the three existing color worlds. CSS is compiled ahead of time; no generator JS, observers, dynamic SVG or per-tab computation run in the installed browser. This is a bounded experimental userChrome stylesheet, not a supported Firefox extension API. The fixed 12px margin assumes the measured Nova density; other densities/platforms must be tested.

Firefox 162 headless Linux disposable profiles: 18 combinations (three palettes × three attachment strategies × two modes), 270/270 checks for background anchor/height and unchanged tab/content/close-control bounds. Crowded fixture (27 tabs, including pinned, actual overflow, 600px) 135/135 geometry checks. Grouped tabs (two) deliberately retain native background geometry; vertical orientation deliberately disables overrides and matched baseline. Grouped, split-view and multiselected tabs are exclusions, not completed custom geometry. Crowded stress test used Index sheet after Register theme installation, so only geometry assertions are meaningful. Pixel probes in Index light opposing specimen matched upper host [48,35,30] and lower host [244,234,213] exactly, with zone [193,172,145]. Native geometry run used temporary user-origin sheet registration; no startup claim based on that run.

Separate startup test: disposable zipped profile with chrome/userChrome.css and legacy stylesheets enabled, companion theme temporarily installed. Default combined light/dark CSS loaded on startup, changed correctly with native system-color preference, and programmatic selection of first tab flipped attachment; exit 0. The startup capture was produced but binary archival failed (connector base tree unavailable); the report preserves capture hash and result, not an image. No native screenshot file should be claimed. Generated sample CSS and manifest saved independently. Test profiles and temporary browser/dependencies removed, no system packages or live profile changed. The initial full report exceeded tool output limits; compact geometry results were preserved after rerun. Actual pixel evidence is limited to sampled points, not full visual acceptance. Hover/focus/keyboard/mouse/drag behavior, icon contrast, group/split/multiselection semantics, vertical custom attachment, native menu/sidebar geometry, other density and Windows rendering are not fully verified. Hard-coded background fills can suppress native hover appearance; treat as a known limitation, not proof of safe interaction. Native selector cost and paint latency are not benchmarked. Next: visually inspect captured chrome; add distinct hover/focus treatments and real interaction tests; derive margin from target density or use native tokens; implement shared seam/flare variants without clipping; then native vertical and group-aware composition. No final aesthetic chosen.


## Stage 12 — native junctions and interactive states (2026-12-08)

[Native v0.2 exporter](native-zone-v2.mjs) · [Verification harness](verify-native-zone-v2.py) · [Passing results](native-zone-v2-run-01.json) · [Six native PNG captures](native-captures-v2/README.md). v0.1 remains unchanged as reference.

Four bounded profiles (rounded, inward flare, step, slope), default world mappings Index/flare, Switchboard/step, Register/slope. Upper and lower anchors independently follow opposing/reverse topology. CSS shape() quadratic paths and polygon() clipping confined to tab-background; no changes to labels, hit regions, scrollbox or layout, no additional browser runtime. Native selection indication at the exposed edge and host fill continuity; complete shared stroke tracing is not implemented. Radius 4px by default, permitted 2–6px, fixed 12px total block inset based on measured Nova density. Grouped, split and multiselected states remain exclusions; vertical and forced-colors modes disable custom CSS. No claim of verified accessibility of those exclusions or native interaction beyond tested states.

First harness failed before tests due to removed windowUtils.sendMouseEvent. Switched to actual W3C WebDriver pointer actions (not JS-dispatched fake hover) and focus service FLAG_BYKEY. Passing test on Firefox 162.0 Linux headless disposable profile: 24 configurations (3 palettes × 2 topologies × 2 modes × 2 junction choices per world), 504/504 geometry assertions, 96/96 state assertions. 27-tab 600px pinned/overflow fixture, 189/189 geometry assertions; two grouped tabs and vertical mode retained native background geometry. Missing stylesheet negative control detected seven failures. The state checks cover pointer hover matched/fill changed, keyboard-origin focus matched/outline appeared. Actual user keyboard traversal, mouse-click/drag behavior, forced colors, split/multiselection, other densities, private/inactive windows, and Windows are still untested. Sheet registered as temporary USER_SHEET; v0.2 direct startup not tested (v0.1 startup separately passed).

Contrast model checked text on host/rest and 12% ink-mixed hover surfaces (minimum hover ratio approximately 5.48:1). Single-color focus marker was insufficient against some zone backgrounds (minimum ~1.71:1), so added two-tone black/white focus ring on unclipped content, with forced-colors fallback. Reran full harness at 078dd0c8ffc8c5306cfa98b4778325f0359d4808: all same counts passed, including actual computed outline and inset shadow colors. This verifies state activation and computed appearance, not comprehensive focus contrast against real glyphs/pixels or accessibility conformance.

Six actual PNG captures from initial passing revision d3b3d9525ce8abb7b1c6049b9a7ac05cb4313f0d committed at 96b8156e42559ce94d1ad05ceb20f11843ce83c8. Unlike the earlier failed binary archive, the base Git tree was obtained via public API and images stored as binary Git blobs. Captures show real Firefox 162 chrome (1280×85), address-bar focus and automation indicator; not screenshots of ordinary uninstrumented browser sessions. No screenshot of corrected focus state yet. Visual inspection confirms geometry but reveals subtle differences at native size and largely uniform native typography/control hierarchy. Further work should prioritize larger interface composition: region-level typography, surface transitions, seam tracing (a continuous contour stroke), contextual controls, sidebar/menu and vertical architecture. Keep the efficient static export. No additional performance benchmark or final visual choice in this pass. Temporary browser/dependency files removed; live profile untouched.


## Stage 13 — selective negative space and parallel slopes (2026-12-08)

Owner feedback: use the unusual space around flared tabs selectively to emphasize the active tab; slope all tabs in the same direction, more like a rhombus. [v0.3 native adapter](native-zone-v3.mjs) · [Test harness](verify-native-zone-v3.py) · [Passing results](native-zone-v3-run-01.json) · [Six actual chrome captures](native-captures-v3/).

Keep v0.2 as reference. New independent parameters: distributed/pocket negative space, parallel junction (left/right direction and 2–14px shear, clamped to 20% of paint width), 2–10px selected paint inset. Pocket topology (opposing only) fills the tab strip with the upper host and paints the intermediate color only inside the selected tab stack below the upper band. Selected background attaches to lower host; inactive geometry becomes visually integrated into the upper host. Static CSS, native hit target/content/close bounds unchanged. Pocket override is scoped away from grouped, split, moving, or multiselected tabs; this fallback is specified but not independently tested in v0.3. Vertical/forced-colors exclusions inherited. Parallel slope is a parallelogram with equal direction regardless of upper/lower anchor, not a mathematically equilateral rhombus. Original mirrored slopes retained as reference. The owner has not selected a final aesthetic.

Firefox 162.0 Linux headless isolated test: 12 combinations (Index distributed/pocket flare, Register conventional slope, parallel right/left, parallel right with pocket; all light/dark), three selections each, six checks each, 216/216 passing. Assertions cover native target/content/close/paint height, attachment, moving stack gradient, paint inset relative to measured stack, same computed clip path for parallel tabs, pixel sampling of pocket/host/toolbar fills (2 RGB channel tolerance). Negative control confirmed no custom pocket/clip without sheet. First run failed 18 assertions because the harness assumed native margin-insets incorrectly and used exact pixel comparison at an antialiased edge; corrected assertions against measured stack and independent expected palette, CSS unchanged, then reran. No new hover/keyboard/overflow/pinned/density/Windows/startup checks, no native performance measurement, no final visual acceptance. Prior v0.2 interaction tests not automatically evidence of v0.3 coverage.

Actual light-mode chrome captures (760×85 cropped from 1280px native window) stored in native-captures-v3 at 60d465ab5468bcca856bd94d84a4e6d35f5a21af. Capture revision 218f40853d8bb7c62089f23e71b5e5d310893cfe; same CSS as passing run. Striped address bar and robot icon are automation indicator. Visual finding: active-only pocket produces cleaner continuous strip but visible rectangular pocket edges/flare shoulders; tune pocket width and contour continuity in a future pass. Parallel design produces coordinated diagonal direction; with pocket, inactive silhouettes largely disappear against matching host, so distributed space may suit it better. Design choices are exploratory; preserve both. No generator runtime, no changes to live Firefox profile. Next: refine selective gaps and active shoulders, then further differentiate full chrome.
