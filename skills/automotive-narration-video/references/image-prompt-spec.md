# 2×2 storyboard-board prompt specification

Create `<slug>_2x2_storyboard_prompts.md` beside the main storyboard. It generates one complete 4K 2×2 temporal board for every H3 clip.

## Required document structure

1. Title naming the vehicle and “2×2四格故事板生图提示词”.
2. Link to `<slug>_h3_storyboard_2x2.md`.
3. Shared rules for canvas, panel timing, full-previous-board reference flow, targeted web lookup, style inheritance, vehicle identity, color, and unwanted text.
4. Index with `BOARD-NN`, shot number, title, filename, and cross-shot reference relationship.
5. Exactly one sequential entry per shot.

## Reference chain

- `BOARD-01`: generate directly. The prompt starts with output and scene requirements; do not discuss a missing user image or claim to reference one.
- `BOARD-02` onward: upload the complete previous `BOARD-(NN-1)` as the only input image. Do not crop it.
- State that the image model must identify the previous 2×2 layout and use only its lower-right 25% D panel as continuity content for the new upper-left A.
- Previous A/B/C may inform rendering style only. They must not be copied as current people, vehicle positions, actions, or compositions.
- Generate a new complete 2×2 board. The current D becomes the next board's continuity source when the complete current board is uploaded.

## Per-board entry

```markdown
### BOARD-NN｜镜头 NN｜标题

**真实车型/场景规格**：准确年份、制造商、车型、代际、车身形式、版本与本镜场景。
**固定颜色与识别特征**：车色、车门、车顶线、格栅、灯组、轮拱、轮毂及关键机械特征。
**画布与格子**：3840×2160；2×2平均分割；每格1920×1080、16:9。
**建议文件名**：`slug_shot_NN_board_2x2.png`
**生成方式**：仅用于BOARD-01；直接生成序列首张四格图。
**本次生图参考输入**：仅用于BOARD-02起；完整上一张四格图，模型只读取其右下D作为连续性内容。
**联网现实核对**：只列本镜真正需要核对的车型和关键物品。
**右下 D 用途**：说明下一张直接上传本张完整四格图并自行读取D；末镜写全片最终停帧。

**完整 2×2 四格故事板生图提示词（可直接复制）**

~~~text
一条独立、完整、可直接提交的提示词
~~~
```

## Canvas and panels

- Request one 3840×2160, 16:9 image.
- Divide at x=1920 and y=1080. Each panel is a complete 1920×1080, 16:9 movie composition.
- A upper-left: exact opening at 0%.
- B upper-right: first action stage at about 30%.
- C lower-left: strongest mechanical or visual action at about 65%.
- D lower-right: exact ending for the final 0.5 seconds.
- Do not draw A/B/C/D letters, labels, titles, arrows, subtitles, timecodes, speech bubbles, UI, or watermarks.

## Direct prompt contents

Every code block repeats all information needed for that board:

- output size and equal 2×2 layout;
- exact vehicle identity, assigned color, recurring design cues, and era;
- environment, weather, light, people, clothing, props, and spatial layout;
- camera viewpoint, height, angle, lens character, framing, and continuous development across A–D;
- explicit A, B, C, and D descriptions with times derived from the clip duration;
- visible motion or loaded mechanical state appropriate to the vehicle and narrative;
- a shot-specific, physically continuous camera path with lens character, height, angle, movement direction, amplitude, speed, and the viewpoint reached at every panel;
- speed and mechanism evidence appropriate to the scene: wheel rotation, tire load, suspension travel, airflow, moving reflections, parallax, smoke, spray, dust, heat, current, tool motion, or component travel;
- exact continuity boundary received from the previous board and handed to the next;
- the established rendering language and negative geometry/text constraints;
- its shot-specific web lookup targets;
- for BOARD-02 onward, the complete-previous-board input rule and lower-right-25% selection rule.

## Targeted web lookup

Do not repeat a generic catalog of possible objects in every board. Select only the few objects whose real appearance determines the current shot, normally one exact vehicle plus one or two decisive items.

Write both a short metadata line and a direct prompt sentence, for example:

```text
生成前若平台具备联网检索能力，本镜只搜索并核对以下现实对象：1966 Dodge Charger的四独立桶椅、贯穿式中央控制台、模拟仪表和地板排挡。优先制造商官方资料、博物馆、权威档案和技术资料；只校准结构与年代细节，不照搬单张图片。平台不支持联网时直接依据本提示词生成。
```

Use manufacturer official media, museums, authoritative archives, and technical references. Do not copy one source image's composition, people, background, logos, watermark, or other distinctive expression.

## Continuity and style

- Shot N's D and shot N+1's A must describe the same transition state, object location, direction, light, and color relationship.
- Do not require pixel-identical copying or manual cropping. Continuity comes from the complete previous board plus explicit D-region selection.
- Preserve generation, door count, proportions, color, wheels, lights, damage, and attached equipment within a board.
- The actual approved `BOARD-01` rendering becomes the style anchor. Later boards may inherit a polished semi-realistic 2D automotive illustration if that is what BOARD-01 establishes. Do not force a flatter, more realistic, painterly, anime, or glossy 3D restyle.
- D should preserve meaningful identity unless an information-free frame is essential. For a bright transition, retain a mirror rim, silhouette, wheel, lamp, or other useful anchor.
- Preserve physically credible vehicle proportions and materials while allowing restrained technical overlays, luminous flow visualization, and cinematic speed cues when relevant. Do not turn the approved semi-realistic 2D look into live action, full photorealism, anime, or glossy plastic 3D.

## Camera and motion progression

- A establishes both the action and camera momentum; avoid beginning every shot from a stationary display view.
- B visibly advances the mechanism and moves the camera to a new purposeful distance or angle.
- C shows the strongest mechanical cause-and-effect and the most revealing dynamic viewpoint.
- D resolves the compound camera path and provides a usable continuity state. Viewpoint change can be energetic but must remain physically interpolable without unexplained teleportation, axis reversal, or random lens reset.
- Adjacent boards should vary their dominant grammar: do not repeat the same low chase, static split screen, orbit, or slow pull-back in consecutive shots unless continuity specifically requires it.

## Main-file linkage

Each matching shot contains:

```markdown
**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-NN`完整2×2四格故事板。
**生图提示词**：`BOARD-NN`，建议文件名 `slug_shot_NN_board_2x2.png`；链接到本文件对应锚点。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A、B、C、D的时间与内容摘要。
```

Keep full board-generation prompts out of the main storyboard.
