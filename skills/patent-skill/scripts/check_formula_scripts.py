from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS = {"m": M_NS}


def text_of(node: etree._Element, xpath: str) -> str:
    return "".join(t.text or "" for t in node.xpath(xpath, namespaces=NS))


def check_docx(path: Path) -> list[str]:
    with ZipFile(path) as zf:
        root = etree.fromstring(zf.read("word/document.xml"))

    issues: list[str] = []
    raw = [t.text for t in root.xpath(".//m:t", namespaces=NS) if t.text and "\\" in t.text]
    for token in raw[:20]:
        issues.append(f"raw formula command remains in math text: {token!r}")

    allowed_parenthesized = (
        "i∈",
        "j∈",
        "m=n",
        "n+",
    )
    for kind in ("sSub", "sSup", "sSubSup"):
        for node in root.xpath(f".//m:{kind}", namespaces=NS):
            base = text_of(node, "./m:e//m:t")
            for holder_name in ("sub", "sup"):
                for holder in node.xpath(f"./m:{holder_name}", namespaces=NS):
                    script = text_of(holder, ".//m:t")
                    if ("\\" in script) or ("=" in script and script != "m=n") or ("|" in script):
                        issues.append(f"suspicious {holder_name} in {kind}: base={base!r}, script={script!r}")
                    if any(ch in script for ch in "()") and not script.strip().startswith(allowed_parenthesized):
                        issues.append(f"script may have swallowed adjacent text in {kind}: base={base!r}, script={script!r}")
                    if len(base) > 12 and not base.strip().startswith(("min", "max", "∑")):
                        issues.append(f"script base is unexpectedly long in {kind}: base={base!r}, script={script!r}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Word OMML formulas for suspicious subscript/superscript parsing.")
    parser.add_argument("docx", nargs="+", type=Path)
    args = parser.parse_args()

    exit_code = 0
    for path in args.docx:
        issues = check_docx(path)
        print(f"{path}: {len(issues)} issue(s)")
        for issue in issues:
            print(f"  - {issue}")
        if issues:
            exit_code = 1
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
