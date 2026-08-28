# MiniMax H3 authoring for 2×2 temporal boards

Use full-reference Ref2VA: the current shot's complete 2×2 board is `<Picture 1>`. The default automotive workflow is post-dubbed, so H3 receives no narration audio and defines no `<Audio 1>`.

## Exact section order

Every English prompt uses these six sections, in English, with Mandarin only inside spoken dialogue:

```text
subject_definitions:
...
summary:
...
retention_analysis:
...
detailed_description:
...
overall_soundscape:
...
non_diegetic_music:
N/A
```

## Required board definition

Define the image directly:

```text
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Picture 1> is the sole visual input for this shot. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. The four panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video.
```

Then define scene, rendering language, vehicle, and audio subjects as needed. Example:

```text
<Subject 1> is the complete scene and composition established across <Picture 1>, including the correctly depicted vehicle, environment, people, props, lighting, color design, camera viewpoint, and spatial layout.
<Subject 2> is the exact 2D automotive illustration rendering visible in <Picture 1>, including its current degree of stylization, outlines, material detail, reflections, and cinematic lighting.
<Subject 3> is the exact [model year, manufacturer, model, trim, body style] already depicted in <Picture 1>. The written model name establishes vehicle identity, while <Picture 1> exclusively controls its exact visible body proportions, door count, stance, paint, lamps, wheels, glasshouse, attached equipment, reflections, and current condition; reproduce the pictured vehicle and do not substitute, redesign, or restyle it.
```

Name the vehicle even when no separate car sheet exists. Do not describe the board as merely a loose style reference and do not ask H3 to search for or infer a replacement vehicle design. For multi-vehicle boards, define every principal vehicle separately with its own exact identity and pictured position.

Keep labels unescaped and identical in every section.

## Summary and retention

Use a concise task prefix such as:

```text
[keyframe completion + reference generation + audio reference] ...
```

Include one retention line for every label. The board line should say:

```text
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
```

Use only supported visible-reference relationship markers: `fully_preserved`, `partially_preserved`, `attribute_transfer`, and `weak_reference`. Do not add an audio retention entry in the default post-dubbing workflow.

## Mandatory temporal rule

Open `detailed_description` with this meaning, adapted only for duration if needed:

```text
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors.
```

Immediately preserve actual board rendering:

```text
Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, shading behavior, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it. Do not impose generic cel shading unless that treatment is actually visible in <Picture 1>.
```

Do not assume the first board must be flat cel shading when the user approved another 2D illustration treatment. In this workflow, “cel shading” means discrete, relatively flat light-and-shadow color regions with limited gradients; it is only a valid descriptor when the supplied board visibly uses it.

## Playback description

After the temporal rule, write the clip in visible chronological order. Include:

- starting composition and exact A state;
- movement toward B, then the mechanical/visual cause-and-effect reaching C;
- camera framing, angle, amplitude, speed, lens character, and focus behavior;
- one physically continuous camera trajectory from A through B and C into D, including how distance and viewpoint change rather than remaining fixed;
- controlled transition into D and a final 0.5-second hold;
- exact vehicle identity locks and no generation, door-count, wheel, lamp, geometry, or color drift;
- a synchronized diegetic audio sentence that follows the visible A→B→C→D action and identifies the exact engine, drivetrain, chassis, control, electric, or environmental sources involved;
- `Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, radio voice, or other human vocalization; all visible mouths remain closed.`;
- `Continuity in:` and `Continuity out:` at the end of `detailed_description`.

Keep one `[Shot 1]` for a normal 5–10-second clip. Use internal cuts only when essential and timestamp later shots.

## Grouped narration metadata stays outside H3

The editorial narration may be organized as one semantic segment spanning several clips. The main Markdown can include a mother script, `SNN` segment table, per-shot `**配音段落**` metadata, phrase cues, J-cut/L-cut notes, and intentional narration gaps. None of that belongs inside an H3 prompt.

- Do not generate one narration instruction merely because each clip has its own H3 block.
- Do not copy a segment paragraph or per-shot phrase cue into `summary`, `detailed_description`, `overall_soundscape`, or the Chinese H3 translation.
- A shot marked as a narration gap still receives a complete, prominent diegetic sound plan.
- The editor records and mixes each semantic segment continuously across its assigned shot range after H3 generation.

## Relationship to board generation

H3 receives only the current complete `BOARD-NN` as `<Picture 1>`. It does not receive the previous board, online lookup images, original car sheets, or separate panel crops. The previous-board chain was used only while generating the current board.

The no-grid rule is absolute even when the reference visibly contains four panels. The output must be one full-screen continuous video beginning directly with A content at frame 0. The board may not flash onscreen before the shot or be used as an opening layout, transition, contact sheet, collage, or zoom source. If an intentional two-way comparison is already depicted inside every panel as actual scene content, it may remain, but H3 must never reproduce the 2×2 board, its divider cross, or four simultaneous anchors.

## Audio

`overall_soundscape` contains only plausible visible or environmental sound: wind, rain, room tone, roadway ambience, engine, intake, exhaust, tire, suspension, gearshift, doors, switches, fuel pump, tools, electrical relays, or other relevant sources. Do not generate crowd vocalization in the clean post-dubbing source track.

Do not add a siren merely because a police car is present. Keep the H3 source track free of human voice and use mechanical or environmental sound bridges for continuity; narration is mixed later.

Make the soundtrack useful before later voice-over mixing:

- name the exact sound-producing systems appropriate to the vehicle and era;
- keep the defining engine or mechanical layer prominent rather than faint background ambience;
- describe its temporal change from A through D and its spatial position or room/road reflection;
- explicitly couple the mix to camera and source distance: near mechanisms gain level and high-frequency detail, receding sources weaken, occlusion filters them, and a pass-by moves across the stereo field with plausible Doppler and changing reflections;
- give the sound a readable rhythm from visible mechanical events and at least one intensity rise or fall; never keep every layer at one constant level;
- avoid generic reuse of the same `V8 rumble` wording across unrelated shots;
- generate no reference-audio relationship, speaker ID, `<d>` dialogue, or voice instruction.

Default:

```text
non_diegetic_music:
N/A
```

Only add music when explicitly requested.

## Kinetic rendering and duration

- Keep the board's actual style, but emphasize real vehicle geometry, convincing material response, suspension and tire load, airflow, moving reflections, mechanical precision, restrained technical light accents, and readable speed.
- Energy comes from camera motion, vehicle mechanics, parallax, and diegetic sound—not from an imposed glossy-CGI restyle or music.
- Match the authored duration: 5–6 seconds for a single rapid mechanism, 7–8 for two stages, and 9–10 for complex multi-stage action. Do not stretch a simple beat merely to match neighboring clips.

## Chinese review translation

Translate the complete English prompt, including board definition, retention, temporal rule, rendering preservation, action, camera, voice-free diegetic sound rule, continuity, soundscape, and `N/A`. Preserve `<Picture 1>`, subject labels, and the A/B/C/D meanings. Keep the mother script, `**配音段落**`, per-shot `**旁白**` cue, and narration-gap notes outside this translation.
