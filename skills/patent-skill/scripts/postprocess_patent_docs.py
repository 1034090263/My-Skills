from __future__ import annotations

import copy
import re
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt
from lxml import etree


BASE = Path(__file__).resolve().parent
PATENT_DIR = BASE / "专利"
TEMPLATE_DIR = BASE / "专利模板"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS = {"w": W_NS, "m": M_NS}

FONT_ASCII = "Times New Roman"
FONT_EAST_ASIA = "宋体"
BODY_SIZE = 10.5
FORMULA_SIZE = 12


def find_docx(directory: Path, key: str) -> Path:
    for path in directory.glob("*.docx"):
        if key in path.name:
            return path
    raise FileNotFoundError(key)


def set_run_font(run, size: float = BODY_SIZE) -> None:
    run.font.name = FONT_ASCII
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_EAST_ASIA)
    run.font.size = Pt(size)


def normalize_doc_styles(docx_path: Path) -> None:
    doc = Document(docx_path)
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = FONT_ASCII
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_EAST_ASIA)
    normal.font.size = Pt(BODY_SIZE)

    try:
        heading = styles["Heading 1"]
        heading.font.name = FONT_ASCII
        heading._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_EAST_ASIA)
        heading.font.size = Pt(14)
    except KeyError:
        pass

    for paragraph in doc.paragraphs:
        for run in paragraph.runs:
            if run.font.name or run.font.size:
                set_run_font(run)

    doc.save(docx_path)


def add_claim_formula_text(docx_path: Path) -> None:
    doc = Document(docx_path)
    additions = {
        "1.": " 其中，区域节点集合记为V={1,2,…,K}，有向边集合记为E，区域i在时刻t的空闲车辆数量记为U_i(t)，从区域i前往区域j的载客在途车辆数量记为S_ij(t)，对应的空车再平衡在途车辆数量记为R_ij(t)。",
        "4.": " 其中，再平衡分配比例ρ_ij满足ρ_ij=α_i exp(score_ij/T_p)/Σ_{l∈N^+(i)}exp(score_il/T_p)，并据此得到再平衡流量F_ij=U_iρ_ij。",
        "5.": " 其中，联合训练损失可写为L_total=w_dynL_dyn+w_icL_ic+w_objL_obj+w_cfL_cf，用于共同约束动力学残差、初始条件、运营目标和车队守恒关系。",
        "6.": " 其中，实际派车数量n_ij可根据n_ij=floor(F_ijΔt)或等价整数化约束生成，以保证同一源区域的调度车辆数不超过可用空闲车辆数量。",
    }

    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        for prefix, suffix in additions.items():
            if text.startswith(prefix) and suffix.strip() not in text:
                run = paragraph.add_run(suffix)
                set_run_font(run)
                break

    doc.save(docx_path)


def build_text_run(text: str, *, vertical: str | None = None) -> etree._Element:
    run = etree.Element(f"{{{W_NS}}}r")
    rpr = etree.SubElement(run, f"{{{W_NS}}}rPr")
    rfonts = etree.SubElement(rpr, f"{{{W_NS}}}rFonts")
    rfonts.set(f"{{{W_NS}}}ascii", FONT_ASCII)
    rfonts.set(f"{{{W_NS}}}hAnsi", FONT_ASCII)
    rfonts.set(f"{{{W_NS}}}eastAsia", FONT_EAST_ASIA)
    size = etree.SubElement(rpr, f"{{{W_NS}}}sz")
    size.set(f"{{{W_NS}}}val", str(int(FORMULA_SIZE * 2)))
    if vertical:
        valign = etree.SubElement(rpr, f"{{{W_NS}}}vertAlign")
        valign.set(f"{{{W_NS}}}val", vertical)
    t = etree.SubElement(run, f"{{{W_NS}}}t")
    if text.startswith(" ") or text.endswith(" "):
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    return run


def consume_script(expr: str, pos: int) -> tuple[str, int]:
    if pos >= len(expr):
        return "", pos
    if expr[pos] == "{":
        depth = 1
        start = pos + 1
        pos += 1
        while pos + 1 < len(expr) and depth:
            pos += 1
            if expr[pos] == "{":
                depth += 1
            elif expr[pos] == "}":
                depth -= 1
        return expr[start:pos], pos + 1
    if expr[pos] == "(":
        depth = 1
        start = pos
        while pos + 1 < len(expr) and depth:
            pos += 1
            if expr[pos] == "(":
                depth += 1
            elif expr[pos] == ")":
                depth -= 1
        return expr[start : pos + 1], pos + 1

    start = pos
    while pos < len(expr) and expr[pos] not in " _^=,+-*/·()[]{},":
        pos += 1
    if pos == start:
        pos += 1
    while pos < len(expr) and expr[pos] in "+-" and pos + 1 < len(expr) and expr[pos + 1] == "(":
        script, pos = consume_script(expr, pos + 1)
        return expr[start:pos - len(script) - 1] + script, pos
    return expr[start:pos], pos


def build_formula_runs(expr: str) -> list[etree._Element]:
    runs: list[etree._Element] = []
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch in "^_":
            runs.append(build_text_run(ch))
            i += 1
            continue

        base_start = i
        while i < len(expr) and expr[i] not in "^_":
            if i + 1 < len(expr) and expr[i + 1] in "^_":
                i += 1
                break
            i += 1
        base = expr[base_start:i]
        if i < len(expr) and expr[i] not in "^_":
            base += expr[i]
            i += 1
        if base:
            runs.append(build_text_run(base))

        while i < len(expr) and expr[i] in "^_":
            vertical = "superscript" if expr[i] == "^" else "subscript"
            script, new_pos = consume_script(expr, i + 1)
            runs.append(build_text_run(script, vertical=vertical))
            i = new_pos
    return runs


def replace_math_paragraphs(docx_path: Path) -> None:
    temp_path = docx_path.with_suffix(".tmp")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as zout:
        document_root = etree.fromstring(zin.read("word/document.xml"))
        for paragraph in document_root.xpath(".//w:p[m:oMathPara]", namespaces=NS):
            math_text = "".join(paragraph.xpath(".//m:t/text()", namespaces=NS)).strip()
            if not math_text:
                continue

            new_paragraph = etree.Element(f"{{{W_NS}}}p")
            ppr = etree.SubElement(new_paragraph, f"{{{W_NS}}}pPr")
            jc = etree.SubElement(ppr, f"{{{W_NS}}}jc")
            jc.set(f"{{{W_NS}}}val", "center")
            spacing = etree.SubElement(ppr, f"{{{W_NS}}}spacing")
            spacing.set(f"{{{W_NS}}}line", "360")
            spacing.set(f"{{{W_NS}}}lineRule", "auto")
            ind = etree.SubElement(ppr, f"{{{W_NS}}}ind")
            ind.set(f"{{{W_NS}}}firstLine", "0")

            for run in build_formula_runs(math_text):
                new_paragraph.append(run)

            parent = paragraph.getparent()
            parent.replace(paragraph, new_paragraph)

        for item in zin.infolist():
            if item.filename == "word/document.xml":
                continue
            zout.writestr(item, zin.read(item.filename))
        zout.writestr(
            "word/document.xml",
            etree.tostring(document_root, encoding="utf-8", xml_declaration=True, standalone="yes"),
        )
    temp_path.replace(docx_path)


def monochrome_svg(svg_path: Path) -> None:
    parser = etree.XMLParser(remove_blank_text=False)
    root = etree.fromstring(svg_path.read_bytes(), parser=parser)
    for node in root.iter():
        tag = etree.QName(node).localname
        fill = node.get("fill")
        stroke = node.get("stroke")

        if tag == "text":
            node.set("fill", "#000000")
        elif tag == "line":
            node.set("stroke", "#000000")
        elif tag == "path":
            if node.get("marker-end"):
                node.set("stroke", "#000000")
                node.set("fill", "none")
            elif fill and fill.lower() not in {"white", "#ffffff", "none"}:
                node.set("fill", "#000000")
        elif tag in {"rect", "circle"}:
            is_background = node.get("width") == root.get("width") and node.get("height") == root.get("height")
            if is_background:
                node.set("fill", "#ffffff")
                node.set("stroke", "none")
            else:
                node.set("fill", "#ffffff")
                node.set("stroke", "#000000")
        if stroke and stroke.lower() not in {"none", "#ffffff", "white"}:
            node.set("stroke", "#000000")

    svg_path.write_bytes(etree.tostring(root, encoding="utf-8", xml_declaration=True))


def update_embedded_svgs(docx_path: Path, svg_paths: list[Path]) -> None:
    temp_path = docx_path.with_suffix(".tmp")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            match = re.fullmatch(r"word/media/image_svg_(\d+)\.svg", item.filename)
            if match:
                index = int(match.group(1)) - 1
                if 0 <= index < len(svg_paths):
                    data = svg_paths[index].read_bytes()
            zout.writestr(item, data)
    temp_path.replace(docx_path)


def process_figures() -> None:
    svg_paths = sorted((PATENT_DIR / "generated_svg").glob("fig*.svg"))
    for svg_path in svg_paths:
        monochrome_svg(svg_path)
    update_embedded_svgs(find_docx(PATENT_DIR, "说明书附图"), svg_paths)
    update_embedded_svgs(find_docx(PATENT_DIR, "摘要附图"), svg_paths[:1])


def main() -> None:
    spec_path = find_docx(PATENT_DIR, "说明书")
    claims_path = find_docx(PATENT_DIR, "权利要求书")

    normalize_doc_styles(spec_path)
    normalize_doc_styles(claims_path)
    replace_math_paragraphs(spec_path)
    add_claim_formula_text(claims_path)
    process_figures()


if __name__ == "__main__":
    main()
