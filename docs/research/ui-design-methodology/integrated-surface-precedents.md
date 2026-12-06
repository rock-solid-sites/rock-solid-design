# Integrated surface design — comparative precedents

2026-12-06. Follow-up to [zone integration](zone-integration.md). Scope: actual prior design concepts, not another family of speculative tab silhouettes. Documentation and reference images surveyed; source implementations not audited or run. No third-party assets copied.

| Reference | Relevant mechanism | Evidence |
|---|---|---|
| Firefox GX | Continuous accent boundary traces selected contour; configurable shape | https://github.com/Godiesc/firefox-gx |
| Firefox Better Nova | Selected tab flared at bottom, matching toolbar fill, darkened strip | https://github.com/Mangozaur/firefox-better-nova |
| WaveFox Nova | Four attached-tab variants, configurable shapes and options | https://github.com/QNetITQ/WaveFox |
| Firefox Australis | Shared background, toolbar shadow, seams, restored/maximized states | https://bugzilla.mozilla.org/show_bug.cgi?id=738491 |
| Original Chrome | Tab acts as title/container for associated toolbar and content | https://blog.chromium.org/2008/10/content-not-chrome.html |
| Opera One | Tab islands introduce group-level containment, boundaries and colors | https://press.opera.com/2023/04/25/opera-one-developer/ ; https://blogs.opera.com/desktop/2026/01/opera-one-r3-new-browser-update/ |
| ShyFox | Perimeter as functional region; independently revealed panels | https://github.com/Naezr/ShyFox |
| FrameUI | Inset viewport, sidebar and bottom navigation enclosed in frame | https://github.com/insomnia-creator/FrameUIforFirefox |
| Haiku Stack & Tile | Partial title tabs, stacking/tile relationships, tab-to-window binding | https://i18n.haiku-os.org/userguide/data/export/docs/userguide/en/gui.html |
| Photoshop | Dock/float/stack panels; selected panel tabs merge with surface | https://helpx.adobe.com/photoshop/desktop/get-started/learn-the-basics/dock-undock-panels.html ; https://helpx.adobe.com/photoshop/desktop/get-started/learn-the-basics/stack-floating-panels.html |
| Blender | Editor regions, repositionable upper/lower headers and tool settings | https://docs.blender.org/manual/en/4.4/interface/window_system/regions.html |
| Renoise | Four regional frames, independent color and shading/texture controls | https://tutorials.renoise.com/wiki/Main_Screen ; https://tutorials.renoise.com/wiki/Preferences |
| Visual Studio | Docked document/tool windows; inherits contextual tab tokens | https://learn.microsoft.com/en-us/visualstudio/ide/customizing-window-layouts-in-visual-studio ; https://learn.microsoft.com/en-us/visualstudio/extensibility/ux-guidelines/shared-colors-for-visual-studio |
| Qt Widgets | Rounded/triangular North/South/East/West tab geometries and separately rendered frame | https://doc.qt.io/qt-6/qtabbar.html ; https://doc.qt.io/qt-6.12/style-reference-containers.html |
| Qt Advanced Docking System | Reusable docked, stacked, floating regions | https://github.com/githubuser0xffff/Qt-Advanced-Docking-System |
| Blinc | Orientation-reversible concave notch; Chrome-style tab is the reverse of a hanging dropdown | https://blinc.rs/docs/dev/widgets/notch ; https://blinc.rs/docs/dev/web/example-gallery/chrome_tabs_demo |

## Transferable mechanisms

1. Shared fill and seam suppression as a surface union, not just a tab shape.
2. Concave junction (flare) with reversible orientation; use geometric construction rather than manually drawing each individual shape.
3. Continuous boundary tracing as one path across adjacent components; separate accent from semantic selection.
4. Intermediate group-level surfaces between control and frame (nested, segmented, tiled).
5. Contextual visual inheritance: component appearance depends on host region, not only component type.
6. Perimeter and negative space as functional interface geometry, with dock/float/reveal transitions.
7. Region-level material, typography, density and hierarchy, including independent orientation.

Evidence distinction: lower attachment of selected browser tabs is well documented; upper/lower attachment in general is documented in Qt/Blinc/Blender, but this pass did not locate a confirmed browser theme that simultaneously attaches active tabs to one edge and inactive tabs to the opposing edge. Do not claim existing adoption or novelty of that exact construction. Continue searching actual code/screenshots for inverted and opposing anchors. The proposed topology operations are independently implementable.

Next: inspect WaveFox and Firefox GX boundary mechanisms, Better Nova and Australis junction implementation, Blinc reversible notch, and professional docking constraints; implement original region-level construction as a reusable operation, then compare the same operations in several distinct full-interface design identities. Preserve native input and focus, drag regions, overflow, vertical layout, group and pin behavior. No browser test or new visual system approved by this research.
