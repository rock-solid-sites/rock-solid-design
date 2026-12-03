# Game-informed geometric design research
**Recorded:** 2026-12-03 · **Status:** exploratory research; not a released kit or change to the approved website contract.

Companion: [source intake and attribution register](sources.md). Existing authority: [website foundation](../../site-language.md), [Treatment C schematic grammar](../../schematic-grammar.md), [October handoff](../../session-handoffs/2026-10-27/README.md). The new direction extends rather than replaces these documents. No production CSS, logo, package version, site deployment, or release approval follows from this note.

## Owner direction

Develop a publicly releasable geometric kit informed by game interfaces, not a gaming UI skin. Extract visual construction principles from puzzle/strategy games and other examples, independently design the resulting assets, and cite the influences. Preserve the existing warm-paper, minimalist monochrome RSS identity. A more expressive structural/display-weight treatment serves engineering diagrams, charts and illustrations; a restrained treatment serves the site, blog and reading surfaces. An intermediate interface treatment is a research option, not a requirement to build an app.

Bevels are optional and independently composable. Corners may be square, rounded, chamfered, asymmetric or mixed; local single/double parallel lines adjacent to a chamfer, edge reinforcement and other subtle perimeter details are expressly desirable. Do not bevel everything. Do not add neon HUD effects, ornate textures, forced decoration or high information density. Mini Metro, Into the Breach and Opus Magnum are positive visual references when effects are stripped away. Factorio and EXAPUNKS are not suitable visual targets because their screens are too busy for this purpose; their functional lessons are separate. BlazBlue is an example of maximalist use of related frame principles, not the intended aesthetic.

## Research synthesis

The source-derived findings are detailed under stable IDs in [sources.md](sources.md). The following are RSS interpretations and hypotheses, not claims made by the original authors.

- [J01] NieR:Automata suggests a coherent identity can come from abstracting a source motif (e.g. parallel lines or terminal marks) instead of importing an existing aesthetic. Start monochrome and add effects only if justified.
- [J02] The D×2 case suggests geometric consistency does not demand uniform silhouettes; normal rectangles and horizontal baselines provide a stable contrast to angular forms. Test readability rather than assuming novelty improves it.
- [J03] Tokyo Chronos suggests connecting choices to a specific conceptual source and removing redundant frames. Engineering drawing conventions, dimension marks, hatching and construction lines are candidate RSS motifs, not adopted standards.
- [J04–J06] The Japanese workflow and construction sources suggest explicit rules, acceptable/unacceptable examples, isolated component specimens, editable sources and a shared asset collection.

## Geometry inventory

The supplied yellow-on-dark frame specimen sheet is a reference for perimeter variation, not a palette or asset source. Its origin URL was not supplied in the conversation; do not redistribute it until attribution and rights are established. The supplied game screenshots likewise are research inputs only, with the first game unidentified and the second described by the owner as BlazBlue (exact title/version unverified).

| Primitive/operation | Variations to explore |
| --- | --- |
| Corner | Per-corner square, radius, bevel; different depths; selective/alternating/opposed cuts |
| Edge | Straight, interrupted, offset step, inset/outset notch, extension |
| Transformation | Uniform horizontal/vertical shear; candidate rotation, reflection, scaling, translation and projection; distinct from taper or local corner cuts |
| Stroke | Hairline, normal, heavy; segment-local weights; tapered/short reinforcement |
| Secondary line | Parallel single/double marks, inset contour, nested outlines, index/tick marks |
| Fill | Empty, paper, neutral tonal fill, solid ink; meaningful contrast |
| Junction | Explicit attachment ports, square/circular nodes, branch points and termination |
| Composition | Orthogonal grid, network, stacked planes/isometric projection, nested regions |
| Annotation | Labels, dimensions, legends, figure references when informative; no fake identifiers |

The owner liked the asymmetric and parallel-mark studies. No fixed mapping of shapes to states, no compulsory token values, and no final SVG geometry have been approved. Earlier illustrative values (editorial ~0.75–1px stroke and 4–8px chamfer; intermediate ~1.5–2px and 6–10px; schematic ~2.5–4px and 12–24px) are candidate ranges only, dependent on display scale. The prior schematic specification's 3–4px primary stroke at ~560px width remains the existing baseline, not silently replaced. Keep connectors meaningful; use labels and legends for semantics, never color or geometry alone. No invented technical claims.

## Public kit collection

Separate research tracks: RSS-specific language and independently useful game-inspired kits. The collection is a project concept, not a named or implemented product. Each kit should be recognizably influenced by its source's construction principles without reproducing proprietary graphics, distinctive screen arrangements, logos, icons, text, fonts or assets. Use neutral content across all kits to compare visual identity independently of the original games. No implication of affiliation.

Candidate specimen categories: empty frames; corner treatments; edge details; typography and hierarchy; rule/linework; nodes and connector topology; spatial layering/projection; charts and annotations; small editorial callouts; a sparse engineering diagram. Compare simple operations individually before combining them. Maintain the same test content, dimensions and scale for comparative sheets, and retain negative examples. Catalogue by geometry, linework, projection, composition, ornamentation, density, tone and rendering method, rather than relying solely on game genre.

Research sequence: concept → motif → primitives → isolated specimen sheets → composition rules → applied designs. Record reasons to omit a mark as well as reasons to use one. Prefer lightweight static CSS/SVG and semantic HTML; renderer-independent geometry and optional procedural generation are candidate approaches, not architectural commitments. Shader work is a separate technique with potential crossover (see Generative Art Research); effects are not a prerequisite.

## Validation and release gates

Inspect legibility and contrast at intended sizes, mobile reflow, both light/dark environments where supported, browser fallback and performance on modest hardware. Retain semantic HTML, text alternatives for graphics, useful captions, keyboard access and visible focus for interactive variants; avoid motion/JS dependencies for static illustrations. No claim of WCAG conformance or reader-tested comprehension without evidence. Compare results with the already-approved RSS visual baseline and existing Treatment C studies, then seek owner approval. Evaluate augmented-ui and The Monospace Web before choosing dependencies; native CSS corner-shape requires support/fallback checks. Keep SVG/CSS/code source editable.

Before any public kit release: cite primary source title, author/team, date, original URL, figure/section reference and access status for each material influence; keep translation/paraphrase separate from RSS inference. Record original author/licence notices for reused code and assets and compatibility with distribution terms. Attribution alone does not grant permission to copy; do not ship screenshots, proprietary assets or third-party fonts without rights. Independent recreation and review are required. The repository's MIT licence governs eligible original contributions, not linked third-party works. The final kit name, licence scope for any new assets, implementation, API and release remain open.

## Checkpoint refinement — geometry, representations and engineering-first implementation (2026-12-03)

Owner refinement: add **shearing** explicitly to the geometric vocabulary. Unlike a local bevel, an affine shear displaces one coordinate in proportion to another (horizontal or vertical), preserves parallelism, and can apply to a shape or group. Distinguish true shear/parallelogram from taper/trapezoid, unequal corner cuts, and rotation. Preserve horizontal text baselines where appropriate (J02); geometry and content transforms need not be identical. Study uniform/even shears as isolated specimens alongside mixtures of local modifications. Rotation, reflection, scaling, translation and projection are further candidate operations, not new requirements for every artifact.

Frame, network and layer are complementary **representations within one language**, not alternative design kits or mutually exclusive component categories. Frame represents boundary/containment; network represents relationships and topology; layer represents spatial depth or projected internal arrangement. The owner's dimensional analogy is conceptual rather than mathematical: local framed units, planar relational structure, and an approximation of depth through isometric views (interpreting the repeated “Frame” in the last clause as “Layer”). An artifact can use one, several independently, or all three in concert. A frame may enclose a graph or projected layers, a network node may contain either, and layers may carry their own boundaries and relationships. Do not require a literal isometric projection for every layered composition or infer semantic meaning from shape alone.

### Representation is an open pre-build research question

Do not begin by assuming the product must be a conventional UI component kit, a React framework, a design-tool export, a JSON scene graph, a new DSL, a generator, or a general-purpose runtime. First apply the existing RSS engineering ethos: static HTML where suitable, semantic HTML and progressive enhancement, minimal avoidable computation, constrained-device/network performance, accessibility, open and editable source, dependencies justified by measurable benefit, verification rather than claims. The already-approved design contract remains unchanged. Distinguish authoring source, optional build-time transformation, delivered browser artifact, and documentation/test representation; they need not share a format. A static artifact should not require a runtime merely because a generator was used during authoring.

Evaluate both human and AI development cost. Explicit geometry and stable semantics, local edits, independently testable small units, reproducible outputs, concise discoverable examples and a single authoritative representation can reduce ambiguity/repeated agent work. Avoid large indirection chains, invented abstractions or generated output that must be manually synchronized; do not presume a custom DSL is more efficient than native SVG/HTML/CSS. Reuse decided deterministic operations rather than asking an agent to repeatedly infer path coordinates or styling. Assess actual edit/verification effort, useful output per computation, bytes/DOM complexity, script and dependency overhead, build/runtime work, accessible output, and maintainability on equivalent tasks. These are evaluation dimensions, not measurements or established performance claims.

Candidate comparative experiment (not commissioned implementation): use the same small specimen set (sheared editorial frame, sparse network, layered projection and combined technical illustration). Compare direct native authoring, small deterministic build-time helpers over standard formats, and a compact declarative geometry representation only if evidence warrants it. Keep information and accessibility equivalent; test both initial construction and a subsequent geometry/relationship edit, measure resulting browser output and model-assisted work, then choose the simplest sufficient representation or permit different authoring forms with shared constraints. No requirement to resolve this question now; no architecture, dependency, format or API selected.

### Agent-first programmable design language — direction refinement

Owner direction (2026-12-03): treat the design language itself as a potentially programmable architecture, deliberately optimized for agent use rather than merely exposing a conventional human-oriented UI kit to agents. The normal authoring path should let an agent express design intent and compose established operations without repeatedly calculating geometry. Retain the underlying mathematics and low-level construction capabilities for inspection, extension and exceptional cases; do not make them the required path for routine work. This is a design/research objective, not selection of a particular API, DSL, service, tool protocol or renderer.

Candidate principles: (1) deterministic reusable geometric operations and defaults; (2) composable frames, networks and layers sharing the same language; (3) concise, discoverable operation contracts with meaningful inputs, outputs, constraints and errors; (4) local changes that automatically preserve dependent geometry where explicitly specified; (5) independently inspectable and editable output with a clear route to lower-level operations; (6) mechanical checks for supported invariants, without equating those checks with aesthetic judgment, accessibility or factual correctness. An agent remains responsible for the actual informational content, selection of visual emphasis and exceptional design decisions. Avoid hidden semantic inference, gratuitous wrappers, compulsory agent orchestration, or runtime overhead on delivered static artifacts. Direct human authoring must remain possible.

Optimize for successful design changes per unit of agent effort, not merely minimum prompt or source length. Compare the same construction and modification tasks with/without programmable operations, measuring time, repeated reasoning/calculation, failures and correction attempts, context required, verification cost, output fidelity and delivered browser cost. Include an unfamiliar agent using only a compact entry point and a deliberate unsupported/exceptional operation to test discovery and escape paths. Agent-first optimization is an explicit goal, while the interface shape and implementation remain open.
