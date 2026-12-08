# Firefox 162 reference-theme comparison — corrected captures

Actual 1280×800 X11 root screenshots, Linux, disposable profiles, Firefox 162.0. Captures share five local fixture pages, meaningful labels/favicons, bookmarks, selected second tab and identical webpage content. Native built-in light/dark themes explicitly enabled. Striped URL bar and robot icon are Firefox's WebDriver automation indicator, not part of any theme. This is not a Windows screenshot or independent compatibility/accessibility certification. The previous headless set (theme-baselines-01) is diagnostic only: inactive light-mode labels were invisible in the system-theme configuration and popup windows missing from WebDriver screenshots. Ordinary uninstrumented launch attempts failed to select the intended page; successful corrected run still uses WebDriver on a virtual display. Not all 20 captures independently inspected pixel by pixel; sampled main light/dark, menu and sidebar captures verified visually; all measurements archived. No external theme source copied into this repository.

## Stock Nova

Firefox 162.0; explicit built-in light/dark themes.

![Light](nova-light.png)

![Dark](nova-dark.png)

[Compact](nova-compact.png) · [Menu](nova-menu.png) · [Sidebar](nova-sidebar.png)

## WaveFox Nova

QNetITQ/WaveFox @ d37f05502d122041db6041053d212556390b9e5d (Dec 3); attached tabs, Shape=3, Toolbar.Roundings=2.

![Light](wavefox-light.png)

![Dark](wavefox-dark.png)

[Compact](wavefox-compact.png) · [Menu](wavefox-menu.png) · [Sidebar](wavefox-sidebar.png)

## Proton Anti-Nova

JibsouX/firefox-proton-anti-nova-theme @ 124170f0c737f62f07cddf3004860b449cb1a9f1 (Dec 8).

![Light](anti-nova-light.png)

![Dark](anti-nova-dark.png)

[Compact](anti-nova-compact.png) · [Menu](anti-nova-menu.png) · [Sidebar](anti-nova-sidebar.png)

## Firefox Custom CSS

DionatanFelipe/firefox @ 06b28f03145789b9dca0a1923d3214df69bc936c (Nov 5).

![Light](custom-light.png)

![Dark](custom-dark.png)

[Compact](custom-compact.png) · [Menu](custom-menu.png) · [Sidebar](custom-sidebar.png)

[Measured results](results.json) · [Capture harness](../capture-display-baselines.py) · [Original fixture](../capture-theme-baselines.py) · [X11 capture support](../capture-headed-baselines.py).
