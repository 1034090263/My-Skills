from __future__ import annotations

import re
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from latex2mathml.converter import convert as latex_to_mathml
from mathml2omml import convert as mathml_to_omml
from lxml import etree


BASE = Path(__file__).resolve().parent
FONT_CN = "宋体"
FONT_EN = "Times New Roman"
MATH_FONT = "Cambria Math"
FONT_SIZE = Pt(12)
INDENT = Cm(0.74)


def find_named_dir(escaped_name: str) -> Path:
    return next(p for p in BASE.iterdir() if p.is_dir() and p.name.encode("unicode_escape").decode() == escaped_name)


PATENT_DIR = find_named_dir(r"\u4e13\u5229")
TEMPLATE_DIR = find_named_dir(r"\u4e13\u5229\u6a21\u677f")


def find_docx(directory: Path, escaped_suffix: str) -> Path:
    for path in directory.glob("*.docx"):
        name = path.name.encode("unicode_escape").decode()
        if not name.startswith("~$") and name.endswith(escaped_suffix):
            return path
    raise FileNotFoundError(escaped_suffix)


SPEC_PATH = find_docx(PATENT_DIR, r"\u8bf4\u660e\u4e66.docx")
CLAIMS_PATH = find_docx(PATENT_DIR, r"\u6743\u5229\u8981\u6c42\u4e66.docx")
SPEC_TEMPLATE = find_docx(TEMPLATE_DIR, r"\u8bf4\u660e\u4e66.docx")
CLAIMS_TEMPLATE = find_docx(TEMPLATE_DIR, r"\u6743\u5229\u8981\u6c42\u4e66.docx")
SPEC_OUT = SPEC_PATH.with_name(SPEC_PATH.stem + "_按要求修订_v5.docx")
CLAIMS_OUT = CLAIMS_PATH.with_name(CLAIMS_PATH.stem + "_按要求修订_v5.docx")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS = {"w": W_NS, "m": M_NS}

INLINE_MATH_MAP = {
    "V={1,2,...,K}": r"V=\{1,2,\ldots,K\}",
    "e=(i,j)": r"e=(i,j)",
    "d_e": r"d_{e}",
    "c_ij": r"c_{ij}",
    "T^p_ij": r"T_{ij}^{p}",
    "T^r_e": r"T_{e}^{r}",
    "a_j": r"a_{j}",
    "P_ij": r"P_{ij}",
    "softplus": r"\operatorname{softplus}",
    "x_i(t,ω)": r"x_{i}(t,\omega)",
    "x_i(t,蠅)": r"x_{i}(t,\omega)",
    "U_i(t,ω)": r"U_{i}(t,\omega)",
    "U_i(t,蠅)": r"U_{i}(t,\omega)",
    "S_ij(t,ω)": r"S_{ij}(t,\omega)",
    "S_ij(t,蠅)": r"S_{ij}(t,\omega)",
    "R_e(t,ω)": r"R_{e}(t,\omega)",
    "R_e(t,蠅)": r"R_{e}(t,\omega)",
    "m_i": r"m_{i}",
    "α_ij": r"\alpha_{ij}",
    "伪_ij": r"\alpha_{ij}",
    "κ_i": r"\kappa_{i}",
    "伪_i": r"\kappa_{i}",
    "score_ij": r"\operatorname{score}_{ij}",
    "score_il": r"\operatorname{score}_{il}",
    "T_p": r"T_{p}",
    "F_ij": r"F_{ij}",
    "U_i": r"U_{i}",
    "N(i)": r"N(i)",
    "out(i)": r"out(i)",
    "in(i)": r"in(i)",
    "L_dyn": r"L_{dyn}",
    "L_ic": r"L_{ic}",
    "L_obj": r"L_{obj}",
    "L_cf": r"L_{cf}",
    "L_total": r"L_{total}",
    "w_dyn": r"w_{dyn}",
    "w_ic": r"w_{ic}",
    "w_obj": r"w_{obj}",
    "w_cf": r"w_{cf}",
    "n_ij": r"n_{ij}",
    "Δt": r"\Delta t",
    "螖t": r"\Delta t",
    "ξ_i^base(t)": r"\xi_{i}^{base}(t)",
    "ξ_i(t,ω_s)": r"\xi_{i}(t,\omega_{s})",
    "ξ_i(t,蠅_s)": r"\xi_{i}(t,\omega_{s})",
    "ε_i(t,ω_s)": r"\varepsilon_{i}(t,\omega_{s})",
    "ε_i(t,蠅_s)": r"\varepsilon_{i}(t,\omega_{s})",
    "ω_s": r"\omega_{s}",
    "蠅_s": r"\omega_{s}",
}
INLINE_MATH_RE = re.compile("|".join(sorted((re.escape(k) for k in INLINE_MATH_MAP), key=len, reverse=True)))

SECTION_HEADINGS = {"技术领域", "背景技术", "发明内容", "附图说明", "具体实施方式"}

DISPLAY_FORMULAS = [
    (
        "G=(V,E), V={1,2,…,K}, e=(i,j)∈E",
        r"G=(V,E),\quad V=\{1,2,\ldots,K\},\quad e=(i,j)\in E",
        "其中，G表示城市交通图，V表示区域节点集合，E表示有向边集合，K表示区域节点总数，e=(i,j)表示从区域i指向区域j的有向边。",
    ),
    (
        "T_{ij}^{p}=c_{ij}/v_{p}+b_{p}, T_{e}^{r}=d_{e}/v_{r}+b_{r}",
        r"T_{ij}^{p}=\frac{c_{ij}}{v_{p}}+b_{p},\quad T_{e}^{r}=\frac{d_{e}}{v_{r}}+b_{r}",
        "其中，T_{ij}^{p}表示乘客从区域i到区域j的行程时间，c_{ij}表示对应最短路径成本，v_{p}表示乘客行程等效速度，b_{p}表示乘客上下车附加时间；T_{e}^{r}表示空车沿有向边e的再平衡行程时间，d_{e}表示边e的距离，v_{r}表示空车再平衡等效速度，b_{r}表示再平衡调度附加时间。",
    ),
    (
        "P_{ij}=a_{j}exp(-c_{ij}/ρ)/(Σ_{l=1}^{K}a_{l}exp(-c_{il}/ρ)), Σ_{j=1}^{K}P_{ij}=1",
        r"P_{ij}=\frac{a_{j}\exp(-c_{ij}/\rho)}{\sum_{l=1}^{K}a_{l}\exp(-c_{il}/\rho)},\quad \sum_{j=1}^{K}P_{ij}=1",
        "其中，P_{ij}表示乘客从区域i转移至区域j的目的地概率，a_{j}表示区域j的吸引度，ρ表示距离衰减系数，l表示归一化求和中的区域索引。",
    ),
    (
        "ε_{n+1}(ω_{s})=φε_{n}(ω_{s})+η_{n}, η_{n}~N(0,Σ)",
        r"\varepsilon_{n+1}(\omega_{s})=\phi\varepsilon_{n}(\omega_{s})+\eta_{n},\quad \eta_{n}\sim N(0,\Sigma)",
        "其中，ε_{n}(ω_{s})表示第s个场景在第n个离散时刻的需求扰动，φ表示时间自回归系数，η_{n}表示创新噪声，Σ表示创新项协方差矩阵。",
    ),
    (
        "Σ=σ^{2}(L+κI)^{-1}",
        r"\Sigma=\sigma^{2}(L+\kappa I)^{-1}",
        "其中，σ^{2}表示扰动方差系数，L表示图拉普拉斯矩阵，κ表示正则化系数，I表示单位矩阵。",
    ),
    (
        "λ_{i}(t_{n},ω_{s})=softplus(λ_{i}^{base}(t_{n})+ε_{i}(t_{n},ω_{s}))",
        r"\lambda_{i}(t_{n},\omega_{s})=\operatorname{softplus}(\lambda_{i}^{base}(t_{n})+\varepsilon_{i}(t_{n},\omega_{s}))",
        "其中，λ_{i}(t_{n},ω_{s})表示区域i在时刻t_{n}和场景ω_{s}下的需求强度，λ_{i}^{base}(t_{n})表示基准需求强度，ε_{i}(t_{n},ω_{s})表示对应扰动项。",
    ),
    (
        "m_{i}(t,ω)=softmin_{τ}(λ_{i}(t,ω),μ_{i}U_{i}(t,ω))",
        r"m_{i}(t,\omega)=\operatorname{softmin}_{\tau}(\lambda_{i}(t,\omega),\mu_{i}U_{i}(t,\omega))",
        "其中，m_{i}(t,ω)表示区域i的乘客服务率，τ表示软最小平滑参数，μ_{i}表示区域i单位空闲车辆的服务能力，U_{i}(t,ω)表示区域i在时刻t、场景ω下的空闲车辆数量。",
    ),
    (
        "dS_{ij}/dt=P_{ij}m_{i}-S_{ij}/T_{ij}^{p}",
        r"\frac{dS_{ij}}{dt}=P_{ij}m_{i}-\frac{S_{ij}}{T_{ij}^{p}}",
        "其中，S_{ij}表示从区域i前往区域j的载客在途车辆数量。",
    ),
    (
        "dR_{e}/dt=F_{e}-R_{e}/T_{e}^{r}",
        r"\frac{dR_{e}}{dt}=F_{e}-\frac{R_{e}}{T_{e}^{r}}",
        "其中，R_{e}表示有向边e上的空车再平衡在途车辆数量，F_{e}表示投放到边e上的连续再平衡流量。",
    ),
    (
        "dU_{i}/dt=-m_{i}+Σ_{j=1}^{K}S_{ji}/T_{ji}^{p}-Σ_{e∈out(i)}F_{e}+Σ_{e∈in(i)}R_{e}/T_{e}^{r}",
        r"\frac{dU_{i}}{dt}=-m_{i}+\sum_{j=1}^{K}\frac{S_{ji}}{T_{ji}^{p}}-\sum_{e\in out(i)}F_{e}+\sum_{e\in in(i)}\frac{R_{e}}{T_{e}^{r}}",
        "其中，out(i)表示从区域i发出的有向边集合，in(i)表示流入区域i的有向边集合。",
    ),
    (
        "Σ_{i=1}^{K}U_{i}+Σ_{i=1}^{K}Σ_{j=1}^{K}S_{ij}+Σ_{e∈E}R_{e}=N_{fleet}",
        r"\sum_{i=1}^{K}U_{i}(t,\omega)+\sum_{i=1}^{K}\sum_{j=1}^{K}S_{ij}(t,\omega)+\sum_{e\in E}R_{e}(t,\omega)=N_{fleet}",
        "其中，N_{fleet}表示车队车辆总数，用于保证闭合车队守恒。",
    ),
    (
        "x_{i}(t,ω)=[U_{i}/mean(U), λ_{i}/mean(λ), t/T]^{T}",
        r"x_{i}(t,\omega)=\left[\frac{U_{i}}{\operatorname{mean}(U)},\frac{\lambda_{i}}{\operatorname{mean}(\lambda)},\frac{t}{T}\right]^{T}",
        "其中，x_{i}(t,ω)表示区域i的节点输入特征向量，T表示调度时间窗长度。",
    ),
    (
        "h_{i}^{(0)}=tanh(W_{x}x_{i}+b_{x})",
        r"h_{i}^{(0)}=\tanh(W_{x}x_{i}+b_{x})",
        "其中，h_{i}^{(0)}表示节点i在初始层的隐藏表示，W_{x}和b_{x}分别表示节点编码层的权重矩阵和偏置向量。",
    ),
    (
        "h_{i}^{(l+1)}=tanh(W_{s}h_{i}^{(l)}+W_{m}mean_{j∈N(i)}h_{j}^{(l)})",
        r"h_{i}^{(l+1)}=\tanh\!\left(W_{s}h_{i}^{(l)}+W_{m}\operatorname{mean}_{j\in N(i)}h_{j}^{(l)}\right)",
        "其中，h_{i}^{(l)}表示节点i在第l层的隐藏状态，N(i)表示节点i的邻域集合，W_{s}和W_{m}分别表示自状态变换权重和邻域消息聚合权重。",
    ),
    (
        "score_{ij}=MLP([h_{i},h_{j},e_{ij}])",
        r"\operatorname{score}_{ij}=\operatorname{MLP}([h_{i},h_{j},e_{ij}])",
        "其中，score_{ij}表示从区域i指向区域j的边得分，e_{ij}表示边特征向量，MLP表示多层感知机。",
    ),
    (
        "α_{ij}=κ_{i}exp(score_{ij}/T_{p})/(Σ_{l∈N^{+}(i)}exp(score_{il}/T_{p})), F_{ij}=U_{i}α_{ij}",
        r"\alpha_{ij}=\frac{\kappa_{i}\exp(\operatorname{score}_{ij}/T_{p})}{\sum_{l\in N^{+}(i)}\exp(\operatorname{score}_{il}/T_{p})},\quad F_{ij}=U_{i}\alpha_{ij}",
        "其中，α_{ij}表示从区域i分配至区域j的再平衡比例，κ_{i}表示区域i的最大可调度比例，N^{+}(i)表示区域i的出邻域集合，T_{p}表示softmax温度参数，F_{ij}表示从区域i至区域j的连续再平衡流量。",
    ),
    (
        "L_{dyn}=mean(||R_{U}||^{2})+mean(||R_{S}||^{2})+mean(||R_{R}||^{2})",
        r"L_{dyn}=\operatorname{mean}(\lVert R_{U}\rVert^{2})+\operatorname{mean}(\lVert R_{S}\rVert^{2})+\operatorname{mean}(\lVert R_{R}\rVert^{2})",
        "其中，R_{U}、R_{S}和R_{R}分别表示空闲车辆、载客在途车辆和空车再平衡在途车辆的动力学残差。",
    ),
    (
        "L_{ic}=mean(||U(0)-U_{0}||^{2})+mean(||S(0)||^{2})+mean(||R(0)||^{2})",
        r"L_{ic}=\operatorname{mean}(\lVert U(0)-U_{0}\rVert^{2})+\operatorname{mean}(\lVert S(0)\rVert^{2})+\operatorname{mean}(\lVert R(0)\rVert^{2})",
        "其中，U_{0}表示初始空闲车辆分布。",
    ),
    (
        "L_{obj}=mean((λ-m)^{2})+βmean(Σ_{e∈E}d_{e}F_{e})",
        r"L_{obj}=\operatorname{mean}((\lambda-m)^{2})+\beta\operatorname{mean}\!\left(\sum_{e\in E}d_{e}F_{e}\right)",
        "其中，β表示再平衡成本项权重，λ表示需求强度向量，m表示服务率向量。",
    ),
    (
        "L_{cf}=mean((Σ_{i=1}^{K}U_{i}+Σ_{i=1}^{K}Σ_{j=1}^{K}S_{ij}+Σ_{e∈E}R_{e}-N_{fleet})^{2})",
        r"L_{cf}=\operatorname{mean}\!\left(\left(\sum_{i=1}^{K}U_{i}+\sum_{i=1}^{K}\sum_{j=1}^{K}S_{ij}+\sum_{e\in E}R_{e}-N_{fleet}\right)^{2}\right)",
        "其中，L_{cf}表示车队守恒约束损失。",
    ),
    (
        "L_{total}=w_{dyn}L_{dyn}+w_{ic}L_{ic}+w_{obj}L_{obj}+w_{cf}L_{cf}",
        r"L_{total}=w_{dyn}L_{dyn}+w_{ic}L_{ic}+w_{obj}L_{obj}+w_{cf}L_{cf}",
        "其中，w_{dyn}、w_{ic}、w_{obj}和w_{cf}分别表示各损失项的权重系数。",
    ),
    (
        "n_{ij}=floor(F_{ij}Δt)",
        r"n_{ij}=\lfloor F_{ij}\Delta t\rfloor",
        "其中，n_{ij}表示整数化后的实际派车数量，Δt表示调度时间步长。",
    ),
]


def clear_doc(doc: Document) -> None:
    body = doc._body._element
    for child in list(body):
        if child.tag.endswith("}sectPr"):
            continue
        body.remove(child)


def set_run_font(run, bold: bool | None = None) -> None:
    run.font.name = FONT_EN
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
    run.font.size = FONT_SIZE
    if bold is not None:
        run.bold = bold


def configure_styles(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = FONT_EN
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
    normal.font.size = FONT_SIZE
    normal.paragraph_format.first_line_indent = INDENT
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    for style_name in ["Heading 1", "Heading 2"]:
        try:
            style = doc.styles[style_name]
        except KeyError:
            continue
        style.font.name = FONT_EN
        style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
        style.font.size = FONT_SIZE
        style.font.bold = True
        style.paragraph_format.first_line_indent = None
        style.paragraph_format.line_spacing = 1.5
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(0)
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT


def configure_headers(doc: Document) -> None:
    for section in doc.sections:
        for header in (section.header, section.first_page_header, section.even_page_header):
            for para in header.paragraphs:
                para.paragraph_format.line_spacing = 1.0
                para.paragraph_format.space_before = Pt(0)
                para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.first_line_indent = None
                for run in para.runs:
                    set_run_font(run, bold=run.bold)


def add_text_paragraph(doc: Document, text: str, *, center: bool = False, bold: bool = False, indent: bool = True) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = INDENT if indent else None
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_run_font(run, bold=bold)


def make_omml(latex: str):
    omml = mathml_to_omml(latex_to_mathml(latex))
    if 'xmlns:m=' not in omml:
        omml = omml.replace("<m:oMath", '<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"', 1)
    return parse_xml(omml)


def add_formula_paragraph(doc: Document, latex: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = None
    math_para = OxmlElement("m:oMathPara")
    math_para.append(make_omml(latex))
    p._p.append(math_para)


def set_math_font(docx_path: Path) -> None:
    tmp = docx_path.with_suffix(".math.tmp")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        settings_root = etree.fromstring(zin.read("word/settings.xml"))
        styles_root = etree.fromstring(zin.read("word/styles.xml"))
        document_root = etree.fromstring(zin.read("word/document.xml"))
        math_pr = settings_root.find("m:mathPr", NS)
        if math_pr is None:
            math_pr = etree.SubElement(settings_root, "{%s}mathPr" % NS["m"])
        math_font = math_pr.find("m:mathFont", NS)
        if math_font is None:
            math_font = etree.SubElement(math_pr, "{%s}mathFont" % NS["m"])
        math_font.set("{%s}val" % NS["m"], MATH_FONT)

        for style_math_pr in styles_root.xpath(".//m:mathPr", namespaces=NS):
            style_math_font = style_math_pr.find("m:mathFont", NS)
            if style_math_font is None:
                style_math_font = etree.SubElement(style_math_pr, "{%s}mathFont" % NS["m"])
            style_math_font.set("{%s}val" % NS["m"], MATH_FONT)
        if not styles_root.xpath(".//m:mathPr", namespaces=NS):
            doc_defaults = styles_root.find("w:docDefaults", NS)
            if doc_defaults is None:
                doc_defaults = etree.SubElement(styles_root, "{%s}docDefaults" % NS["w"])
            rpr_default = doc_defaults.find("w:rPrDefault", NS)
            if rpr_default is None:
                rpr_default = etree.SubElement(doc_defaults, "{%s}rPrDefault" % NS["w"])
            rpr = rpr_default.find("w:rPr", NS)
            if rpr is None:
                rpr = etree.SubElement(rpr_default, "{%s}rPr" % NS["w"])
            style_math_pr = rpr.find("m:mathPr", NS)
            if style_math_pr is None:
                style_math_pr = etree.SubElement(rpr, "{%s}mathPr" % NS["m"])
            style_math_font = style_math_pr.find("m:mathFont", NS)
            if style_math_font is None:
                style_math_font = etree.SubElement(style_math_pr, "{%s}mathFont" % NS["m"])
            style_math_font.set("{%s}val" % NS["m"], MATH_FONT)

        for math_run in document_root.xpath(".//m:r", namespaces=NS):
            mrpr = math_run.find("m:rPr", NS)
            if mrpr is None:
                mrpr = etree.Element("{%s}rPr" % NS["m"])
                math_run.insert(0, mrpr)
            nor = mrpr.find("m:nor", NS)
            if nor is None:
                mrpr.append(etree.Element("{%s}nor" % NS["m"]))
            wrpr = math_run.find("w:rPr", NS)
            if wrpr is None:
                wrpr = etree.SubElement(math_run, "{%s}rPr" % NS["w"])
            rfonts = wrpr.find("w:rFonts", NS)
            if rfonts is None:
                rfonts = etree.SubElement(wrpr, "{%s}rFonts" % NS["w"])
            for key in ("ascii", "hAnsi", "cs", "eastAsia"):
                rfonts.set("{%s}%s" % (NS["w"], key), MATH_FONT)
            sz = wrpr.find("w:sz", NS)
            if sz is None:
                sz = etree.SubElement(wrpr, "{%s}sz" % NS["w"])
            sz.set("{%s}val" % NS["w"], str(int(FONT_SIZE.pt * 2)))
            szcs = wrpr.find("w:szCs", NS)
            if szcs is None:
                szcs = etree.SubElement(wrpr, "{%s}szCs" % NS["w"])
            szcs.set("{%s}val" % NS["w"], str(int(FONT_SIZE.pt * 2)))
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/settings.xml":
                data = etree.tostring(settings_root, encoding="utf-8", xml_declaration=True, standalone="yes")
            elif item.filename == "word/styles.xml":
                data = etree.tostring(styles_root, encoding="utf-8", xml_declaration=True, standalone="yes")
            elif item.filename == "word/document.xml":
                data = etree.tostring(document_root, encoding="utf-8", xml_declaration=True, standalone="yes")
            zout.writestr(item, data)
    tmp.replace(docx_path)


def build_text_run(text: str):
    run = etree.Element(f"{{{W_NS}}}r")
    rpr = etree.SubElement(run, f"{{{W_NS}}}rPr")
    rfonts = etree.SubElement(rpr, f"{{{W_NS}}}rFonts")
    rfonts.set(f"{{{W_NS}}}ascii", FONT_EN)
    rfonts.set(f"{{{W_NS}}}hAnsi", FONT_EN)
    rfonts.set(f"{{{W_NS}}}eastAsia", FONT_CN)
    size = etree.SubElement(rpr, f"{{{W_NS}}}sz")
    size.set(f"{{{W_NS}}}val", str(int(FONT_SIZE.pt * 2)))
    size_cs = etree.SubElement(rpr, f"{{{W_NS}}}szCs")
    size_cs.set(f"{{{W_NS}}}val", str(int(FONT_SIZE.pt * 2)))
    text_node = etree.SubElement(run, f"{{{W_NS}}}t")
    if text[:1].isspace() or text[-1:].isspace():
        text_node.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    text_node.text = text
    return run


def split_inline_text(text: str) -> list[tuple[str, str]]:
    parts: list[tuple[str, str]] = []
    last = 0
    for match in INLINE_MATH_RE.finditer(text):
        if match.start() > last:
            parts.append(("text", text[last:match.start()]))
        token = match.group(0)
        parts.append(("math", INLINE_MATH_MAP[token]))
        last = match.end()
    if last < len(text):
        parts.append(("text", text[last:]))
    return parts


def apply_inline_math(docx_path: Path) -> None:
    tmp = docx_path.with_suffix(".inline.tmp")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        document_root = etree.fromstring(zin.read("word/document.xml"))
        for paragraph in document_root.xpath(".//w:p[not(.//m:oMathPara)]", namespaces=NS):
            texts = paragraph.xpath("./w:r/w:t/text()", namespaces=NS)
            if not texts:
                continue
            full_text = "".join(texts)
            if not INLINE_MATH_RE.search(full_text):
                continue
            ppr = paragraph.find("w:pPr", namespaces=NS)
            for child in list(paragraph):
                paragraph.remove(child)
            if ppr is not None:
                paragraph.append(ppr)
            for kind, value in split_inline_text(full_text):
                if not value:
                    continue
                if kind == "text":
                    paragraph.append(build_text_run(value))
                else:
                    paragraph.append(make_omml(value))
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = etree.tostring(document_root, encoding="utf-8", xml_declaration=True, standalone="yes")
            zout.writestr(item, data)
    tmp.replace(docx_path)


def build_spec() -> None:
    doc = Document(SPEC_TEMPLATE)
    clear_doc(doc)
    configure_styles(doc)
    configure_headers(doc)

    add_text_paragraph(doc, "一种基于图神经网络和物理信息神经网络的城市级车辆再平衡方法及系统", center=True, bold=False, indent=False)
    add_text_paragraph(doc, "技术领域", bold=True, indent=False)
    add_text_paragraph(doc, "本发明涉及智能交通、城市级移动出行系统、自动驾驶出租车、网约车或共享车辆的车辆调度技术领域，尤其涉及一种将图神经网络再平衡策略与物理信息神经网络状态约束联合训练的城市级车辆再平衡方法。")
    add_text_paragraph(doc, "背景技术", bold=True, indent=False)
    add_text_paragraph(doc, "城市级移动出行系统需要在空间上连续变化的乘客需求和车辆供给之间进行动态匹配。对于自动驾驶出租车、网约车或共享车辆系统，车辆在完成一次乘客服务后可能到达与出发区域不同的目的地区域，若不及时进行空车再平衡，部分区域会出现车辆短缺、乘客等待时间升高以及整体车辆利用率下降的问题。")
    add_text_paragraph(doc, "现有车辆再平衡方法通常包括启发式规则、线性规划、模型预测控制和强化学习等。上述方法在固定城市图或短时预测场景中具有一定效果，但在多区域、大规模、随机需求和跨城市迁移条件下，仍存在计算成本高、动力学约束显式性不足、训练稳定性弱和对区域划分变化适应性差的问题。")
    add_text_paragraph(doc, "城市区域之间天然形成图结构，区域邻接关系、道路距离、最短路径成本和通行时间可作为图上的边属性；图神经网络能够在不同规模图上共享策略参数，物理信息神经网络能够将状态方程、守恒约束和运营目标嵌入训练过程，因此需要一种同时具备图结构迁移能力、需求不确定性适应能力和物理一致性的车辆再平衡方法。")
    add_text_paragraph(doc, "发明内容", bold=True, indent=False)
    add_text_paragraph(doc, "本发明的目的在于提供一种基于图神经网络和物理信息神经网络的城市级车辆再平衡方法，通过城市交通图构建、随机需求场景生成、车辆状态动力学建模、图神经网络再平衡策略生成以及物理信息神经网络约束训练，实现对城市级车辆再平衡任务的可迁移、可解释和可执行控制。")
    add_text_paragraph(doc, "为实现上述目的，本发明采用如下技术方案：首先将目标服务区域划分为互不重叠的区域节点并构建有向连通交通图；其次生成具有时间自回归和图空间相关性的随机需求场景；然后建立空闲车辆、载客在途车辆和空车再平衡在途车辆的连续时间动力学；再以图神经网络生成区域之间的再平衡比例；最后通过物理信息神经网络将动力学残差、初始条件、运营目标和车队守恒共同纳入联合训练，并在在线阶段输出实际调度任务。")
    add_text_paragraph(doc, "本发明的有益效果包括：一是通过图神经网络共享参数，提升不同区域数量和不同城市图之间的策略迁移能力；二是通过图拉普拉斯协方差需求扰动描述相邻区域需求关联，提高对不确定需求的适应性；三是通过车辆状态动力学和闭合车队守恒损失抑制物理不可行调度；四是通过将连续流量转换为整数派车任务，提高在线调度的工程可执行性。")
    add_text_paragraph(doc, "附图说明", bold=True, indent=False)
    for line in [
        "图1为本发明方法流程示意图；",
        "图2为本发明系统模块结构示意图；",
        "图3为车辆状态转移关系示意图；",
        "图4为图神经网络再平衡策略结构示意图；",
        "图5为物理信息神经网络训练结构示意图；",
        "图6为在线再平衡执行流程示意图。",
    ]:
        add_text_paragraph(doc, line)
    add_text_paragraph(doc, "具体实施方式", bold=True, indent=False)
    add_text_paragraph(doc, "下面结合图1至图6对本发明作进一步说明。应当理解，以下实施例用于解释本发明，而并不用于限制本发明的保护范围。")
    add_text_paragraph(doc, "如图1所示，本实施例的方法包括城市交通图构建、需求场景生成、车辆状态动力学建模、图神经网络策略生成、物理信息神经网络约束训练和在线调度执行六个阶段。")

    for _, latex, explain in DISPLAY_FORMULAS:
        if latex.startswith(r"G="):
            add_text_paragraph(doc, "步骤一，构建城市交通图。将服务区域划分为K个互不重叠的区域单元，定义区域节点集合、边集合和边索引关系：")
        elif latex.startswith(r"T_{ij}^{p}"):
            add_text_paragraph(doc, "根据有向边距离和节点间最短路径成本，建立乘客行程时间和空车再平衡行程时间：")
        elif latex.startswith(r"P_{ij}"):
            add_text_paragraph(doc, "进一步根据目的地区域吸引度和距离衰减项构建乘客目的地转移概率矩阵：")
        elif latex.startswith(r"\varepsilon_{n+1}"):
            add_text_paragraph(doc, "步骤二，生成需求场景。对每一个场景ω_{s}，在离散时间网格上生成需求轨迹，扰动项满足一阶自回归过程：")
        elif latex.startswith(r"\Sigma="):
            add_text_paragraph(doc, "所述创新项协方差矩阵写为：")
        elif latex.startswith(r"\lambda_{i}(t_{n}"):
            add_text_paragraph(doc, "场景需求强度通过非负变换得到：")
        elif latex.startswith(r"m_{i}"):
            add_text_paragraph(doc, "步骤三，建立车辆状态动力学。区域i的乘客服务率由需求强度和本地服务能力共同决定：")
        elif latex.startswith(r"\frac{dS_{ij}}"):
            add_text_paragraph(doc, "载客在途车辆状态满足如下动力学方程：")
        elif latex.startswith(r"\frac{dR_{e}}"):
            add_text_paragraph(doc, "空车再平衡在途车辆状态满足如下动力学方程：")
        elif latex.startswith(r"\frac{dU_{i}}"):
            add_text_paragraph(doc, "空闲车辆状态满足如下动力学方程：")
        elif latex.startswith(r"\sum_{i=1}^{K}U_{i}"):
            add_text_paragraph(doc, "上述状态方程还需满足闭合车队守恒约束：")
        elif latex.startswith(r"x_{i}"):
            add_text_paragraph(doc, "步骤四，构建图神经网络再平衡策略。节点输入特征向量写为：")
        elif latex.startswith(r"h_{i}^{(0)}"):
            add_text_paragraph(doc, "节点编码层输出满足：")
        elif latex.startswith(r"h_{i}^{(l+1)}"):
            add_text_paragraph(doc, "消息传递层更新规则满足：")
        elif latex.startswith(r"\operatorname{score}_{ij}"):
            add_text_paragraph(doc, "边得分网络输出满足：")
        elif latex.startswith(r"\alpha_{ij}"):
            add_text_paragraph(doc, "再平衡分配比例和连续再平衡流量满足：")
        elif latex.startswith(r"L_{dyn}"):
            add_text_paragraph(doc, "步骤五，构建联合训练损失。其中动力学残差损失写为：")
        elif latex.startswith(r"L_{ic}"):
            add_text_paragraph(doc, "初始条件损失写为：")
        elif latex.startswith(r"L_{obj}"):
            add_text_paragraph(doc, "运营目标损失写为：")
        elif latex.startswith(r"L_{cf}"):
            add_text_paragraph(doc, "车队守恒损失写为：")
        elif latex.startswith(r"L_{total}"):
            add_text_paragraph(doc, "总训练损失写为：")
        elif latex.startswith(r"n_{ij}"):
            add_text_paragraph(doc, "步骤六，在线阶段将连续再平衡流量转换为整数派车数量，计算式为：")
        add_formula_paragraph(doc, latex)
        add_text_paragraph(doc, explain)

    add_text_paragraph(doc, "在线执行时，若某源区域可用车辆数量低于安全库存阈值，则降低该区域的最大可调度比例或暂停其继续向外调度；若目标区域需求显著升高，则更新需求特征和边得分，并重新计算派车任务。对于实时道路封闭、边通行时间异常增大等情况，将相应边从候选边集中暂时移除或抬高其通行成本，以保证调度结果始终可执行。")

    doc.save(SPEC_OUT)
    apply_inline_math(SPEC_OUT)
    set_math_font(SPEC_OUT)


def build_claims() -> None:
    doc = Document(CLAIMS_TEMPLATE)
    clear_doc(doc)
    configure_styles(doc)
    configure_headers(doc)

    claim_blocks = [
        "1. 一种基于图神经网络和物理信息神经网络的MoD车辆再平衡方法，其特征在于，包括以下步骤：",
        "步骤一，构建城市交通图。将目标服务区域划分为多个互不重叠的区域单元，以各区域单元的几何中心或服务中心作为节点，根据区域共享边界、近邻补边和连通性修复规则构建城市交通图，并统一计算节点间最短路径成本、乘客行程时间、空车再平衡行程时间以及乘客目的地转移概率矩阵。",
        "步骤二，生成需求场景。基于所述城市交通图构造随机需求场景，将基准需求强度与具有时间自回归性和图空间相关性的扰动项叠加，经非负变换得到各区域在各时刻、各场景下的乘客需求强度。",
        "步骤三，建立车辆状态动力学模型。将车辆状态划分为空闲车辆、载客在途车辆和空车再平衡在途车辆，并根据乘客服务率、目的地转移概率、乘客行程时间、空车再平衡流量和空车行程时间建立闭合车队守恒约束。",
        "步骤四，构建图神经网络再平衡策略。以区域空闲车辆数量、区域需求强度和时间变量作为节点特征，以边距离或边通行成本作为边特征，通过节点编码、消息传递和边得分网络生成各有向边的空车再平衡分配比例。",
        "步骤五，构建场景条件化的物理信息神经网络状态近似器。将车辆状态方程、初始条件、运营目标和闭合车队守恒约束共同纳入训练损失，对图神经网络再平衡策略和状态近似器进行联合训练。",
        "步骤六，在在线运行阶段获取当前车辆分布和需求预测，将训练后的图神经网络输出的连续再平衡流量转换为车辆调度指令，并结合可用车辆数量、调度时间步长和源区域出边容量生成实际空车再平衡任务。",
        "2. 根据权利要求1所述的方法，其特征在于，所述步骤一包括以下子步骤：",
        "S1-1，定义区域节点集合V={1,2,...,K}和有向边集合E，并将任一有向边表示为e=(i,j)。",
        "S1-2，根据边距离d_e和节点间最短路径成本c_ij建立乘客行程时间T^p_ij和空车再平衡行程时间T^r_e。",
        "S1-3，根据目的地区域吸引度a_j和距离衰减项构建乘客目的地转移概率矩阵P_ij，并保证对固定区域i而言全部目的地区域概率之和为1。",
        "3. 根据权利要求1所述的方法，其特征在于，所述步骤二包括以下子步骤：",
        "S2-1，构造基准需求强度λ_i^base(t)，其中i表示区域编号，t表示时间。",
        "S2-2，构造满足一阶自回归过程的扰动项ε_i(t,ω_s)，并利用图拉普拉斯矩阵建立空间相关协方差，其中ω_s表示第s个随机需求场景。",
        "S2-3，对基准需求强度与扰动项之和施加softplus非负变换，得到场景需求强度λ_i(t,ω_s)。",
        "4. 根据权利要求1所述的方法，其特征在于，在所述步骤三中，区域i在时刻t、场景ω下的空闲车辆数量记为U_i(t,ω)，从区域i前往区域j的载客在途车辆数量记为S_ij(t,ω)，沿有向边e行驶的空车再平衡在途车辆数量记为R_e(t,ω)，乘客服务率m_i由需求强度与本地服务能力共同确定；所述动力学模型同时约束乘客出发、乘客到达、空车出发、空车到达以及车队总量守恒。",
        "5. 根据权利要求1所述的方法，其特征在于，在所述步骤四中，节点特征向量x_i(t,ω)至少包括区域空闲车辆归一化值、区域需求归一化值和归一化时间；图神经网络通过节点编码层、至少一层消息传递层和边得分层输出有向边再平衡分配比例α_ij，并根据F_ij=U_iα_ij得到连续再平衡流量；其中同一源区域的各出边通过带温度参数的归一化机制进行统一约束。",
        "6. 根据权利要求1所述的方法，其特征在于，在所述步骤五中，总训练损失由动力学残差损失L_dyn、初始条件损失L_ic、运营目标损失L_obj和闭合车队守恒损失L_cf组成，并采用加权和形式构造总损失L_total；训练过程中按阶段调节各损失项权重，以兼顾状态可行性、需求满足率和再平衡成本。",
        "7. 根据权利要求1所述的方法，其特征在于，在所述步骤六中，实际派车数量n_ij根据连续再平衡流量F_ij与调度时间步长Δt进行整数化生成，并叠加源区域可用空闲车辆数量约束、禁止自环约束、出边容量约束和安全库存阈值约束，以保证同一源区域发出的调度车辆数不超过该区域可用空闲车辆数；当实时路网状态异常时，对整数化派车结果进行二次修正。",
        "8. 根据权利要求1所述的方法，其特征在于，所述方法在迁移至不同城市图或不同区域划分尺度时，保持图神经网络节点编码层、消息传递层和边得分层的共享参数不变，仅根据新城市图重新计算节点特征、边特征、邻接关系、最短路径成本和目的地转移概率矩阵，并对场景嵌入或状态近似器进行微调。",
    ]

    for text in claim_blocks:
        add_text_paragraph(doc, text)

    claim_formulas = [
        DISPLAY_FORMULAS[0],
        DISPLAY_FORMULAS[1],
        DISPLAY_FORMULAS[3],
        DISPLAY_FORMULAS[5],
        DISPLAY_FORMULAS[6],
        DISPLAY_FORMULAS[10],
        DISPLAY_FORMULAS[13],
        DISPLAY_FORMULAS[19],
        DISPLAY_FORMULAS[20],
    ]
    insert_points = {11, 15, 16, 17, 18, 19, 20, 21, 22}
    new_doc = Document(CLAIMS_TEMPLATE)
    clear_doc(new_doc)
    configure_styles(new_doc)
    configure_headers(new_doc)
    formula_iter = iter(claim_formulas)
    for idx, text in enumerate(claim_blocks, 1):
        add_text_paragraph(new_doc, text)
        if idx in insert_points:
            _, latex, explain = next(formula_iter)
            add_formula_paragraph(new_doc, latex)
            add_text_paragraph(new_doc, explain)

    new_doc.save(CLAIMS_OUT)
    apply_inline_math(CLAIMS_OUT)
    set_math_font(CLAIMS_OUT)


def main() -> None:
    build_spec()
    build_claims()


if __name__ == "__main__":
    main()
