from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE, MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt


BASE = Path(__file__).resolve().parent
OUTPUT_DIR = BASE / "专利" / "generated_ppt_figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BLACK = RGBColor(0, 0, 0)
WHITE = RGBColor(255, 255, 255)
FONT_CN = "SimHei"
FONT_EN = "Times New Roman"

# Use per-figure slide sizes to avoid blank margins.
FIG_SPECS = {
    1: {"name": "fig1", "size": (10.8, 4.6)},
    2: {"name": "fig2", "size": (10.0, 4.8)},
    3: {"name": "fig3", "size": (10.4, 5.8)},
    4: {"name": "fig4", "size": (5.3, 10.5)},
    5: {"name": "fig5", "size": (10.6, 5.8)},
    6: {"name": "fig6", "size": (10.2, 4.8)},
}


@dataclass
class Box:
    left: float
    top: float
    width: float
    height: float
    title: str
    formula: str | None = None


def inches(value: float) -> Emu:
    return Emu(int(value * 914400))


def parse_math(expr: str) -> list[tuple[str, str]]:
    tokens: list[tuple[str, str]] = []
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch in "_^":
            mode = "sub" if ch == "_" else "sup"
            i += 1
            if i < len(expr) and expr[i] == "{":
                j = i + 1
                while j < len(expr) and expr[j] != "}":
                    j += 1
                tokens.append((expr[i + 1 : j], mode))
                i = j + 1
            else:
                j = i
                while j < len(expr) and (expr[j].isalnum() or expr[j] in "+-∞ωλ"):
                    j += 1
                if j == i:
                    j += 1
                tokens.append((expr[i:j], mode))
                i = j
            continue
        tokens.append((ch, "main"))
        i += 1
    return tokens


def set_baseline(run, mode: str) -> None:
    rpr = run._r.get_or_add_rPr()
    if mode == "sub":
        rpr.set(qn("a:baseline"), "-25000")
    elif mode == "sup":
        rpr.set(qn("a:baseline"), "30000")


def add_formula(paragraph, expr: str, main_pt: float = 18, sub_pt: float = 12) -> None:
    paragraph.alignment = PP_ALIGN.CENTER
    for token, mode in parse_math(expr):
        run = paragraph.add_run()
        run.text = token
        run.font.name = FONT_EN
        run.font.size = Pt(sub_pt if mode in {"sub", "sup"} else main_pt)
        run.font.color.rgb = BLACK
        if mode in {"sub", "sup"}:
            set_baseline(run, mode)


def set_arrow_style(connector) -> None:
    ln = connector._element.spPr.get_or_add_ln()
    for tag in ("headEnd", "tailEnd"):
        existing = ln.find(qn(f"a:{tag}"))
        if existing is not None:
            ln.remove(existing)
    ln.append(parse_xml(r'<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle" w="med" len="med"/>'))


def add_cn_text(paragraph, text: str, size_pt: float = 18, bold: bool = True) -> None:
    paragraph.alignment = PP_ALIGN.CENTER
    run = paragraph.add_run()
    run.text = text
    run.font.name = FONT_CN
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = BLACK


def text_frame_common(text_frame) -> None:
    text_frame.clear()
    text_frame.word_wrap = True
    text_frame.margin_left = 0
    text_frame.margin_right = 0
    text_frame.margin_top = 0
    text_frame.margin_bottom = 0
    text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE


def add_box(slide, box: Box, title_size: float = 22, formula_size: float = 18) -> None:
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
        inches(box.left),
        inches(box.top),
        inches(box.width),
        inches(box.height),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLACK
    shape.line.width = Pt(1.5)
    shape.adjustments[0] = 0.08
    shape.shadow.inherit = False
    tf = shape.text_frame
    text_frame_common(tf)
    p1 = tf.paragraphs[0]
    add_cn_text(p1, box.title, size_pt=title_size, bold=True)
    if box.formula:
        p2 = tf.add_paragraph()
        add_formula(p2, box.formula, main_pt=formula_size, sub_pt=max(formula_size - 4, 9))


def add_note(slide, left: float, top: float, width: float, height: float, text: str, size_pt: float = 14) -> None:
    shape = slide.shapes.add_textbox(inches(left), inches(top), inches(width), inches(height))
    shape.shadow.inherit = False
    tf = shape.text_frame
    text_frame_common(tf)
    p = tf.paragraphs[0]
    add_cn_text(p, text, size_pt=size_pt, bold=False)


def add_formula_note(slide, left: float, top: float, width: float, height: float, expr: str, main_pt: float = 15) -> None:
    shape = slide.shapes.add_textbox(inches(left), inches(top), inches(width), inches(height))
    shape.shadow.inherit = False
    tf = shape.text_frame
    text_frame_common(tf)
    p = tf.paragraphs[0]
    add_formula(p, expr, main_pt=main_pt, sub_pt=max(main_pt - 4, 8))


def add_line_arrow(slide, x1: float, y1: float, x2: float, y2: float, width_pt: float = 1.3) -> None:
    connector = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        inches(x1),
        inches(y1),
        inches(x2),
        inches(y2),
    )
    connector.line.color.rgb = BLACK
    connector.line.width = Pt(width_pt)
    connector.shadow.inherit = False
    set_arrow_style(connector)


def add_circle(slide, left: float, top: float, size: float, formula: str, subtitle: str) -> None:
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        inches(left),
        inches(top),
        inches(size),
        inches(size),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLACK
    shape.line.width = Pt(1.5)
    shape.shadow.inherit = False
    tf = shape.text_frame
    text_frame_common(tf)
    p1 = tf.paragraphs[0]
    add_formula(p1, formula, main_pt=20, sub_pt=14)
    p2 = tf.add_paragraph()
    add_cn_text(p2, subtitle, size_pt=12.5, bold=False)


def build_fig1(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    row = [
        Box(3.15, 0.35, 4.0, 0.9, "交通图构建", "G=(V,E)"),
        Box(3.15, 1.55, 4.0, 0.9, "需求场景生成", "λ_i(t,ω_s)"),
        Box(3.15, 2.75, 4.0, 0.9, "车辆状态动力学", "U_i,S_ij,R_e"),
        Box(3.15, 3.95, 4.0, 0.9, "GNN策略生成", "α_ij,F_ij"),
        Box(3.15, 5.15, 4.0, 0.9, "PINN约束训练", "L_dyn,L_ic,L_obj"),
        Box(3.15, 6.35, 4.0, 0.9, "在线执行修正", "n_ij"),
    ]
    for box in row:
        add_box(slide, box, title_size=23, formula_size=18)
    add_line_arrow(slide, 5.15, 1.25, 5.15, 1.55)
    add_line_arrow(slide, 5.15, 2.45, 5.15, 2.75)
    add_line_arrow(slide, 5.15, 3.65, 5.15, 3.95)
    add_line_arrow(slide, 5.15, 4.85, 5.15, 5.15)
    add_line_arrow(slide, 5.15, 6.05, 5.15, 6.35)


def build_fig2(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    boxes = [
        Box(0.45, 0.6, 2.35, 1.1, "区域图构建", "G=(V,E)"),
        Box(3.2, 0.6, 2.35, 1.1, "边属性提取", "c_ij,T^p_ij"),
        Box(6.0, 0.6, 2.35, 1.1, "转移概率计算", "P_ij"),
        Box(0.45, 2.95, 2.35, 1.1, "需求场景生成", "λ_i(t,ω_s)"),
        Box(3.2, 2.95, 2.35, 1.1, "状态动力学建模", "U_i,S_ij,R_e"),
        Box(6.0, 2.95, 2.35, 1.1, "执行量输出", "n_ij"),
    ]
    for box in boxes:
        add_box(slide, box, title_size=21, formula_size=17)
    add_line_arrow(slide, 2.8, 1.15, 3.2, 1.15)
    add_line_arrow(slide, 5.55, 1.15, 6.0, 1.15)
    add_line_arrow(slide, 1.62, 1.7, 1.62, 2.95)
    add_line_arrow(slide, 4.37, 1.7, 4.37, 2.95)
    add_line_arrow(slide, 7.17, 1.7, 7.17, 2.95)
    add_line_arrow(slide, 2.8, 3.5, 3.2, 3.5)
    add_line_arrow(slide, 5.55, 3.5, 6.0, 3.5)


def build_fig3(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_circle(slide, 0.55, 2.15, 1.7, "U_i", "区域i空闲车辆")
    add_circle(slide, 3.15, 0.55, 1.7, "S_ij", "载客在途状态")
    add_circle(slide, 3.15, 3.75, 1.7, "R_e", "空驶再平衡状态")
    add_circle(slide, 7.0, 2.15, 1.7, "U_j", "区域j空闲车辆")
    add_line_arrow(slide, 2.25, 2.55, 3.15, 1.4)
    add_note(slide, 2.2, 1.35, 1.3, 0.34, "服务流入", 13)
    add_formula_note(slide, 2.15, 1.68, 1.55, 0.32, "m_i·P_ij", 14)
    add_line_arrow(slide, 2.25, 3.0, 3.15, 4.6)
    add_note(slide, 2.25, 3.55, 1.2, 0.34, "调度流出", 13)
    add_formula_note(slide, 2.35, 3.88, 1.0, 0.32, "F_ij", 14)
    add_line_arrow(slide, 4.85, 1.4, 7.0, 2.55)
    add_note(slide, 5.2, 1.35, 1.25, 0.34, "乘客到达", 13)
    add_formula_note(slide, 5.1, 1.68, 1.45, 0.32, "1/T^p_ij", 14)
    add_line_arrow(slide, 4.85, 4.6, 7.0, 3.0)
    add_note(slide, 5.15, 3.55, 1.25, 0.34, "空驶到达", 13)
    add_formula_note(slide, 5.05, 3.88, 1.45, 0.32, "1/T^r_e", 14)


def build_fig4(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    boxes = [
        Box(0.45, 0.35, 4.1, 0.95, "节点特征输入", "x_i(t,ω)"),
        Box(0.45, 1.95, 4.1, 0.95, "节点编码", "h_i^(0)"),
        Box(0.45, 3.65, 4.1, 1.0, "消息传递", "h_i^(l+1)"),
        Box(0.45, 5.45, 4.1, 0.95, "边得分计算", "score_ij"),
        Box(0.45, 7.05, 4.1, 0.95, "出边归一化", "α_ij"),
        Box(0.45, 8.65, 4.1, 1.1, "连续流量输出", "F_ij"),
    ]
    for box in boxes:
        add_box(slide, box, title_size=21, formula_size=17)
    add_line_arrow(slide, 2.5, 1.3, 2.5, 1.95)
    add_line_arrow(slide, 2.5, 2.9, 2.5, 3.65)
    add_line_arrow(slide, 2.5, 4.65, 2.5, 5.45)
    add_line_arrow(slide, 2.5, 6.4, 2.5, 7.05)
    add_line_arrow(slide, 2.5, 8.0, 2.5, 8.65)


def build_fig5(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    top_boxes = [
        Box(0.35, 0.45, 1.9, 0.95, "时间场景输入", "t,ω_s"),
        Box(2.65, 0.45, 2.05, 0.95, "状态近似器", "U,S,R"),
        Box(5.15, 0.45, 3.9, 0.95, "动力学与守恒约束", "R_U,R_S"),
    ]
    bottom_boxes = [
        Box(0.45, 3.35, 1.9, 0.95, "动力学残差损失", "L_dyn"),
        Box(2.75, 3.35, 1.75, 0.95, "初始条件损失", "L_ic"),
        Box(4.95, 3.35, 1.75, 0.95, "运营目标损失", "L_obj"),
        Box(7.15, 3.35, 1.9, 0.95, "守恒约束损失", "L_cf"),
    ]
    for box in top_boxes + bottom_boxes:
        add_box(slide, box, title_size=20, formula_size=16)
    add_line_arrow(slide, 2.25, 0.93, 2.65, 0.93)
    add_line_arrow(slide, 4.7, 0.93, 5.15, 0.93)
    add_line_arrow(slide, 1.4, 1.4, 1.4, 3.35)
    add_line_arrow(slide, 3.62, 1.4, 3.62, 3.35)
    add_line_arrow(slide, 5.82, 1.4, 5.82, 3.35)
    add_line_arrow(slide, 8.1, 1.4, 8.1, 3.35)
    add_formula_note(slide, 2.0, 4.75, 5.8, 0.38, "L_total=w_dynL_dyn+w_icL_ic+w_objL_obj+w_cfL_cf", 14)


def build_fig6(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    boxes = [
        Box(0.35, 0.45, 1.8, 0.95, "实时车辆状态", "U_i(t)"),
        Box(2.55, 0.45, 2.05, 0.95, "需求预测输入", "λ_i(t,ω)"),
        Box(5.0, 0.45, 2.05, 0.95, "策略推理输出", "F_ij"),
        Box(7.45, 0.45, 2.0, 0.95, "派车指令生成", "n_ij"),
        Box(2.0, 3.05, 2.55, 1.0, "整数化与容量约束", "Δt,capacity"),
        Box(5.3, 3.05, 2.95, 1.0, "执行反馈滚动修正", None),
    ]
    for box in boxes:
        add_box(slide, box, title_size=20, formula_size=16)
    add_line_arrow(slide, 2.15, 0.93, 2.55, 0.93)
    add_line_arrow(slide, 4.6, 0.93, 5.0, 0.93)
    add_line_arrow(slide, 7.05, 0.93, 7.45, 0.93)
    add_line_arrow(slide, 3.28, 1.4, 3.28, 3.05)
    add_line_arrow(slide, 6.78, 1.4, 6.78, 3.05)
    add_line_arrow(slide, 4.55, 3.55, 5.3, 3.55)


BUILDERS = [build_fig1, build_fig2, build_fig3, build_fig4, build_fig5, build_fig6]


def new_presentation(width: float, height: float) -> Presentation:
    prs = Presentation()
    prs.slide_width = inches(width)
    prs.slide_height = inches(height)
    return prs


def next_output_path(base_path: Path) -> Path:
    if not base_path.exists():
        return base_path
    version = 2
    while True:
        candidate = base_path.with_name(f"{base_path.stem}_v{version}{base_path.suffix}")
        if not candidate.exists():
            return candidate
        version += 1


def save_single(index: int) -> Path:
    spec = FIG_SPECS[index]
    prs = new_presentation(*spec["size"])
    BUILDERS[index - 1](prs)
    out = next_output_path(OUTPUT_DIR / f"{spec['name']}_native.pptx")
    prs.save(out)
    return out


def save_all() -> list[Path]:
    paths = []
    for index in range(1, 7):
        paths.append(save_single(index))
    return paths


def main() -> None:
    paths = save_all()
    for path in paths:
        print(path)


if __name__ == "__main__":
    main()
