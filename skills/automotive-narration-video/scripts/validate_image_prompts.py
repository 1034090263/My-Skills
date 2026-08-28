#!/usr/bin/env python3
"""Validate a 2x2 automotive storyboard-board prompt companion Markdown file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ENTRY_RE = re.compile(
    r"^###\s+BOARD-(\d{1,3})\s*[｜|]\s*镜头\s+(\d{1,3})\s*[｜|].*$",
    re.MULTILINE,
)
COMMON_MARKERS = (
    "**真实车型/场景规格**",
    "**固定颜色与识别特征**",
    "**画布与格子**",
    "**建议文件名**",
    "**联网现实核对**",
    "**右下 D 用途**",
    "**完整 2×2 四格故事板生图提示词",
)
GENERIC_LOOKUP_FRAGMENT = "警灯、加油设备、儿童座椅或其他关键物品"


def next_fenced_block(text: str, start: int) -> str | None:
    match = re.search(r"```(?:text)?\s*\n(.*?)\n```", text[start:], re.DOTALL)
    return match.group(1) if match else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown", type=Path)
    parser.add_argument("--expected-shots", type=int)
    args = parser.parse_args()

    try:
        text = args.markdown.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: cannot read {args.markdown}: {exc}")
        return 2

    matches = list(ENTRY_RE.finditer(text))
    errors: list[str] = []
    warnings: list[str] = []
    ids = [int(match.group(1)) for match in matches]
    shots = [int(match.group(2)) for match in matches]
    expected = list(range(1, len(matches) + 1))

    if not matches:
        errors.append("No BOARD-NN per-shot entries were found.")
    if ids != expected:
        errors.append(f"Board IDs are not sequential: {ids}.")
    if shots != expected:
        errors.append(f"Shot numbers are not sequential or do not match BOARD IDs: {shots}.")
    if args.expected_shots is not None and len(matches) != args.expected_shots:
        errors.append(f"Found {len(matches)} boards; expected {args.expected_shots}.")

    for index, match in enumerate(matches):
        number = int(match.group(1))
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        segment = text[match.start():end]
        label = f"BOARD-{number:02d}"

        for marker in COMMON_MARKERS:
            if marker not in segment:
                errors.append(f"{label}: missing marker {marker!r}.")

        if number == 1:
            if "**生成方式**" not in segment:
                errors.append(f"{label}: missing direct-generation field.")
            if "**本次生图参考输入**" in segment:
                errors.append(f"{label}: first board must not request an uploaded input image.")
            if any(phrase in segment for phrase in ("第一张为纯文生图", "不上传、不调用也不依赖任何参考图", "参考我的图")):
                errors.append(f"{label}: prompt discusses a missing user reference instead of directly generating.")
        else:
            if "**本次生图参考输入**" not in segment:
                errors.append(f"{label}: missing complete-previous-board input field.")
            previous = f"BOARD-{number - 1:02d}"
            if previous not in segment:
                errors.append(f"{label}: does not name previous board {previous}.")

        prompt_marker = segment.find("**完整 2×2 四格故事板生图提示词")
        block = next_fenced_block(segment, prompt_marker) if prompt_marker >= 0 else None
        if block is None:
            errors.append(f"{label}: missing fenced 2x2 board prompt block.")
            continue

        for required in ("3840×2160", "2×2", "左上格", "右上格", "左下格", "右下格"):
            if required not in block:
                errors.append(f"{label}: prompt is missing {required!r}.")
        if "联网" not in block or "只搜索并核对" not in block:
            errors.append(f"{label}: prompt lacks targeted per-shot web lookup.")
        if "逐镜动感与运镜强化" not in block:
            errors.append(f"{label}: prompt lacks the shot-specific kinetic camera directive.")
        if "写实科技机械动感" not in block:
            errors.append(f"{label}: prompt lacks the realistic technological/mechanical motion style directive.")
        if GENERIC_LOOKUP_FRAGMENT in block:
            errors.append(f"{label}: prompt repeats the generic all-object lookup list.")
        if not any(term in block for term in ("不要", "严禁", "不得", "Do not")):
            warnings.append(f"{label}: prompt may lack negative constraints.")
        if "<Audio 1>" in block or "non_diegetic_music" in block:
            errors.append(f"{label}: board-image prompt contains audio/video-only fields.")

        if number > 1:
            for required in ("上一张完整", "唯一输入参考图", "右下25%区域", "不得复制"):
                if required not in block:
                    errors.append(f"{label}: previous-board chain is missing {required!r}.")
            if any(phrase in block for phrase in ("右下D裁图", "右下 D 裁图", "生成后裁出", "单独裁出")):
                errors.append(f"{label}: prompt wrongly asks the user to crop the previous board.")

    print(f"Validated {len(matches)} 2x2 storyboard-board prompts.")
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
