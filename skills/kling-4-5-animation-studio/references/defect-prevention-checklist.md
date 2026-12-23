# Kling 4.5 Animation Defect Prevention Checklist

Use these sample-driven suggestions as draft checks. Separate what was requested, what is visible or audible, and the proposed revision. Numeric recipes are starting points. Preserve explicit creative constraints.

| Observed Failure Mode | Benchmark Source | Concrete Prompt Fix |
| :--- | :--- | :--- |
| **Prompt overload -> melting shapes & unread gags** | *Office Jam* (15s one-take) | Cap surreal one-takes to **1 core visual transformation per 3 seconds**. Cut stacked surreal side-gags so each beat breathes. |
| **3D weightless contact & water morphing** | *The Dojo Duel* (0:18 disarm, 0:29 water) | Bind exact `Contact Dynamics` (wrist grip, recoil, momentum pause), use a locked overhead/steady angle during fluid climaxes, and limit slow motion to 1 signature splash. |
| **Fast grapple limb/clothing tangling** | *Classroom Takedown* (~8s) | Separate fighters with `GEOGRAPHY LOCK` + high-contrast outfits, keep close grappling to 1.5s-2s, and cut to a clean wide or throw beat before limbs tangle. |
| **Rushed or missing outcome** | *Fire and Frost* ending and *Noir Biker* beat 23 | Work backwards from the result. Check the affected subject before cutting to a reaction. Use a shared view for diverging routes or a closer view for a contact point. See [beat capacity](beat-capacity.md). |
| **Copy-pasted background crowds** | *A Crane and the Bulldog* | Never write "rows of identical silhouettes". Explicitly state varied heights, costumes, poses, and staggered reaction timing (`Nothing repeats in an even rhythm`). |
| **Abrupt hard-cut rhythm** | *Noir Biker* F085→086 | Choose an action match in E or a visible intermediate view in D. A wipe alone cannot establish a continuous path. See [visual continuity](visual-continuity.md). |
| **False cut counts** | *Noir Biker* F421–433 | Compare both sides of a flash and the next clear frames. Record uncertain hidden transitions separately. Count planned cuts independently of beats, flashes and analysis segments. |
| **Attention lost between actors** | *Noir Biker* F086–140 | Retain one trace from A while introducing B through light, motion or sound. Show both routes again before a reversal. |
| **Color leakage or unreadable words** | *Noir Biker* F095 and F341–350 | Audit tail lamps, sparks and specular highlights. Remove conflicting accent colors and text bans. For exact typography consider a clean plate and a separate cue list. See [drawing and lettering controls](dynamic-perspective.md). |
| **Missing liquid/secondary physics** | *Half Portion* (split bowl) | Explicitly describe secondary splatter/spill when containers break, and add subtle organic hand-drawn wobble so straight architectural lines do not look stiff. |
| **Small-prop morphing in micro-cuts** | *The Leaky Panel* (0:17-0:22) | Keep small handheld props bold in silhouette and single-colored; avoid introducing 3+ tiny new props inside a 5-second micro-cut burst. |
| **Smear/flash frame artifacts** | *Foosball* (smear/flash frames) | Keep B&W impact flashes to 1-2 frames max and anchor smears along a single clear directional vector rather than omnidirectional blur. |
| **Action silhouette lost in dark chaos** | *Winter Escape* (0:15 coat kick) | In low-key/dark scenes, anchor key action objects with a bright contrast highlight or rim light so moving silhouettes stay legible. |
| **Dialogue lip-sync ruined by VFX** | `kling-vfx-oneshot` | Keep spoken lines short (1-2 lines per 10s), wrap exact words in `{...}` or `「...」`, and drop foreground VFX to rim-light/color-spill during speech. |
| **Accidental hard cuts mid-one-take** | Pure One-Take testing | Reinforce zero cuts at both ends of D. Use a single trajectory per beat and require a visible midpoint. In E limit cuts to the named boundaries and check for repeated motion. |
| **Collage zoom-in artifact in Frame 0** | Multi-panel keyframe testing | Never place a multi-panel storyboard grid into Frame 0 when zero hard cuts are required. Always use a clean full-bleed `0:00` First Frame, and put any flexible multi-panel spatial waypoint sheet strictly in the Reference slot on multi-reference models. |
| **High-pacing 2-3s micro-beats melting into slop** | 45s 16-beat Pure One-Take testing | Keep all 2-3s micro-beats inside **one coherent physical world** driven by external hazards, near-misses, physical contact feedback, and a countdown goal (never unrelated surreal morphs); anchor orientation with one high-contrast trailing element and one 3-4s storm-eye quiet contrast beat at 60%-70%. |
