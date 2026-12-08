# Workspace candidates 01 — native Firefox 162

Two provisional whole-interface directions following [visual rebaseline](../theme-baseline-findings.md). No final visual identity or user approval. Original static CSS only, no third-party source copied or additional runtime.

## Continuous

[CSS](continuous/chrome/userChrome.css) — cool neutral palette; active tab connected to the navigation plane; thin top accent; native inactive tabs, icons and hit geometry.

![Light](revised-captures/continuous-light.png)

![Dark](revised-captures/continuous-dark.png)

[Compact](revised-captures/continuous-compact.png) · [Menu](revised-captures/continuous-menu.png) · [Sidebar](revised-captures/continuous-sidebar.png)

## Framed

[CSS](framed/chrome/userChrome.css) — blue-gray frame, inset page, subtle 1px boundary, 9px browser container radius, separate sidebar, selected tab with lower accent.

![Light](revised-captures/framed-light.png)

![Dark](revised-captures/framed-dark.png)

[Compact](revised-captures/framed-compact.png) · [Menu](revised-captures/framed-menu.png) · [Sidebar](revised-captures/framed-sidebar.png)

## Verification and review

Actual native Linux/X11 screenshots at 1280×800, Firefox 162.0, using same fixture as [reference themes](../theme-baselines-02/README.md), five titled tabs and favicons, bookmarks, built-in light/dark mode. Two rounds of five states per direction, twenty images, no reported script errors. Initial captures at 8bf59b3f5c8bdd5180a2a460af46bc9624489ddc (CSS f52448a1a3a8fce5f3636c90525c2f48ac386339); revised captures at 477961cde8433b4335ae4e7899bc37031a682aca (CSS/harness 80e2982e21148822bdd00819ccf6c3103e860ce7). First inspection found stale #appcontent and #urlbar-background selectors; replaced page selector with measured .browserContainer, replaced URL selector with native variable trial, and coordinated application panelview background/text. Actual revised page radius is 9px; no screenshot evidence of changed URL radius under automation. Native account promo remains purple; sidebar body and bottom corners retain some native appearance. Do not interpret current menu/sidebar as complete theme coverage.

Continuous selected background is 221×41, flush against nav at y=44; native tab target 225×44 normal and 225×36 compact; close control 20×20. Margin reduction did not reduce tab-row height. Actual selected content viewport y=114.33 normal/96.33 compact; Framed y=119.33/101.33 (1266px wide, page left=7). Compare stock browser region y=112.33/94.33 and WaveFox 100.33/86.33, noting baseline region vs selected browser differs by internal separator. Continuous has not achieved density target; no claim of space saving. Framed visibly coherent perimeter, but still close to stock composition. Both share a similar palette and native control grammar; distinction is mainly attachment and viewport architecture, not comprehensive visual identity. No selective flare or shear in this round, deliberately. Need user visual review before further geometry.

Capture harness [capture-workspace-candidates.py](../capture-workspace-candidates.py); [first results](captures/results.json), [revised results](revised-captures/results.json). In both rounds native menu and sidebar were opened and state measured; main light/dark, Continuous menu and Framed sidebar captures inspected visually; remaining captures not individually inspected in full. Striped field and robot icon are genuine WebDriver indicator, not design. Temporary Xvfb with extracted libraries and relocated xkbcomp used; no OS package installation. No Windows, keyboard traversal, drag, overflow/group/pinned, forced-color/private fallback or native performance qualification in this pass. User profile untouched. No independent finish reviewer invoked; this is an in-thread visual specimen review, not release acceptance.

Next: use these provisional baselines to examine density and full-interface distinction, rather than add cosmetic shapes by default. Obtain user visual judgment; then introduce selected-tab pocket/parallel shear only where supporting the composition. Preserve source and snapshots.
