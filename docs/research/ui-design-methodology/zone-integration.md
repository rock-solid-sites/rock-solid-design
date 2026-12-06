# Zone-integrated browser chrome — research extension

Date: 2026-12-06. Exploratory, not approved or native-tested.

Owner observation: earlier systems did not exploit the whole interface area. Active and inactive tabs can independently connect to the upper or lower edge of their enclosing zone. The tab strip should be treated as a shared composition, not a row of standalone controls. This extends the Stage 3 attachment operation, and supersedes the assumption in visual-worlds-01.json that a local contour is sufficient.

## Construction model

Represent three adjacent planes: upper frame/title region, central tab zone, lower navigation/toolbar region. An anchor describes the painted surface relationship, not position of the interactive tab element or the position of the whole strip. Independently configure active and inactive anchors (none, upper, lower, both); optionally join inactive tabs as a continuous rail, cut recesses into a plane, or extend a selected plane through the toolbar and content boundary. Set the contour and corner treatment by attachment edge (e.g. upper-attached tabs round their lower corners, lower-attached tabs round their upper corners). Joining a plane includes matching fill, interrupting a boundary seam where appropriate, and eliminating the visual gap. A line above a detached tab is not attachment.

Initial topology specimens (active / inactive):
- Floating / floating: control baseline.
- Lower / none: selected page joins navigation plane.
- Upper / none: selected surface descends from title/frame plane.
- Lower / upper: alternating opposing planes; selected joins toolbar, inactive descend from frame.
- Upper / lower: reverse opposing planes.
- Both / lower: selected bridge spans frame to toolbar, other tabs join lower plane; bridge may need two-plane material matching or a distinct intentional transition.
- Recess / upper: selected negative space interrupts an upper rail, lower region remains separate.
- Lower / lower: continuous shared lower rail with dividers and a different active material; not all boundaries need be identical.

Use fixed tab labels, width, icon positions and toolbar controls. First compare topology at a fixed palette; then vary plane materials (paper, enamel, translucent-looking solid pigment, two-tone graphic fields), seam weight, contour and typography. Use a deliberately low-ornament baseline. Compare first/middle/last selection, pinned/grouped tabs, hover, focus, inactive window, maximized/restored, overflow and vertical orientation. For vertical tabs, map logical adjacent edge and outer edge to sidebar/content relationship rather than blindly rotating all labels and icons.

## Native implementation constraints

The prior Nova adapter changed computed local decoration only; no claim of true attachment or overlap. A real adapter needs to measure #TabsToolbar, #tabbrowser-tabs, .tab-stack, .tab-background, #navigator-toolbox and #nav-bar in the target release. Candidate mechanisms: fill inheritance or shared custom properties, background-only pseudo-elements, controlled seam masking and border joins. Preserve tab hit areas, native focus outlines, close/pin/group marks, window caption controls and drag region. Account for gaps between planes, browser layout in both orientations, and theme contrast in both modes. Prefer not to transform interactive elements. Verify actual chrome screenshots, computed bounds and pointer/focus behavior in disposable profiles. Do not infer visual success from a radius or box-shadow check.

## References

- WaveFox: https://github.com/QNetITQ/WaveFox — attached-tab option and multiple shapes. Secondary description: https://hysenlabs.com/projects/qnetitq-wavefox
- Mozilla Australis Windows tab implementation history: https://bugzilla.mozilla.org/show_bug.cgi?id=738491 — selected tab and toolbar joined through matching background and seam treatment.
- Community experiments: https://www.reddit.com/r/FirefoxCSS/comments/1rs19h0/rounded_tabs_with_bottom_flare_and_clearer/ — flared joints and group-line conflict; https://www.reddit.com/r/FirefoxCSS/comments/1wvmqc1/folderstyle_tabs_solid_slanted_overlapping_with/ — overlapping slanted folders.
- https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/theme — native palette capabilities and limitations.

No third-party implementation copied. Native geometry adapter and v0.3 remain intact. Next visual-world pass should treat the entire browser chrome, side region and webpage boundary as surfaces in one composition; the top/bottom anchors are a new independent grammar axis, not a new aesthetic.
