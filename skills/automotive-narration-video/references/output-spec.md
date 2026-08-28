# 2×2 automotive narration package output specification

Produce two coordinated Chinese Markdown files:

1. `<slug>_h3_storyboard_2x2.md`
2. `<slug>_2x2_storyboard_prompts.md`

The main file contains English H3 blocks and Chinese review translations. The companion contains all 4K 2×2 board-image prompts. Shot numbers, `BOARD-NN` IDs, titles, vehicle identities, colors, filenames, panel timing, and transitions must agree.

## Main-file sections

Use this order unless the user supplies a house format:

1. title and production metadata;
2. research basis, sources, and factual caveats;
3. unified visual, vehicle, narration, sound, and 2×2 reference rules;
4. companion board-prompt map;
5. full mother script, grouped narration table, and storyboard overview with total duration;
6. cross-shot D-to-A continuity plan;
7. shot-by-shot storyboard and bilingual H3 prompts;
8. final quality-control summary and cited sources.

Metadata states subject, language, aspect ratio, approximate duration, clip range, narration-rate assumption, one-image H3 limit, 2×2 workflow, post-production voice policy, and music policy.

## Research and narration

- Source important dates, specifications, regulatory claims, and current status using authoritative pages.
- Label disputed lore and conflicting figures.
- Present the polished full narration once, then divide it into semantic continuous-narration segments that may cover multiple adjacent shots. Do not repeat the full segment paragraph under every shot.
- Use natural spoken Mandarin. Default documentary delivery is about 3.8–4.2 Chinese characters per second.
- Calculate speakability against each segment's combined shot duration. Reserve visual or natural-sound lead-ins, decisive mechanical accents, and D endings where they matter instead of filling every second with voice.
- Preserve intentional voice-free gaps for startup, shift, launch, pass-by, mechanism reveal, or final environmental decay.

## Visual and style bible

Define:

- exact identity cues and representative color for every generation or trim;
- linework, shading, material detail, color behavior, texture, and forbidden style drift;
- how badges, text, plates, and logos are handled;
- `BOARD-01` as the initial rendering-style anchor;
- later boards and H3 preserving the approved style actually visible in BOARD-01, including semi-realistic 2D digital illustration when accepted;
- one complete 2×2 board as the only `<Picture 1>` for each H3 clip;
- narration retained as post-production editorial text and excluded from H3 by default;
- no reference audio or generated human voice in H3;
- shot-specific, foregrounded diegetic automotive/environmental sound and `non_diegetic_music: N/A` by default.

## Narration and overview tables

Before the shot list, include:

1. the complete polished mother script once;
2. a grouped narration table with segment ID, covered shot range, combined duration, full paragraph, approximate delivery rate, emotional arc, and intentional sound-only gaps;
3. a per-shot overview with each shot's segment ID and phrase-to-picture cue.

Default to one continuous recorded audio file per semantic segment, not one audio file per clip. The same segment may cross several shot boundaries through J-cuts or L-cuts. If the user explicitly requests independent per-shot lines, switch modes and make each line self-contained.

Include at least: shot, title, duration, era/topic, `BOARD-NN`, narration purpose, dominant motion/mechanism, and transition out. Avoid rows whose only action is people looking, paperwork appearing, a stationary car, or camera movement; compress or attach these beats to mechanical cause-and-effect.

## Continuity plan

Define every adjacent handoff. Shot N's D and shot N+1's A share one boundary concept and agree on object location, direction, light, color, and sound bridge.

The board-generation chain is:

- BOARD-01: direct generation, with targeted online reality checks if supported;
- BOARD-02 onward: upload the complete previous board, no crop; image model selects the lower-right 25% D as continuity content for new A;
- previous A/B/C may carry style only and must not be copied as current content.

Continuity also preserves vehicle generation, door count, proportions, color, wheels, lamps, geography, time of day, and narration logic.

## Per-shot structure

```markdown
### 镜头 NN｜标题｜N 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-NN`完整4K 2×2四格故事板。H3 不再接收独立车型参考图；提示词点名真实车型，实际外观严格按 `<Picture 1>` 中已经画出的车辆生成。
**生图提示词**：`BOARD-NN`、建议文件名和指向伴随文件的链接。
**四格时间锚点**：A 0%、B约30%、C约65%、D最后0.5秒。

**动画画面 / 场景 / 人物**：...
**镜头语言**：...
**配音段落**：SNN｜覆盖镜头NN–NN｜连续录制或本镜原声留白说明。
**旁白**：只写与本镜画面对位的短语提示，或写“（本镜不另起旁白，保留机械原声。）”。不要在每个镜头重复整段配音。
**H3原声（无旁白、无配乐）**：逐镜针对的环境、发动机、传动、轮胎、悬挂、制动或电驱声音；旁白仅供后期录制。
**衔接进入**：...
**衔接出去**：...

**English H3 prompt（可直接复制提交）**

~~~text
六段式完整英文提示词
~~~

**中文完整对照翻译（仅供审核，不提交 H3）**

~~~text
完整中文对照
~~~
```

## H3 direct-use requirement

Every English block independently contains:

- `<Picture 1>` defined as the current 2×2 temporal storyboard;
- a declaration that `<Picture 1>` is the sole visual input and no separate vehicle reference image is supplied;
- the exact make, model, model year or generation, trim, and body style of every principal vehicle, with the model name establishing identity while the vehicle depicted in `<Picture 1>` controls exact on-screen appearance;
- complete vehicle and style identity;
- the no-grid rule: panels are sequential anchors only, output is one full-screen clip, and the four anchors are never displayed together; an intentional in-scene two-way technical comparison may remain only when it is already depicted inside each panel and is not the 2×2 storyboard layout;
- an explicit frame-zero rule: the first generated frame is already panel A's scene content filling the 16:9 output; the reference board never appears before it, behind it, around it, or during any transition;
- A at 0%, B around 30%, C around 65%, D in the final 0.5 seconds;
- continuous physical interpolation with no reset of identity, environment, lighting, weather, direction, or camera axis;
- exact action, camera, continuity, synchronized shot-specific diegetic soundscape, explicit no-human-voice rule, and no-music rule. The narration remains outside the H3 block for later dubbing.

The user copies one H3 code block, uploads one complete current board as `<Picture 1>`, and generates the clip without a separate vehicle image or reference audio. Narration is recorded and mixed afterward.

## Timing

- Default clips: 5–10 seconds unless the user requests another supported range.
- Use 5–6 seconds for one fast mechanical beat, 7–8 seconds for two-stage action, and 9–10 seconds only when three or more readable states, a multi-generation montage, or a major finale needs the space.
- Derive the exact duration from spoken-character count, natural-sound lead-in, action complexity, and the final D hold. Across eight or more clips, use at least three distinct durations unless uniform timing is explicitly requested.
- One principal visual or mechanical idea per clip. One narration idea may span several adjacent clips.
- Check narration density over the complete segment range, not each shot in isolation. Rewrite, regroup, or adjust suitable clip durations when a segment does not fit; do not demand unnatural delivery.
- D remains readable and held for the final 0.5 seconds so the next board can receive it.

## Dynamic direction and sound

- Each per-shot camera field specifies lens/viewpoint at A, continuous movement through B and C, movement amplitude and speed, and the stable D composition.
- Avoid generic camera text such as only “slow push” or “pull back.” Tie the move to the visible mechanism and vary the camera grammar across adjacent shots.
- Every H3 sound plan names several physically present sources and states how their loudness, frequency detail, stereo position, Doppler behavior, occlusion, and reflections change as camera and vehicle distance changes.
- The sound progression follows A→B→C→D and contains a readable intensity arc instead of a constant ambience loop.
- The visual target combines real proportions, credible materials and mechanical response with restrained technological accents, speed, and passion while preserving the approved 2D rendering language.
