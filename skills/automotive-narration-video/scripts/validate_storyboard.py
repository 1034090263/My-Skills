#!/usr/bin/env python3
"""Validate structural invariants of an automotive narration storyboard Markdown file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


SHOT_RE = re.compile(
    r"^###\s+镜头\s+(\d{1,3})\s*[｜|].*?[｜|]\s*(\d+)\s*秒\s*$",
    re.MULTILINE,
)
FIELD_ORDER = (
    "subject_definitions:",
    "summary:",
    "retention_analysis:",
    "detailed_description:",
    "overall_soundscape:",
    "non_diegetic_music:",
)
SHOT_MARKERS = (
    "**H3原声（无旁白、无配乐）**",
    "**生图提示词**",
    "**四格时间锚点**",
    "**English H3 prompt",
    "**中文完整对照翻译",
)


def next_fenced_block(text: str, start: int) -> str | None:
    match = re.search(r"```(?:text)?\s*\n(.*?)\n```", text[start:], re.DOTALL)
    return match.group(1) if match else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown", type=Path)
    parser.add_argument(
        "--allow-music",
        action="store_true",
        help="Do not require non_diegetic_music to be N/A.",
    )
    args = parser.parse_args()

    try:
        text = args.markdown.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: cannot read {args.markdown}: {exc}")
        return 2

    matches = list(SHOT_RE.finditer(text))
    errors: list[str] = []
    warnings: list[str] = []
    grouped_narration_mode = "**配音段落**" in text

    if grouped_narration_mode and not any(
        marker in text for marker in ("连续配音段", "配音段落分配", "grouped narration")
    ):
        errors.append(
            "Grouped narration fields were found, but no mother-script/segment-allocation section is present."
        )

    if not matches:
        errors.append("No headings matching '### 镜头 NN｜标题｜N 秒' were found.")

    numbers = [int(match.group(1)) for match in matches]
    expected = list(range(1, len(matches) + 1))
    if numbers != expected:
        errors.append(f"Shot numbering is not sequential: found {numbers}, expected {expected}.")

    total_duration = 0
    durations: list[int] = []
    for index, match in enumerate(matches):
        number = int(match.group(1))
        duration = int(match.group(2))
        total_duration += duration
        durations.append(duration)
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        segment = text[match.start():end]
        label = f"shot {number:02d}"

        if not 5 <= duration <= 10:
            errors.append(f"{label}: duration {duration}s is outside the default 5-10s range.")

        if (
            "**参考图**" not in segment
            and "**车型参考图**" not in segment
            and "**唯一视频参考图**" not in segment
        ):
            errors.append(f"{label}: missing reference-image field.")
        if "**动画画面 / 场景 / 人物**" not in segment and "**画面**" not in segment:
            errors.append(f"{label}: missing visual-description field.")
        if "**镜头语言**" not in segment and "**镜头**" not in segment:
            errors.append(f"{label}: missing camera-language field.")
        camera_match = re.search(r"^\*\*(?:镜头语言|镜头)\*\*：\s*(.+)$", segment, re.MULTILINE)
        if camera_match is None or len(camera_match.group(1).strip()) < 35:
            errors.append(f"{label}: camera field is missing or too short for a shot-specific trajectory.")
        else:
            camera_text = camera_match.group(1).lower()
            camera_terms = (
                "推进", "拉远", "横移", "追", "环绕", "俯冲", "升", "摇摄", "滑轨",
                "微距", "贴地", "低机位", "高位", "焦", "orbit", "track", "push",
                "pull", "crane", "pan", "chase", "arc", "dolly", "rack focus",
            )
            if not any(term in camera_text for term in camera_terms):
                errors.append(f"{label}: camera field names no purposeful camera movement.")
        for marker in SHOT_MARKERS:
            if marker not in segment:
                errors.append(f"{label}: missing marker {marker!r}.")

        narration_markers = ("**旁白**", "**旁白定位**", "**配音段落**", "**原声留白**")
        if not any(marker in segment for marker in narration_markers):
            errors.append(
                f"{label}: missing narration editorial metadata; add a segment ID, phrase cue, "
                "per-shot narration, or intentional sound-only-gap note."
            )
        if grouped_narration_mode and "**配音段落**" not in segment:
            errors.append(f"{label}: grouped narration mode requires a **配音段落** field.")

        if "**衔接进入**" not in segment and "Continuity in:" not in segment:
            warnings.append(f"{label}: no explicit Chinese continuity-in field found.")
        if "**衔接出去**" not in segment and "Continuity out:" not in segment:
            warnings.append(f"{label}: no explicit Chinese continuity-out field found.")

        english_marker = segment.find("**English H3 prompt")
        if english_marker < 0:
            continue
        block = next_fenced_block(segment, english_marker)
        if block is None:
            errors.append(f"{label}: English H3 prompt has no following fenced text block.")
            continue

        positions = [block.find(field) for field in FIELD_ORDER]
        for field, position in zip(FIELD_ORDER, positions):
            if position < 0:
                errors.append(f"{label}: H3 block is missing {field}")
        present_positions = [position for position in positions if position >= 0]
        if present_positions != sorted(present_positions):
            errors.append(f"{label}: H3 fields are not in the required order.")

        if "\\<Picture" in block or "\\<Audio" in block or "subject\\_definitions" in block:
            errors.append(f"{label}: H3 block contains escaped labels or field names.")
        voice_residue = (
            "<Audio 1>",
            "<d>[Chinese]",
            "(S1)",
            "voice-timbre reference",
            "off-screen voiceover",
        )
        for residue in voice_residue:
            if residue.lower() in block.lower():
                errors.append(
                    f"{label}: H3 block contains generated/reference voice residue {residue!r}; "
                    "narration must remain outside H3 for post-production."
                )
        if "Synchronized diegetic audio:" not in block:
            errors.append(f"{label}: H3 detailed description lacks synchronized diegetic audio.")
        if "Camera-and-audio dynamics:" not in block:
            errors.append(f"{label}: H3 block lacks the shot-specific camera/audio dynamics line.")
        if "Generate no narration, dialogue, speech" not in block:
            errors.append(f"{label}: H3 block lacks the explicit no-generated-voice rule.")
        soundscape_match = re.search(
            r"overall_soundscape:\s*\n(.*?)\nnon_diegetic_music:",
            block,
            re.DOTALL,
        )
        if soundscape_match is None:
            errors.append(f"{label}: cannot parse overall_soundscape content.")
        else:
            soundscape = soundscape_match.group(1).strip()
            if len(soundscape) < 180:
                errors.append(
                    f"{label}: overall_soundscape is too generic/short for a targeted automotive sound plan."
                )
            if "No human voice" not in soundscape:
                errors.append(f"{label}: overall_soundscape lacks an explicit no-human-voice rule.")
            perspective_terms = (
                "camera", "closer", "near", "approach", "distance", "recede", "pull away",
                "weaker", "louder", "doppler", "occlud", "muffle", "stereo", "passes",
            )
            if not any(term in soundscape.lower() for term in perspective_terms):
                errors.append(f"{label}: overall_soundscape lacks camera-relative level/perspective change.")
            if not any(term in soundscape.lower() for term in ("intensity", "constant", "rise", "fall", "build", "fade")):
                errors.append(f"{label}: overall_soundscape lacks a readable intensity arc/non-constant mix rule.")
            mechanical_terms = (
                "engine", "V8", "HEMI", "intake", "exhaust", "tire", "starter",
                "driveline", "transmission", "differential", "suspension", "brake",
                "motor", "inverter", "contactor", "gear", "mechanical", "wind", "rain",
            )
            if not any(term.lower() in soundscape.lower() for term in mechanical_terms):
                errors.append(f"{label}: overall_soundscape names no relevant mechanical/environmental source.")
        if "Continuity in:" not in block or "Continuity out:" not in block:
            errors.append(f"{label}: H3 detailed description lacks continuity in/out.")
        if not args.allow_music:
            no_music = re.search(
                r"non_diegetic_music:\s*(?:\r?\n\s*)?N/A(?:\s|$)", block
            )
            if not no_music:
                errors.append(f"{label}: non_diegetic_music is not N/A.")

        board_requirements = (
            ("four-panel 2-by-2 storyboard", "<Picture 1> is not defined as a 2x2 board"),
            ("sequential temporal anchors only", "panels are not defined as temporal anchors"),
            ("From frame 0 onward", "frame-zero full-screen A rule is missing"),
            ("upper-left panel at 0%", "A opening timing is missing"),
            ("upper-right panel at about 30%", "B timing is missing"),
            ("lower-left panel at about 65%", "C timing is missing"),
            ("lower-right panel during the final 0.5 seconds", "D timing is missing"),
            ("Preserve the exact rendering language", "reference rendering preservation is missing"),
        )
        for phrase, message in board_requirements:
            if phrase not in block:
                errors.append(f"{label}: {message}.")
        if "physically credible" not in block and "realistic mechanical" not in block:
            errors.append(f"{label}: H3 block lacks the realistic technological/mechanical rendering directive.")
        no_grid_phrases = (
            "Never show the storyboard grid",
            "Never show the 2-by-2 storyboard grid",
        )
        if not any(phrase in block for phrase in no_grid_phrases):
            errors.append(f"{label}: no-grid full-screen rule is missing.")

    english_count = text.count("**English H3 prompt")
    translation_count = text.count("**中文完整对照翻译")
    if len(matches) >= 8 and len(set(durations)) < 3:
        errors.append(
            f"Duration design is too uniform: found only {sorted(set(durations))}; "
            "use at least three distinct clip lengths for a layered long-form film."
        )
    if english_count != len(matches):
        errors.append(f"English H3 block markers: {english_count}; shots: {len(matches)}.")
    if translation_count != len(matches):
        errors.append(f"Chinese translation markers: {translation_count}; shots: {len(matches)}.")

    print(
        f"Validated {len(matches)} shots, total duration {total_duration}s, "
        f"{english_count} English H3 blocks, {translation_count} translations."
    )
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"FAILED with {len(errors)} error(s) and {len(warnings)} warning(s).")
        return 1
    print(f"PASS with {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
