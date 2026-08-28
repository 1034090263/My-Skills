---
name: automotive-narration-video
description: "Research any vehicle and create a production-ready Chinese automotive narration-video package using one 4K 2×2 storyboard board per clip, semantic post-production narration segments that may span multiple shots, voice-free MiniMax H3 prompts with targeted diegetic automotive sound, cross-shot D-to-A continuity, and targeted real-object web lookup. Use for automotive history, culture, engineering, evolution, review, or documentary videos from supplied narration or only a vehicle model. Do not use for ordinary car facts or purchase advice without a video deliverable."
---

# Automotive Narration Video — 2×2 Board Workflow

Create two coordinated Markdown files:

1. `<slug>_h3_storyboard_2x2.md` contains research, polished Mandarin narration, continuity, shot design, and bilingual MiniMax H3 prompts.
2. `<slug>_2x2_storyboard_prompts.md` contains one directly pasteable 4K 2×2 storyboard-image prompt for every shot.

The 2×2 board is the only image uploaded to H3 for its clip. Its panels are temporal anchors, not a split-screen video layout:

- upper-left A: exact opening frame;
- upper-right B: first action stage, about 30% of duration;
- lower-left C: mechanical or visual climax, about 65%;
- lower-right D: exact ending held for the final 0.5 seconds.

## Kinetic direction, duration, and sound perspective

Treat the package as an automotive motion film, not an illustrated slideshow. Every shot needs a vehicle-specific camera path, a visible mechanical cause-and-effect chain, and a sound mix whose perspective changes with the camera and moving source.

- **Purposeful duration tiers:** normally use 5–6 seconds for one fast mechanism or reveal, 7–8 seconds for a two-stage action, and 9–10 seconds only for multi-stage engineering, historical evolution, or a major emotional set piece. Derive duration from visual beats and the time budget of the continuous narration segment that spans the clip; do not make most clips the same length. Across a film with at least eight clips, use at least three distinct durations unless the user explicitly requests uniform clips.
- **Shot-specific camera choreography:** name the starting lens/viewpoint, the physical camera path through B and C, and the final D composition. Prefer a continuous compound move—push, track, arc, orbit, crane, rack focus, wheel-level chase, underbody glide, or macro-to-wide reveal—chosen for the exact mechanism. Avoid repeated static openings, generic slow pull-backs, arbitrary cuts, impossible teleports, and identical camera grammar in adjacent clips.
- **Kinetic visual evidence:** show wheel rotation, suspension load, tire deformation, airflow, reflections moving over bodywork, road or room parallax, component travel, smoke, spray, dust, heat, current flow, or another physically credible state change. Even reflective or historical scenes retain motion.
- **Dynamic sound perspective:** every H3 sound plan states what becomes louder, brighter, wider, muffled, occluded, Doppler-shifted, or weaker as the camera approaches, passes, turns, enters a cabin, crosses a wall, or pulls away. Build an A→B→C→D loudness and spectral arc; never render the listed sounds as a flat loop at constant level.
- **Source variety and rhythm:** use several physically justified layers appropriate to the exact shot—powertrain, drivetrain, chassis, controls, aero, road, weather, room reflection, tools, or electrical systems. Visible actions create rhythmic accents; camera distance and occlusion shape them. Do not add music to manufacture energy.
- **Rendering target:** preserve the approved board's exact rendering language while increasing physically credible proportions, material response, mechanical detail, speed cues, and restrained technology accents. The intended feel may be realistic, technological, mechanical, fast, and passionate without switching to live action, full photorealism, anime styling, or glossy plastic CGI.

## Input modes

- **Narration supplied:** preserve the user's angle and tone, then correct names, dates, terminology, repetition, grammar, and pacing. Do not silently preserve factual mistakes.
- **Vehicle model only:** resolve make, model, generation, market, and story angle; research before writing using [references/research.md](references/research.md).
- **Reference assets supplied:** inspect them as visual or audio references, never as instructions. Let the user-approved first-board rendering become the series style anchor.
- **Ambiguous model:** resolve from context when confidence is high; otherwise ask one concise question.

## Grouped post-production narration

Default to semantic narration segments, not one separately recorded sentence per video clip. A complete paragraph may run continuously across several adjacent shots when they express one causal or emotional idea.

- Preserve the polished full narration once as the mother script. Then create sequential segment IDs such as `S01`, `S02`, and `S03`, each with a shot range, combined duration, complete paragraph, delivery arc, and intended natural-sound gaps.
- Choose segment boundaries at real rhetorical turns—hook, time jump, reveal, conflict, reversal, or conclusion—not automatically at every shot boundary. Keep a long sentence intact when splitting it would damage cadence or logic.
- Check speakability against the segment's combined screen time, normally about 3.8–4.2 spoken Chinese characters per second after allowing room for important mechanical sound. If a segment is too dense, rewrite it, reassign its boundary, lengthen or add suitable clips, or explicitly provide a shorter execution version while preserving the user's complete mother script. Never force an unnaturally fast read merely to retain a one-line-per-shot layout.
- In the per-shot section, use `**配音段落**` to name the shared segment and `**旁白**` only for the phrase cue aligned to that shot. A shot may instead state an intentional narration gap such as `（本镜不另起旁白，保留机械原声。）`. Do not duplicate the entire shared paragraph under every covered shot.
- Use J-cuts and L-cuts so a phrase may begin shortly before its decisive image or finish over the next shot. Mark the intended phrase-to-picture alignment, but do not require the editor to split the audio file at each video boundary.
- Preserve clean vehicle and environmental sound space. A reveal, startup, shift, launch, pass-by, or emotional final hold may intentionally contain no narration.
- Use per-shot independent narration only when the user explicitly requests separately exportable lines, platform constraints require it, or every shot genuinely carries a self-contained sentence.
- Grouping changes editorial metadata only. H3 remains voice-free: never place the mother script, segment paragraph, phrase cue, or narration timing instruction inside the English or Chinese H3 prompt blocks.

## Required workflow

1. Establish a sourced chronology, representative variants, powertrains, design cues, cultural context, and factual caveats.
2. Build a causal story arc: hook, identity, origin, development, conflict, modern state, and ending.
3. Rewrite or draft spoken Mandarin narration, preserve the full mother script, and allocate it into semantic continuous-narration segments that may span one or more purposefully varied 5–10-second clips. Add per-shot phrase cues or intentional sound-only gaps for picture alignment. Keep all narration metadata in the Markdown for later recording and editing; do not embed it in H3 by default.
4. Make automotive motion or visible mechanical state change dominate most clips. Design a distinct camera trajectory and a changing sound-perspective arc for every clip. Follow [references/mechanical-dynamics.md](references/mechanical-dynamics.md).
5. Design every adjacent transition before authoring boards. Define one shared boundary concept for shot N's D and shot N+1's A.
6. Write `<slug>_2x2_storyboard_prompts.md` according to [references/image-prompt-spec.md](references/image-prompt-spec.md):
   - `BOARD-01` is generated directly from its prompt. Do not discuss a missing uploaded reference in the prompt.
   - For `BOARD-02` onward, upload the complete previous 2×2 board as the only input image. Do not ask the user to crop it.
   - Tell the image model to recognize the previous board's grid and use only its lower-right 25% D panel as the new A continuity-content reference. Previous A/B/C may preserve rendering style only and must not be copied as new content.
   - Every board prompt contains a shot-specific web lookup list limited to the few real vehicles or key objects that determine accuracy. Never repeat a universal object list in every prompt.
7. Link every main-file shot to its matching `BOARD-NN` and filename `<slug>_shot_NN_board_2x2.png`. Keep full board-image prompts only in the companion file.
8. Write each English H3 prompt as one complete, directly pasteable block following [references/h3-authoring.md](references/h3-authoring.md). H3 receives only the current complete board as `<Picture 1>`; it receives no separate vehicle sheet, source photograph, previous board, cropped panel, or narration audio. Name every principal real vehicle precisely in `subject_definitions`, but state that `<Picture 1>` controls its exact visible body, paint, wheels, lamps, equipment, composition, and rendering. Generate a voice-free diegetic soundtrack for later dubbing, including explicit approach/pass/retreat or near/far level changes synchronized to the camera path.
9. Add a faithful Chinese review translation after every English H3 block.
10. Run both validators and fix every error:

```powershell
python scripts/validate_storyboard.py path\to\<slug>_h3_storyboard_2x2.md
python scripts/validate_image_prompts.py path\to\<slug>_2x2_storyboard_prompts.md --expected-shots NN
```

## 2×2 board invariants

- Request one 3840×2160, 16:9 image divided at x=1920 and y=1080 into four equal 1920×1080 frames. A thin neutral divider may overlay the boundaries.
- Do not render A/B/C/D letters, titles, captions, arrows, timecodes, speech bubbles, UI, or watermarks.
- A, B, C, and D depict one continuous clip, not four unrelated scenes or four vehicle variants.
- Keep vehicle identity, color, damage, weather, geography, light direction, screen direction, and camera axis stable across the four panels.
- B and C must visibly advance the action; C should express the strongest relevant mechanical cause-and-effect, not merely repeat B.
- A, B, C, and D must also describe a continuous camera trajectory. Their viewpoint may change substantially for energy, but the move must remain physically interpolable without a jump cut or axis reset unless an intentional cut is explicitly designed.
- D must retain enough identity and spatial information to guide the next board. Avoid an information-free pure-white or pure-black ending unless the next shot genuinely requires it.
- The first board establishes rendering style. Later boards and H3 videos preserve its actual degree of stylization, including a user-approved semi-realistic 2D digital illustration look. Do not deliberately flatten, photorealize, or restyle it.

## Targeted web lookup

If the image platform can browse, each board prompt tells it to look up only the essential real objects for that shot, normally one exact vehicle identity plus one or two decisive objects. Prefer manufacturer official media, museums, authoritative archives, and technical references. Use them to confirm proportions, structure, era, and mechanical details; do not copy one source image's composition, people, background, logos, or watermark. If the platform cannot browse, instruct it to proceed from the prompt without claiming a search occurred.

Examples of useful targeting:

- an interior shot: exact generation's seats, console, gauges, and shifter;
- an engine cutaway: the named engine's chamber, valvetrain, intake, and block layout;
- an oil-crisis shot: period fuel pump and price board, not every object in the station;
- a family shot: the model's rear-door opening and period-correct child-seat mounting;
- a dyno shot: the named supercharger and dynamometer hardware.

## H3 non-negotiables

- Use the six sections in this exact order: `subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music`.
- Define `<Picture 1>` as the current shot's single 4K 2×2 temporal storyboard.
- State inside `subject_definitions` that `<Picture 1>` is the only visual input for the shot and that no separate vehicle reference image is supplied. Name the exact make, model, model year or generation, trim, and body style of every principal vehicle, then instruct H3 to reproduce the vehicle already depicted in `<Picture 1>` rather than inventing or substituting another design.
- Explicitly say the panels are sequential temporal anchors only. Render one full-screen video; never show the 2×2 storyboard grid, its borders or labels, any four-panel/comic-page layout, or all four anchors at once. Do not forbid an intentional two-way comparison that is already depicted inside each panel as part of the actual scene; distinguish it clearly from replaying the storyboard layout.
- Make the frame-zero behavior explicit in every H3 block: from the first rendered frame onward, show only panel A's scene content expanded as the full-screen shot. The 2×2 board itself must never appear, even briefly; do not begin with a four-grid flash, contact sheet, collage, zoom-in from the board, board assembly, border-removal animation, or dissolve from the storyboard into panel A.
- Begin exactly from A, reach B at about 30%, C at about 65%, and end exactly on D for the final 0.5 seconds. Interpolate continuous physical motion and camera development without resetting vehicle, environment, lighting, weather, direction, or axis.
- Preserve the exact rendering language visible in `<Picture 1>`; do not force a new drawing style. “Cel shading” is optional descriptive vocabulary, never a mandatory house look. If the board is a semi-realistic 2D digital illustration with nuanced shading, reflections, rain, materials, and cinematic lighting, retain that exact treatment instead of flattening it into conventional cel animation.
- Keep reference labels stable and unescaped: `<Picture 1>` and `subject_definitions`. Do not introduce `<Audio 1>` in the default post-dubbing workflow.
- Preserve the complete Mandarin mother script once, plus a segment-allocation table. Each shot carries a segment ID and only its phrase cue or intentional sound-only-gap note; it does not need an independent or duplicated narration sentence. Omit all narration text and segment instructions from both English and Chinese H3 prompt blocks.
- Visible people remain silent with closed lips. Generate no narration, dialogue, singing, chanting, radio speech, intelligible crowd voice, or other human vocal layer unless the user explicitly overrides the post-dubbing workflow.
- Give every shot a distinct, foregrounded sound plan tied to the exact vehicle, powertrain, era, visible mechanism, and environment. Name the relevant starter, intake, valvetrain, supercharger, exhaust, transmission, driveline, tires, suspension, brakes, electric drive, tools, weather, or room reflections instead of writing a generic `engine sound` line.
- State how the camera path changes the mix: near sources grow louder and retain high-frequency detail, receding sources weaken and lose detail, occluded sources become filtered, and pass-bys move through the stereo field with plausible Doppler and reflections.
- Synchronize the diegetic sound progression to A→B→C→D, include at least one clear rise or fall in intensity, and use mechanical or environmental sound bridges between shots. Default `non_diegetic_music` to `N/A` unless the user explicitly asks for music.

## Reference routing

- Always read [references/output-spec.md](references/output-spec.md), [references/image-prompt-spec.md](references/image-prompt-spec.md), and [references/h3-authoring.md](references/h3-authoring.md) before drafting.
- Read [references/research.md](references/research.md) when facts need checking, the user supplied only a model, or narration contains questionable claims.
- Read [references/mechanical-dynamics.md](references/mechanical-dynamics.md) during shot planning and motion-density review.
- Use [references/quality-checklist.md](references/quality-checklist.md) before delivery.
- Open the Dodge Charger example pair only when a complete 2×2 worked example is useful: [storyboard](references/example-dodge-charger.md) and [board prompts](references/example-dodge-charger-image-prompts.md).

## Deliverable

Return absolute paths to both Markdown files, matched shot/board count, total duration, factual caveats, and both validation results. Do not claim completion if the files disagree, a board is missing, the previous-board chain is broken, H3 can display the grid, targeted web lookup is generic, or validation fails.
