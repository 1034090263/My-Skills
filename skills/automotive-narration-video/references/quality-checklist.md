# Final quality checklist — 2×2 workflow

## Facts and narration

- Exact vehicle identity is resolved; related models and translated nicknames are not conflated.
- Dates, generations, trims, engines, performance, racing, police, film, regulation, production, and current status are sourced.
- Disputed lore is labeled.
- Narration has a hook, causal progression, turning point, and ending. Semantic segments may span multiple clips; each complete segment is speakable within its combined assigned duration without an unnaturally fast read.
- The complete mother script appears once, followed by a clear segment-to-shot allocation. Per-shot fields contain only phrase cues or intentional narration-gap notes rather than duplicated full paragraphs.
- Segment boundaries follow rhetorical turns instead of every shot boundary; J-cut/L-cut alignment and important sound-only gaps are identified.

## Shot timing and motion

- Shot numbers and `BOARD-NN` IDs are sequential and matched.
- Default clips are 5–10 seconds; overview and detailed totals agree.
- Films with at least eight clips use at least three distinct durations unless uniform timing was explicitly requested; simple beats are shorter and complex multi-stage beats are longer.
- Each clip contains one principal narrative beat.
- Automotive motion or visible mechanical change dominates most clips; passive people, paperwork, exhibitions, and lifestyle beats stay brief.
- Motion varies across engine, drivetrain, controls, chassis, braking, steering, airflow, fuel, thermal, and electric systems.
- Aggressive driving occurs only in appropriate controlled settings.
- Every shot names a purposeful camera path from A to D, and adjacent shots do not rely on identical static, orbit, chase, or pull-back grammar without a continuity reason.
- Each shot includes visible speed or mechanical evidence instead of relying on camera movement alone.

## Board files and reference chain

- Both `<slug>_h3_storyboard_2x2.md` and `<slug>_2x2_storyboard_prompts.md` exist.
- Every clip links to one matching `BOARD-NN` and filename.
- Every board prompt requests one 3840×2160 2×2 image with four equal 1920×1080 panels.
- Every board explicitly defines A opening, B about 30%, C about 65%, and D final 0.5 seconds.
- BOARD-01 directly describes generation and does not talk about a missing user reference image.
- BOARD-02 onward uploads the complete previous board as the only input image; no manual crop is requested.
- Later prompts tell the image model to use only the previous lower-right 25% D as continuity content for new A, while previous A/B/C preserve style only.
- D and the next A share subject position, direction, light, color, and transition state.
- Previous A/B/C are not copied into the new board as content.
- D retains useful identity unless an information-free transition is genuinely required.

## Per-shot web lookup

- Every board has a targeted lookup line naming only the few real objects that determine that shot's accuracy.
- The lookup is specific to the shot: exact vehicle plus one or two key objects, not a repeated universal list.
- Preferred sources are manufacturer official media, museums, authoritative archives, and technical references.
- Lookup instructions say to verify structure and era, not copy one image's composition, people, background, logos, or watermark.
- Non-browsing platforms are told to proceed from the prompt without claiming a search.

## Vehicle and rendering continuity

- Recurring cars keep generation, model year, trim, body style, door count, proportions, color, wheels, lamps, glasshouse, and key details.
- Different generations may use distinct representative colors; the film is not monotonously gray.
- BOARD-01 establishes the actual rendering style. Later boards and H3 preserve it rather than forcing a new style.
- User-approved semi-realistic 2D digital automotive illustration is allowed; no sudden switch to live action, full photorealism, painterly art, anime-character styling, or glossy 3D CGI.

## H3 prompts

- Every English block is self-contained and directly pasteable.
- Six sections appear once and in order.
- `<Picture 1>` is defined as the current complete 2×2 temporal board.
- `<Picture 1>` is explicitly the sole visual input; the prompt asks for no separate vehicle sheet, source photo, previous board, or cropped panel.
- Every principal vehicle is named precisely, while its exact generated appearance is locked to the vehicle already depicted in `<Picture 1>`.
- The prompt explicitly forbids showing the 2×2 grid, its borders or labels, any four-panel/comic-page layout, or all four anchors at once; any intentionally retained two-way comparison is clearly distinguished from the storyboard layout.
- The first generated frame is already panel A's scene content filling the screen; the prompt explicitly forbids a board flash, collage, contact sheet, board assembly, zoom-in from the grid, crop animation, or dissolve from the four-panel reference.
- Playback begins at A, reaches B around 30%, C around 65%, and holds D for the last 0.5 seconds.
- Motion interpolation does not reset vehicle, environment, lighting, weather, direction, or camera axis.
- The exact rendering language of `<Picture 1>` is preserved.
- Generic cel shading is not imposed when `<Picture 1>` instead shows nuanced semi-realistic 2D shading, reflections, rain, materials, or cinematic lighting.
- The complete Mandarin mother script and grouped segment paragraphs remain in editorial sections for later recording. Each shot contains a segment ID plus a phrase cue or intentional narration-gap note; no narration, segment instruction, or `<d>` dialogue appears inside H3 blocks.
- H3 blocks contain no `<Audio 1>`, speaker ID, voice-reference instruction, narration, dialogue, singing, chanting, radio speech, intelligible crowd voice, or other human vocal layer unless the user explicitly requested an override.
- Every shot includes `**H3原声（无旁白、无配乐）**` with a distinct sound plan appropriate to its exact vehicle, era, visible mechanism, and environment.
- `detailed_description` synchronizes the named diegetic sounds to A→B→C→D; `overall_soundscape` keeps them prominent, spatially placed, and mechanically specific instead of generic.
- Both `detailed_description` and `overall_soundscape` state how level, frequency detail, stereo position, Doppler, occlusion, or reflections change with camera/source distance; the mix contains a clear intensity arc and is not a flat loop.
- The exact approved rendering language is preserved while real proportions, materials, mechanical response, restrained technology accents, and speed cues remain readable.
- Visible people remain silent with closed lips.
- `Continuity in:` and `Continuity out:` agree with the continuity table.
- `overall_soundscape` contains relevant ambience and physical sound only.
- `non_diegetic_music` is `N/A` unless music was explicitly requested.
- A complete Chinese review translation follows each English block.

## Mechanical validation

Run:

```powershell
python scripts/validate_storyboard.py path\to\storyboard_2x2.md
python scripts/validate_image_prompts.py path\to\2x2_storyboard_prompts.md --expected-shots NN
```

Use `--allow-music` only when the user explicitly requested music. Fix every error; review every warning.
