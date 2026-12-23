---
name: kling-4-5-animation-studio
description: "Plan and diagnose 15–45s Kling 4.5 animation prompts for anime, 2D, 3D and mixed media. Use for hard-cut scenes, uninterrupted one-takes, high-speed chases with matched cuts, camera continuity, action timing, comic lettering, or first/last frames and waypoint boards. 可灵 4.5 动画、追逐运镜、动作衔接、分镜与一镜到底。"
allowed-tools: image_gen
---
# Kling 4.5 Animation Studio

Use the user's brief to choose a visual track and an editing mode independently. Distinguish design instructions, visible sample evidence and proposed fixes. A published prompt alone cannot establish a model limit, exact generation settings or the absence of editing.

## When to Use

- The user wants to create a 15s to 45s Kling 4.5 animation short (Anime, 2D, 3D CGI, or Hybrid mixed-media).
- The user wants multi-shot hard-cut storytelling, comic-panel animation, deadpan mixed-media comedy, or high-impact anime/3D combat in a single Kling 4.5 generation.
- The user wants continuous action across several moving shots, or explicitly requests an unbroken one-take.
- The user wants optional First Frame (or paired First + Last Frame) keyframe anchors, or a multi-panel spatial waypoint reference board plus physics-grounded Kling 4.5 prompts.
- The user wants to diagnose and fix Kling 4.5 animation issues such as prompt overload, accidental cuts in one-takes, 3D water/contact morphing, copy-paste crowds, or rushed climaxes.

## Workflow

### Step 1: Lock Track, Editing Mode, Duration, Aspect Ratio, Input Mode, and Audio

Confirm or state sensible defaults for six parameters before drafting:

1. **Animation Track** (see [four animation tracks](references/four-animation-tracks.md) for examples):
   - **Anime**: Sakuga combat, extreme flight one-takes, fisheye comedy, hand-drawn VFX duels, or living manga pages (Kling 4.5's strongest track).
   - **2D**: Rough noir sketch, floating monochrome comic panels, lineless vector/Flash chase, or experimental musical (strongest style-adaptive motion).
   - **3D**: High-end PBR 3D game cinematic (strong lighting/water atmosphere, higher morphing risk in fast contact).
   - **Hybrid**: Pinscreen engraving or multi-technique mixed-media (2D + hyper-real gross-up + stop-motion clay + low-poly 3D).
2. **Editing Mode**:
   - **Multi-Shot Hard-Cut Mode** (A/B/C) for independent setups, deliberate resets, three-act sports, dialogue or comedy. Mark planned cuts explicitly.
   - **High-Pacing Pure One-Take Mode** (D) for an unbroken path from start to finish. Explicit zero cuts or 一镜到底 takes precedence over chase genre. A change of attention can happen within the shot.
   - **Continuous Action Across Cuts** (E) for a chase, fight or rally where angle changes are welcome and movement must carry through the edits. 连续动作 can span cuts. For ambiguous requests state the assumed cut policy. A fixed shot count N implies N−1 boundaries.
3. **Duration**: `15s` (single gag or tight duel), `20s-25s` (chase or comedy escalation), `30s` (multi-shot VFX buildup + clash), or `45s` (full three-act story or 16-beat pure one-take).
4. **Aspect Ratio**: `16:9` (default), `21:9` (epic 3D duels or noir chases), `9:16` (vertical viral shorts), or `4:3` (pinscreen/retro craft).
5. **Input Mode**:
   - **Pure Text-to-Video (Default for 2D/Hybrid Hard-Cut)**: Best when rapid multi-shot hard cuts or shifting graphic layouts make a single static keyframe restrictive.
   - **First Frame Anchor (or Paired First + Last Frame)**: Default for **Pure One-Take Mode** and whenever the user supplies character sheets or wants strict likeness/costume lock. For 60s-90s continuous journeys, chain `KF1 -> KF2 -> KF3` as First/Last Frame relays.
   - **Multi-Reference Spatial Waypoint Board (Multi-Reference Models Only)**: Place clean full-bleed `KF1` in the First Frame slot and a lossless multi-panel reference board in the **Reference slot**, dynamically sizing the spatial waypoint grid (e.g., 1x2, 1x3, 2x2, 2x3, or 3x2 alongside a character strip) to match the plot's key spatial milestones rather than hardcoding a fixed grid.
6. **Audio Mode**: Default to **diegetic physical Foley + timed silence** (`no music`) or minimal single-instrument punctuation. Add dialogue only where it serves comedy or character beats.

### Step 2: Optional Keyframe Anchor Generation (When Keyframe Mode Is Active)

When First Frame, First + Last Frame, or Multi-Reference Waypoint mode is chosen, generate keyframes sequentially with `image_gen`:

1. **Generate the Clean Full-Bleed First Frame (Turn 1)**: Match the target aspect ratio, pass any uploaded character sheets in `image_references`, lock the exact animation medium, enforce a single unified borderless frame with zero text/watermarks, and stage the `0:00` composition at **peak opening action** (especially in Pure One-Take Mode).
2. **Generate the Paired Last Frame or Reference Board (Turn 2, optional)**:
   - For **First + Last Frame**: Pass the generated First Frame in `image_references` and write a focused evolution instruction preserving identical art style, palette, lighting direction, and spatial reachability while updating only the end action state.
   - For **Multi-Reference Spatial Waypoint Board**: Build a clean lossless multi-panel sheet (left vertical character turnaround strip + right-hand spatial waypoint grid whose panel count and layout adapt to the story's key milestones, such as 1x2, 1x3, 2x2, 2x3, or 3x2, separated by thin 2px dividers with zero printed text/numbers) and upload it strictly in the **Reference slot** (never as Frame 0 in Pure One-Take Mode, which causes zoom-in artifacts).
3. **Apply Prompt Subtraction**: When keyframes lock character appearance and environment, trim redundant static descriptions from the video prompt so the model focuses its attention budget on motion, camera trajectory, physics, and audio.

### Step 3: Direct Story Beats, Acting, and Optics

For short or prompt-only requests, apply relevant checks internally and preserve the requested output format. Use these references only when applicable.

- For multi-actor timing, dense beats or a missing payoff, read [beat capacity](references/beat-capacity.md). Reserve time for visible consequences before adding flourishes.
- For E, complex paths in D or changes of subject, read [visual continuity](references/visual-continuity.md). Plan the shared view, action phase and destination of each handoff.
- For drawn speed, liquid perspective or requested comic words, read [dynamic perspective](references/dynamic-perspective.md). Choose the permitted lettering treatment before compiling the template.

Treat the following timing patterns as starting points. Preserve explicit duration, camera, accessibility, text and sound constraints.

1. **Pacing and Stability Budget**:
   - **In Multi-Shot Hard-Cut Mode**: A 45s scene can use three acts or 7–10 shots. A still reaction suits deadpan comedy. For continuous movement a decelerating follow can provide the pause.
   - **In Continuous Action Across Cuts**: Mark shots separately from beats. Match incomplete actions at cuts and require an intermediate view for difficult continuous moves. Show the outcome before the reaction.
   - **In High-Pacing Pure One-Take Mode (Zero Hard Cuts)**:
     - **0:00 Peak Action Hook**: Start already mid-crisis (e.g., blown backward off an exploding tower) rather than a slow static crouch.
     - **Hazard-Driven 2-3s Micro-Beats (~15-16 beats in 45s)**: Achieve viral short-video pacing without triggering *Office Jam*-style melting by keeping every beat inside **one coherent physical world** driven by external hazards, near-miss dodges, physical contact feedback, and a countdown goal (never unrelated surreal geometry transformations).
     - **Continuous Connectors and Single 3D Vector**: Open and close with the explicit zero-cut lock (`ONE UNBROKEN CONTINUOUS SINGLE-TAKE CAMERA MOVE. ZERO cuts, NO hard cuts, NO jump cuts, NO fades, NO black frames.`). Start every beat with `Continuing smoothly`, `Without cutting`, or `Camera continues seamlessly`, assigning **one clear continuous 3D camera trajectory** per beat.
     - **Natural Kinetic Wipes**: Use waterfall curtains, mist clouds, smoke plumes, or foreground pillars sweeping across the lens to bridge spatial transitions cleanly without cutting.
     - **Storm-Eye Quiet Contrast Beat (3-4s around 60%-70% mark)**: Break out of chaos into calm sky/light for a brief breath and eye-line lock on a secondary countdown stake (e.g., a closing gate) before the final sprint.
     - **Continuous Visual Anchor**: Lock one high-contrast trailing element (billowing star-embroidered train, glowing wing edges, or crimson scarf) plus one persistent landmark so spatial orientation never drifts.
2. **Meisner Acting and Physical Business**:
   - Express intent through concrete physical behavior, posture, props, and eye life (micro-saccades, blink timing, gaze leading head turns) rather than abstract emotion labels.
   - For a wordless change in status, repeat a gesture with a different intention. A rider's urgent grip on a hat at the start becomes a relaxed adjustment after escape. Establish the outcome before relying on this echo.
3. **Degree-Based FOV and Spatial Locks**:
   - Specify camera optics in degrees instead of vague focal lengths: `180°` circular fisheye, `100°-107°` immersive ground/water wide, `84°` interior/flight chase wide, `63°` master view, `47°` dynamic combat/normal, `29°` close-up.
   - Add a `GEOGRAPHY LOCK` for fast exchanges. Separate actors by silhouette, light shape, route or permitted accent colors. Keep monochrome scenes achromatic. Update screen direction when an on-screen turn motivates it.
4. **Tier-2 Combat Physics and Graded Impact Frames (For Action Clips)**:
   - Bind physical causality at every strike or near-miss: exact contact point, recoil vector, material debris (splinters, water crown, sparks, wind shear), and real-time `Lighting Interaction` (color spill on wet surfaces and faces).
   - For heightened drawn action consider a brief impact hold or contrast accent. When flashes are excluded, show recoil, displaced material or a held pose at stable exposure. Reserve slow motion for a chosen impact.

### Step 4: Compile the Kling 4.5 Animation Prompt

Select from [prompt templates](references/prompt-templates.md). Adapt example timings, palettes, text, audio and camera rules to fit the brief. Replace conflicting defaults before delivery.

- **Template A (12-Module Master Skeleton)**: For complex narrative, comedy, or manga multi-shot shorts.
- **Template B (Three-Act 45s Action/Sports Skeleton)**: For structured `PART 1 / PART 2 / 3` action duels.
- **Template C (Mixed-Media Deadpan Comedy Skeleton)**: For locked-camera multi-technique comedy with `[Mixed-Media Tricks]`.
- **Template D (High-Pacing Pure One-Take / Zero Hard-Cut Skeleton)**: For 15s-45s unbroken single-take shorts with 2-3s hazard-driven micro-beats, continuous connectors, natural kinetic wipes, storm-eye quiet contrast beat, and optional spatial waypoint reference bindings.
- **Template E (Continuous Action Across Cuts)** for moving shots joined on action. Keep its cut list separate from D's zero-cut instructions. For an explicit three-act structure, B can borrow E's action matching.
- **Lettering**: when any word is requested, read [lettering options](references/dynamic-perspective.md). In-scene words require a single specific trigger, exact allowed spelling, readable hold, layering and exit. For post-production, keep words outside the generation prompt and give entry/exit times, direction, placement and foreground mask (explicitly say when nothing overlaps).
- **Add Cross-Timestamp State Locking (`KEEP` / `Maintain Consistency`)**: Explicitly state when props, damage, or costumes change state.
- **Format Dialogue Cleanly**: Wrap exact spoken lines in `{...}` (English) or `「...」` (Japanese/Chinese), specify speaker, language, and vocal delivery, keep lines brief, and reduce foreground VFX during speech.

### Step 5: Run Defect Audit and Deliver

Before presenting the final prompt, use the [defect checklist](references/defect-prevention-checklist.md) for the selected mode.

- [ ] No prompt overload (hard-cut beats breathe; pure one-take 2-3s micro-beats stay inside one coherent physical world driven by hazards rather than unrelated surreal morphs).
- [ ] In D, reinforce zero cuts at both ends and follow one legible path through intermediate views. Use a quiet contrast beat when it suits the brief. A supplied first frame should be a clean image.
- [ ] Crowd and background variety stated explicitly (never write "identical silhouettes").
- [ ] 3D fast-contact and fluid moments have explicit weight, recoil, and bounded splash behavior.
- [ ] For E, check cut count, time coverage, handoffs, and inherited prop or light states. In any mode, check conflicting text and palette requirements.
- [ ] When delivering word cues, specify how long the complete word can be read and what passes in front of it, even if the cue uses an empty background.
- [ ] A resolved action visibly changes the relevant subject or environment. Use a shared wide view for diverging routes or a close view for precise contact.
- [ ] Dialogue, Foley and planned shots fit the requested runtime with no unintended gaps or overlaps. For an already rendered draft, align by events. Label unobserved events and untested fixes.

For a full production brief deliver the items below. For diagnosis, revisions or prompt-only tasks return just the requested material. Generate images only when requested.

1. Optional generated First/Last Frame images inline (if Keyframe Mode was used).
2. A compact Chinese director summary (track, editing mode, duration, aspect ratio, pacing structure, and key consistency locks).
3. The complete copy-pasteable Kling 4.5 English prompt.
4. When useful, suggest a low-resolution timing and continuity pass before the final render. Check the available output settings for the chosen tool.

## Gotchas

- **Surreal overload vs. hazard-driven micro-beats**: Cramming unrelated surreal geometry transformations into a 15s-45s one-take causes *Office Jam*-style melting. High-pacing 2-3s micro-beats stay sharp only when driven by coherent physical hazards, near-misses, and one persistent world.
- **Accidental cuts in one-takes**: Writing vague transitions like "Next, we see..." or assigning conflicting camera vectors inside one beat causes Kling 4.5 to insert unwanted hard cuts. Always lock zero cuts at both ends and use `Continuing smoothly` / `Without cutting` with one 3D trajectory per beat.
- **Multi-panel collage in Frame 0**: Putting a storyboard grid into First Frame in Pure One-Take Mode forces the model to awkwardly zoom into a sub-panel or hallucinate panel borders. Always use a clean full-bleed `0:00` First Frame and place any multi-panel waypoint sheet strictly in the Reference slot on multi-reference models.
- **3D morphs more easily than Anime/2D**: Keep 3D camera moves deliberate, use steady angles during fluid climaxes, and reserve rubbery off-model smears for Anime/2D.
- **Literal crowd wording backfires**: Always specify varied sizes, heights, angles, and staggered timing instead of "identical silhouettes".
- **Climax payoff sizing**: Check that the audience can identify the decisive change when watching muted. Preserve intentional ambiguity if requested.
