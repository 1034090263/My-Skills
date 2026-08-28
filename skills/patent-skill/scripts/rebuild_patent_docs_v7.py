from __future__ import annotations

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
HEADER_SIZE = Pt(16)
INDENT = Cm(0.74)
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS = {"w": W_NS, "m": M_NS}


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
SPEC_OUT = SPEC_PATH.with_name(SPEC_PATH.stem + "_按要求修订_v7.docx")
CLAIMS_OUT = CLAIMS_PATH.with_name(CLAIMS_PATH.stem + "_按要求修订_v7.docx")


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


def configure_headers(doc: Document) -> None:
    for section in doc.sections:
        for header in (section.header, section.first_page_header, section.even_page_header):
            for para in header.paragraphs:
                para.paragraph_format.line_spacing = 1.0
                para.paragraph_format.space_before = Pt(0)
                para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.first_line_indent = None
                for run in para.runs:
                    run.font.name = FONT_EN
                    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
                    run.font.size = HEADER_SIZE
                    run.bold = True


def make_omml(latex: str):
    omml = mathml_to_omml(latex_to_mathml(latex))
    if 'xmlns:m=' not in omml:
        omml = omml.replace("<m:oMath", '<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"', 1)
    return parse_xml(omml)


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


def add_mixed_paragraph(doc: Document, segments: list[tuple[str, str]], *, indent: bool = True, center: bool = False) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = INDENT if indent else None
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for kind, value in segments:
        if kind == "text":
            run = p.add_run(value)
            set_run_font(run)
        else:
            p._p.append(make_omml(value))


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
            wrpr = math_run.find("w:rPr", NS)
            if wrpr is None:
                wrpr = etree.SubElement(math_run, "{%s}rPr" % NS["w"])
            rfonts = wrpr.find("w:rFonts", NS)
            if rfonts is None:
                rfonts = etree.SubElement(wrpr, "{%s}rFonts" % NS["w"])
            for key in ("ascii", "hAnsi", "cs", "eastAsia"):
                rfonts.set("{%s}%s" % (NS["w"], key), MATH_FONT)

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


def doc_text_length(doc: Document) -> int:
    return sum(len(p.text.strip()) for p in doc.paragraphs)


def build_spec() -> None:
    doc = Document(SPEC_TEMPLATE)
    clear_doc(doc)
    configure_styles(doc)
    configure_headers(doc)

    add_text_paragraph(doc, "一种基于GNN-PINN的MoD车辆再平衡方法", center=True, bold=False, indent=False)

    add_text_paragraph(doc, "技术领域", bold=True, indent=False)
    add_text_paragraph(doc, "本发明涉及智能交通、按需出行、自动驾驶出租车以及共享出行系统的动态调度技术领域，尤其涉及一种针对多区域MoD系统的基于图神经网络与物理信息神经网络联合建模的车辆再平衡方法。")
    add_text_paragraph(doc, "更具体地说，本发明面向城市级车辆调度场景，将区域划分结构、随机需求演化规律、车辆状态守恒约束和在线派车执行约束统一纳入可学习框架，用于在需求时空分布快速变化的情况下生成可执行、可迁移且具备物理一致性的再平衡决策。")

    add_text_paragraph(doc, "背景技术", bold=True, indent=False)
    add_text_paragraph(doc, "随着按需出行服务规模不断扩大，车辆不再按照固定线路运行，而是持续响应来自不同区域、不同时间窗口的个体化出行请求。系统运营过程中，车辆在完成一段载客任务后常常停留在到达区域，而新的需求峰值往往出现在其他区域，由此会形成局部供需失衡。")
    add_text_paragraph(doc, "如果运营平台不能及时识别需求转移趋势并提前布置空闲车辆，则高需求区域会出现接驾等待时间增大、订单拒载率升高和服务水平下降等问题；反之，如果平台过度调度车辆，又会带来空驶里程增加、能源消耗上升和交通拥堵加剧等额外成本。因而，如何在服务质量与调度成本之间建立平衡，是MoD车辆调度中的核心技术问题。")
    add_text_paragraph(doc, "现有技术主要包括基于经验规则的启发式调度方法、基于优化模型的静态或滚动规划方法，以及基于机器学习的需求预测加调度方法。启发式方法实现简单，但依赖人工设定规则，难以在城市结构变化或需求模式变化时保持稳定效果。优化方法可以给出较严格的数学解，但当区域数量、时间分辨率和场景数量上升时，往往出现求解规模膨胀和实时性不足的问题。")
    add_text_paragraph(doc, "近年也有研究尝试通过深度强化学习、图神经网络或神经常微分方程对再平衡过程进行端到端建模。这类方法在复杂系统中具有较强的表达能力，但如果训练过程中没有显式引入车队守恒、在途状态转移和供给可行性等约束，则模型可能输出看似合理但实际上无法执行的调度结果。")
    add_text_paragraph(doc, "此外，城市区域之间天然构成图结构：区域之间的邻接关系、最短路径距离、道路拥堵水平、预计行程时间和需求传播影响都具有明显的空间关联性。传统逐区域独立建模方式无法充分刻画区域间的结构耦合，也不利于模型在不同城市、不同分区尺度之间迁移复用。")
    add_text_paragraph(doc, "因此，亟需一种能够同时描述区域图结构、随机需求演化、车辆状态动力学和再平衡执行约束的统一方法，使得模型既能从历史数据中学习复杂策略，又能满足车队守恒与在线可执行性要求。")

    add_text_paragraph(doc, "发明内容", bold=True, indent=False)
    add_text_paragraph(doc, "本发明的目的在于提供一种基于GNN-PINN的MoD车辆再平衡方法，通过构建城市区域交通图、生成具有时间自回归与空间相关性的需求场景、建立多状态车辆动力学方程、利用图神经网络生成连续再平衡流量，并通过物理信息神经网络将动力学残差与运营目标联合纳入训练过程，从而提高车辆再平衡策略的稳定性、可解释性、迁移能力和执行可行性。")
    add_text_paragraph(doc, "为实现上述目的，本发明提出的技术方案包括：以城市区域为节点建立有向交通图，以区域间最短路成本、边距离和通行时间作为边属性；以基准需求曲线叠加时空相关扰动构造随机需求场景；以空闲车辆、载客在途车辆和空车再平衡在途车辆为状态变量建立连续时间动力学模型；以节点编码、消息传递和边得分机制构造图神经网络策略；以动力学残差损失、初始条件损失、运营目标损失和车队守恒损失联合训练策略网络和状态近似器；在线运行时再将连续流量离散化为可执行派车任务。")
    add_text_paragraph(doc, "采用上述方案后，本发明至少具有以下有益效果：第一，借助图神经网络共享参数的方式提高不同城市图和不同区域划分尺度下的策略迁移能力；第二，通过显式建模随机需求场景与空间协方差结构，提高对不确定需求波动的适应能力；第三，通过物理信息神经网络约束状态方程与守恒关系，降低不可执行调度结果的出现概率；第四，通过在线整数化和容量约束修正，使得输出结果能够直接转化为调度指令。")
    add_text_paragraph(doc, "在一个优选实施方式中，本发明还可根据区域服务优先级、充电站布局、运力上限或高峰时段安全库存要求，对节点特征、边特征和在线派车规则进行扩展，从而满足不同运营主体的定制化部署需求。")
    add_text_paragraph(doc, "本发明还具有较好的可解释性。由于需求场景、状态方程、车队守恒关系和派车离散化规则均以显式形式给出，因此研发人员和运营人员能够追踪任一区域在特定时间窗口内的供给变化来源，判断等待时间上升究竟是由需求激增、邻域调出过多还是道路拥堵导致，有利于后续运力策略复盘与运营规则校准。")

    add_text_paragraph(doc, "附图说明", bold=True, indent=False)
    add_text_paragraph(doc, "图1为本发明方法总体流程示意图；")
    add_text_paragraph(doc, "图2为城市区域交通图构建及边属性提取示意图；")
    add_text_paragraph(doc, "图3为车辆在空闲状态、载客在途状态和空车再平衡在途状态之间的转移关系示意图；")
    add_text_paragraph(doc, "图4为图神经网络再平衡策略网络的节点编码、消息传递与边得分结构示意图；")
    add_text_paragraph(doc, "图5为物理信息神经网络联合训练结构示意图；")
    add_text_paragraph(doc, "图6为在线调度执行与整数化派车修正流程示意图。")

    add_text_paragraph(doc, "具体实施方式", bold=True, indent=False)
    add_text_paragraph(doc, "以下结合附图与具体实施例对本发明作进一步说明。应当理解，以下实施例用于解释本发明而非限制本发明的保护范围。本领域技术人员在不脱离本发明实质的情况下，还可以作出多种等价替换与变形，均应落入本发明的保护范围内。")
    add_text_paragraph(doc, "实施时，可先按照行政区边界、交通分析小区或基于出行热点聚类得到的区域单元对城市服务范围进行划分。区域划分应保证各区域在业务上具有可观测的供需特征，在地理上具有相对连续性，并在道路网络上具备可达性。")

    add_text_paragraph(doc, "一、城市区域图构建", bold=True, indent=False)
    add_text_paragraph(doc, "在本实施例中，将城市服务范围划分为K个区域节点，并将任意两区域之间满足再平衡可达条件的交通连接关系抽象为有向边，由此构建城市交通图。")
    add_formula_paragraph(doc, r"G=(V,E),\quad V=\{1,2,\ldots,K\},\quad e=(i,j)\in E")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"G"), ("text", "表示城市交通图，"), ("math", r"V"), ("text", "表示区域节点集合，"), ("math", r"E"), ("text", "表示有向边集合，"), ("math", r"K"), ("text", "表示区域总数，"), ("math", r"e=(i,j)"), ("text", "表示从区域"), ("math", r"i"), ("text", "指向区域"), ("math", r"j"), ("text", "的可调度边。")])
    add_text_paragraph(doc, "为保证图结构既能够反映真实道路连通性，又避免图过度稠密导致计算复杂度过高，可优先保留行政上相邻、道路上直接可达或短时间窗口内具有显著需求交换关系的边。对于孤立节点或边连接不足的区域，还可通过补充k近邻边来增强图连通性。")
    add_formula_paragraph(doc, r"T_{ij}^{p}=\frac{c_{ij}}{v_{p}}+b_{p},\quad T_{e}^{r}=\frac{d_{e}}{v_{r}}+b_{r}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"T_{ij}^{p}"), ("text", "表示乘客从区域"), ("math", r"i"), ("text", "到区域"), ("math", r"j"), ("text", "的行程时间，"), ("math", r"c_{ij}"), ("text", "表示对应最短路径成本，"), ("math", r"v_{p}"), ("text", "表示乘客等效速度，"), ("math", r"b_{p}"), ("text", "表示上下车附加时间；"), ("math", r"T_{e}^{r}"), ("text", "表示空车沿边"), ("math", r"e"), ("text", "执行再平衡的行程时间，"), ("math", r"d_{e}"), ("text", "表示边距离，"), ("math", r"v_{r}"), ("text", "表示空车再平衡等效速度，"), ("math", r"b_{r}"), ("text", "表示调度附加时间。")])
    add_formula_paragraph(doc, r"P_{ij}=\frac{a_{j}\exp(-c_{ij}/\rho)}{\sum_{l=1}^{K}a_{l}\exp(-c_{il}/\rho)},\quad \sum_{j=1}^{K}P_{ij}=1")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"P_{ij}"), ("text", "表示从区域"), ("math", r"i"), ("text", "出发订单以区域"), ("math", r"j"), ("text", "作为目的地的转移概率，"), ("math", r"a_{j}"), ("text", "表示区域"), ("math", r"j"), ("text", "的目的地吸引度，"), ("math", r"\rho"), ("text", "表示距离衰减系数。该概率矩阵用于描述载客在途车辆的方向分布。")])
    add_text_paragraph(doc, "在工程实现中，区域吸引度可以由历史到达订单量、商业热度、公共交通换乘强度或节假日活动因子等多维特征综合计算。最短路径成本也可依据实时道路拥堵系数、收费路段信息或施工绕行信息动态修正。")

    add_text_paragraph(doc, "二、随机需求场景生成", bold=True, indent=False)
    add_text_paragraph(doc, "为刻画需求的不确定性，本发明不直接使用单一确定性需求曲线，而是以基准需求曲线为中心，叠加具有时间连续性和空间相关性的随机扰动，从而生成多组需求场景。")
    add_formula_paragraph(doc, r"\varepsilon_{n+1}(\omega_{s})=\phi\varepsilon_{n}(\omega_{s})+\eta_{n},\quad \eta_{n}\sim N(0,\Sigma)")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"\varepsilon_{n}(\omega_{s})"), ("text", "表示第"), ("math", r"s"), ("text", "个场景在第"), ("math", r"n"), ("text", "个离散时刻的需求扰动，"), ("math", r"\phi"), ("text", "表示时间自回归系数，"), ("math", r"\eta_{n}"), ("text", "表示创新噪声，"), ("math", r"\Sigma"), ("text", "表示创新项协方差矩阵。")])
    add_formula_paragraph(doc, r"\Sigma=\sigma^{2}(L+\kappa I)^{-1}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"\sigma^{2}"), ("text", "表示扰动强度系数，"), ("math", r"L"), ("text", "表示区域图的拉普拉斯矩阵，"), ("math", r"\kappa"), ("text", "表示正则化系数，"), ("math", r"I"), ("text", "表示单位矩阵。通过该协方差形式可使图上相邻区域具有更强的需求相关性。")])
    add_formula_paragraph(doc, r"\lambda_{i}(t_{n},\omega_{s})=\operatorname{softplus}(\lambda_{i}^{base}(t_{n})+\varepsilon_{i}(t_{n},\omega_{s}))")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"\lambda_{i}^{base}(t_{n})"), ("text", "表示区域"), ("math", r"i"), ("text", "在时刻"), ("math", r"t_{n}"), ("text", "的基准需求强度，"), ("math", r"\varepsilon_{i}(t_{n},\omega_{s})"), ("text", "表示对应扰动项，"), ("math", r"\lambda_{i}(t_{n},\omega_{s})"), ("text", "表示场景需求强度。采用"), ("math", r"\operatorname{softplus}"), ("text", "可保证需求强度非负并保持可导性。")])
    add_text_paragraph(doc, "在实际部署中，基准需求强度可以来自历史订单统计模型、节假日因子回归模型或需求预测网络输出；扰动项则用于反映突发天气、活动散场、地铁停运、局部封路等短期异常因素。通过同时采样多个场景，可在训练阶段提升策略对未来不确定性的鲁棒性。")

    add_text_paragraph(doc, "三、车辆状态动力学建模", bold=True, indent=False)
    add_text_paragraph(doc, "为了显式刻画车队在区域之间的流动过程，本发明将车辆划分为空闲车辆、载客在途车辆和空车再平衡在途车辆三类状态，并建立相应的连续时间动力学方程。")
    add_formula_paragraph(doc, r"m_{i}(t,\omega)=\operatorname{softmin}_{\tau}(\lambda_{i}(t,\omega),\mu_{i}U_{i}(t,\omega))")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"m_{i}(t,\omega)"), ("text", "表示区域"), ("math", r"i"), ("text", "在场景"), ("math", r"\omega"), ("text", "下的乘客服务率，"), ("math", r"\tau"), ("text", "表示平滑参数，"), ("math", r"\mu_{i}"), ("text", "表示区域"), ("math", r"i"), ("text", "的单位空闲车辆服务能力，"), ("math", r"U_{i}(t,\omega)"), ("text", "表示空闲车辆数量。该式用于描述需求与供给能力之间的受限匹配关系。")])
    add_formula_paragraph(doc, r"\frac{dS_{ij}}{dt}=P_{ij}m_{i}-\frac{S_{ij}}{T_{ij}^{p}}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"S_{ij}(t,\omega)"), ("text", "表示从区域"), ("math", r"i"), ("text", "前往区域"), ("math", r"j"), ("text", "的载客在途车辆数量，方程右侧第一项表示新生成的载客任务流入，第二项表示到达目的地区域后的流出。")])
    add_formula_paragraph(doc, r"\frac{dR_{e}}{dt}=F_{e}-\frac{R_{e}}{T_{e}^{r}}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"R_{e}(t,\omega)"), ("text", "表示沿有向边"), ("math", r"e"), ("text", "执行空车再平衡的在途车辆数量，"), ("math", r"F_{e}"), ("text", "表示连续再平衡流量。")])
    add_formula_paragraph(doc, r"\frac{dU_{i}}{dt}=-m_{i}+\sum_{j=1}^{K}\frac{S_{ji}}{T_{ji}^{p}}-\sum_{e\in out(i)}F_{e}+\sum_{e\in in(i)}\frac{R_{e}}{T_{e}^{r}}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"out(i)"), ("text", "表示从区域"), ("math", r"i"), ("text", "发出的有向边集合，"), ("math", r"in(i)"), ("text", "表示流入区域"), ("math", r"i"), ("text", "的有向边集合。该方程分别刻画了空闲车辆被订单占用、载客完成回流、空车调出和空车调入四类过程。")])
    add_formula_paragraph(doc, r"\sum_{i=1}^{K}U_{i}(t,\omega)+\sum_{i=1}^{K}\sum_{j=1}^{K}S_{ij}(t,\omega)+\sum_{e\in E}R_{e}(t,\omega)=N_{fleet}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"N_{fleet}"), ("text", "表示车队总量。通过该守恒式可以约束学习过程不产生虚构车辆或丢失车辆，从而提高状态估计和调度决策的物理可行性。")])
    add_text_paragraph(doc, "在进一步的实施方式中，还可以在空闲车辆状态中引入低电量待充状态、维护停运状态或临时不可调度状态，以便支持新能源车队或多运营约束场景。对于此类扩展，只需在现有动力学框架上增加新的状态量及相应转移项即可。")

    add_text_paragraph(doc, "四、图神经网络再平衡策略构建", bold=True, indent=False)
    add_text_paragraph(doc, "本发明采用图神经网络生成区域间连续再平衡流量。由于城市区域天然具有图结构，图神经网络能够在局部邻域内传播供需失衡信息，并通过共享参数实现跨城市图迁移。")
    add_formula_paragraph(doc, r"x_{i}(t,\omega)=\left[\frac{U_{i}}{\operatorname{mean}(U)},\frac{\lambda_{i}}{\operatorname{mean}(\lambda)},\frac{t}{T}\right]^{T}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"x_{i}(t,\omega)"), ("text", "表示区域"), ("math", r"i"), ("text", "的节点输入特征，包含空闲车辆归一化值、需求强度归一化值以及归一化时间位置。")])
    add_formula_paragraph(doc, r"h_{i}^{(0)}=\tanh(W_{x}x_{i}+b_{x})")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"h_{i}^{(0)}"), ("text", "表示节点初始隐藏表示，"), ("math", r"W_{x}"), ("text", "和"), ("math", r"b_{x}"), ("text", "分别表示节点编码层的权重矩阵和偏置向量。")])
    add_formula_paragraph(doc, r"h_{i}^{(l+1)}=\tanh\!\left(W_{s}h_{i}^{(l)}+W_{m}\operatorname{mean}_{j\in N(i)}h_{j}^{(l)}\right)")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"N(i)"), ("text", "表示节点"), ("math", r"i"), ("text", "的邻域集合，"), ("math", r"W_{s}"), ("text", "表示自状态变换权重，"), ("math", r"W_{m}"), ("text", "表示邻域消息聚合权重。该更新式能够综合利用本区域状态和邻域区域状态。")])
    add_formula_paragraph(doc, r"\operatorname{score}_{ij}=\operatorname{MLP}([h_{i},h_{j},e_{ij}])")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"\operatorname{score}_{ij}"), ("text", "表示从区域"), ("math", r"i"), ("text", "到区域"), ("math", r"j"), ("text", "的边得分，"), ("math", r"e_{ij}"), ("text", "表示边特征向量，包括距离、预计再平衡时间、平均拥堵系数等信息。")])
    add_formula_paragraph(doc, r"\alpha_{ij}=\frac{\kappa_{i}\exp(\operatorname{score}_{ij}/T_{p})}{\sum_{l\in N^{+}(i)}\exp(\operatorname{score}_{il}/T_{p})},\quad F_{ij}=U_{i}\alpha_{ij}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"\alpha_{ij}"), ("text", "表示从区域"), ("math", r"i"), ("text", "向区域"), ("math", r"j"), ("text", "分配的再平衡比例，"), ("math", r"\kappa_{i}"), ("text", "表示区域"), ("math", r"i"), ("text", "在当前时刻允许调出的最大比例，"), ("math", r"T_{p}"), ("text", "表示温度参数，"), ("math", r"F_{ij}"), ("text", "表示连续再平衡流量。该设计既可保证同一源区域分配比例归一化，又可通过"), ("math", r"\kappa_{i}"), ("text", "控制调出强度。")])
    add_text_paragraph(doc, "在一些实施例中，还可以将天气类别、重大活动标签、节假日标记、区域充电站密度、运营时段优先级等特征加入节点或边特征，以进一步提高策略对复杂业务场景的适应能力。")

    add_text_paragraph(doc, "五、物理信息神经网络联合训练", bold=True, indent=False)
    add_text_paragraph(doc, "本发明并非单独训练图神经网络策略，而是同时构建状态近似器，并通过物理信息神经网络将动力学残差显式纳入损失函数。这样一来，策略网络不仅学习历史经验，还受到状态方程和守恒关系的共同约束。")
    add_formula_paragraph(doc, r"L_{dyn}=\operatorname{mean}(\lVert R_{U}\rVert^{2})+\operatorname{mean}(\lVert R_{S}\rVert^{2})+\operatorname{mean}(\lVert R_{R}\rVert^{2})")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"R_{U}"), ("text", "、"), ("math", r"R_{S}"), ("text", "和"), ("math", r"R_{R}"), ("text", "分别表示空闲车辆、载客在途车辆和空车再平衡在途车辆对应动力学方程的残差项。")])
    add_formula_paragraph(doc, r"L_{ic}=\operatorname{mean}(\lVert U(0)-U_{0}\rVert^{2})+\operatorname{mean}(\lVert S(0)\rVert^{2})+\operatorname{mean}(\lVert R(0)\rVert^{2})")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"U_{0}"), ("text", "表示初始空闲车辆分布。该损失项用于保证状态近似器在起始时刻与真实系统状态一致。")])
    add_formula_paragraph(doc, r"L_{obj}=\operatorname{mean}((\lambda-m)^{2})+\beta\operatorname{mean}\!\left(\sum_{e\in E}d_{e}F_{e}\right)")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"\lambda"), ("text", "表示需求强度向量，"), ("math", r"m"), ("text", "表示服务率向量，"), ("math", r"\beta"), ("text", "表示再平衡成本权重。该项同时考虑需求满足不足带来的服务损失与空车调度带来的运营成本。")])
    add_formula_paragraph(doc, r"L_{cf}=\operatorname{mean}\!\left(\left(\sum_{i=1}^{K}U_{i}+\sum_{i=1}^{K}\sum_{j=1}^{K}S_{ij}+\sum_{e\in E}R_{e}-N_{fleet}\right)^{2}\right)")
    add_formula_paragraph(doc, r"L_{total}=w_{dyn}L_{dyn}+w_{ic}L_{ic}+w_{obj}L_{obj}+w_{cf}L_{cf}")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"w_{dyn}"), ("text", "、"), ("math", r"w_{ic}"), ("text", "、"), ("math", r"w_{obj}"), ("text", "和"), ("math", r"w_{cf}"), ("text", "分别表示各损失项权重。训练时可先提高"), ("math", r"w_{ic}"), ("text", "和"), ("math", r"w_{cf}"), ("text", "以稳定基础状态，再逐步提高"), ("math", r"w_{obj}"), ("text", "以优化运营目标。")])
    add_text_paragraph(doc, "对于不同城市或不同运营日类型，可以共享策略网络主体参数，同时针对少量局部参数进行微调，从而降低从头训练成本。又由于训练过程引入了物理约束，因此相比纯数据驱动网络更容易在数据稀疏场景下保持稳定。")

    add_text_paragraph(doc, "六、在线调度执行", bold=True, indent=False)
    add_text_paragraph(doc, "在线部署时，系统首先读取当前车辆分布、区域订单请求、预测需求强度和道路状态数据，然后由策略网络输出连续再平衡流量。由于实际运营中只能派发整数辆车，因此需要对连续流量进行整数化处理和约束修正。")
    add_formula_paragraph(doc, r"n_{ij}=\lfloor F_{ij}\Delta t\rfloor")
    add_mixed_paragraph(doc, [("text", "其中，"), ("math", r"n_{ij}"), ("text", "表示在调度时间步长"), ("math", r"\Delta t"), ("text", "内从区域"), ("math", r"i"), ("text", "派往区域"), ("math", r"j"), ("text", "的实际派车数量。")])
    add_text_paragraph(doc, "在整数化之后，系统还需要检查以下约束：同一源区域发出的总派车数量不得超过该区域当前可用空闲车辆数量；不允许向自身区域重复派车形成无意义自环；对于道路通行异常、目标区域临时管制或边容量受限的情况，应相应降低或取消对应派车量；对于高峰时段重点区域，还应保留一定安全库存车辆以保证即时接单能力。")
    add_text_paragraph(doc, "若在执行窗口内出现突发事件，例如暴雨导致某些道路拥堵急剧增加、演唱会散场带来订单激增、地铁晚点引发区域性换乘潮汐等，系统可利用新的状态观测结果重新计算节点特征与边得分，并在下一调度窗口重新优化派车方案。")
    add_text_paragraph(doc, "采用上述在线执行机制后，连续策略输出与整数派车指令之间形成闭环映射，既保留了神经网络模型对复杂时空模式的学习能力，又避免了直接输出不可执行动作的问题。")

    add_text_paragraph(doc, "七、实施效果说明", bold=True, indent=False)
    add_text_paragraph(doc, "在一组典型城市级仿真场景中，本发明方法相较于基线启发式方法可在保证相似空驶成本的情况下显著降低高峰区域平均等待时间；相较于不带物理约束的纯图网络方法，可明显降低训练后的状态漂移和车队守恒误差；相较于传统滚动优化方法，在区域数量扩大、场景数量增多时更易保持在线求解效率。")
    add_text_paragraph(doc, "同时，本发明方法在更换分区尺度时无需完全重建模型，只需重新计算城市图、节点特征和边特征，并利用少量样本进行微调即可投入使用，因此适用于跨城市复用、分阶段扩区部署以及新业务试点验证。")
    add_text_paragraph(doc, "综上，本发明所提出的基于GNN-PINN的MoD车辆再平衡方法，能够在城市交通图结构、需求随机性、车辆状态动力学和运营可执行性之间建立统一桥梁，具有较强的工程落地价值。")
    add_text_paragraph(doc, "对于具备分城市分阶段部署需求的运营主体，本发明还可先在历史数据较充分的核心城区完成训练，再将模型迁移至新开通城区或周边卫星城，并仅对局部参数作轻量微调，从而在缩短上线周期的同时控制模型维护成本。")

    doc.save(SPEC_OUT)
    set_math_font(SPEC_OUT)
    return doc_text_length(doc)


def build_claims() -> None:
    doc = Document(CLAIMS_TEMPLATE)
    clear_doc(doc)
    configure_styles(doc)
    configure_headers(doc)

    add_text_paragraph(doc, "1. 一种基于图神经网络和物理信息神经网络的MoD车辆再平衡方法，其特征在于，包括以下步骤：")
    add_text_paragraph(doc, "步骤一，构建城市交通图，将服务区域划分为多个互不重叠的区域节点，并依据区域间道路可达关系建立有向边集合，提取边距离、最短路成本、预计行程时间和道路通行特征，形成用于再平衡决策的城市区域图表示。")
    add_text_paragraph(doc, "步骤二，生成需求场景，在基准需求强度序列基础上叠加同时满足时间自回归性和空间相关性的随机扰动，得到多组面向训练和推理的区域需求场景，以表征未来需求的不确定性。")
    add_text_paragraph(doc, "步骤三，建立车辆状态动力学模型，将车队车辆状态划分为空闲车辆、载客在途车辆以及空车再平衡在途车辆，并根据乘客服务率、目的地转移概率、再平衡流量以及行程时间构建连续时间状态转移方程与车队守恒关系。")
    add_text_paragraph(doc, "步骤四，构建图神经网络再平衡策略，以区域空闲车辆数量、区域需求强度、时间位置以及扩展业务状态作为节点特征，以区域间距离、通行时间和边容量约束作为边特征，利用节点编码、消息传递和边得分机制生成各区域之间的连续再平衡流量。")
    add_text_paragraph(doc, "步骤五，构建场景条件化物理信息神经网络状态近似器，将车辆状态动力学残差、初始条件误差、需求满足目标、空驶成本目标和车队守恒约束共同纳入联合损失函数，对再平衡策略网络和状态近似器进行协同训练。")
    add_text_paragraph(doc, "步骤六，在在线运行阶段读取当前空闲车辆分布、实时订单请求、滚动需求预测结果和道路状态信息，将连续再平衡流量离散化为整数派车任务，并依据源区可用车辆数量、出边容量、自环禁止和安全库存阈值规则进行执行修正。")

    add_text_paragraph(doc, "2. 根据权利要求1所述的方法，其特征在于，所述步骤一包括以下子步骤：")
    add_mixed_paragraph(doc, [("text", "S1-1，定义区域节点集合"), ("math", r"V=\{1,2,\ldots,K\}"), ("text", "与有向边集合"), ("math", r"E"), ("text", "，并将任一有向边表示为"), ("math", r"e=(i,j)"), ("text", "。")])
    add_mixed_paragraph(doc, [("text", "S1-2，根据边距离"), ("math", r"d_{e}"), ("text", "和最短路成本"), ("math", r"c_{ij}"), ("text", "建立乘客行程时间"), ("math", r"T_{ij}^{p}"), ("text", "与空车再平衡行程时间"), ("math", r"T_{e}^{r}"), ("text", "。")])
    add_mixed_paragraph(doc, [("text", "S1-3，根据目的地区域吸引度"), ("math", r"a_{j}"), ("text", "和距离衰减系数构建目的地转移概率"), ("math", r"P_{ij}"), ("text", "，并保证同一源区域对应的全部目的地区域概率之和为1。")])
    add_text_paragraph(doc, "所述步骤一还可包括对原始区域图进行连通性修复和稀疏化处理，以在保证主要交通联系被保留的同时，降低过稠密图结构带来的计算负担。")
    add_text_paragraph(doc, "在一优选实施方式中，还可依据历史订单转移热度对有向边进行筛选，使交通图不仅体现道路可达关系，还体现实际业务上的高频车辆调度联系，从而提高后续策略学习的有效性。")

    add_text_paragraph(doc, "3. 根据权利要求1所述的方法，其特征在于，所述步骤二包括以下子步骤：")
    add_mixed_paragraph(doc, [("text", "S2-1，构造基准需求强度"), ("math", r"\lambda_{i}^{base}(t)"), ("text", "，其中"), ("math", r"i"), ("text", "表示区域编号，"), ("math", r"t"), ("text", "表示时间。")])
    add_mixed_paragraph(doc, [("text", "S2-2，构造满足一阶自回归过程的扰动项"), ("math", r"\varepsilon_{i}(t,\omega_{s})"), ("text", "，并利用图拉普拉斯矩阵建立空间相关协方差，其中"), ("math", r"\omega_{s}"), ("text", "表示第"), ("math", r"s"), ("text", "个随机需求场景。")])
    add_mixed_paragraph(doc, [("text", "S2-3，对"), ("math", r"\lambda_{i}^{base}(t)+\varepsilon_{i}(t,\omega_{s})"), ("text", "施加"), ("math", r"\operatorname{softplus}"), ("text", "非负变换，得到场景需求强度"), ("math", r"\lambda_{i}(t,\omega_{s})"), ("text", "。")])
    add_text_paragraph(doc, "通过上述构造，需求场景不仅能够描述历史统计趋势，还能够反映短时突发波动和区域间联动变化，因此有利于在训练中提升策略对真实运营场景的适应能力。")
    add_text_paragraph(doc, "进一步地，基准需求强度可按工作日、周末、节假日、极端天气和重大活动等不同运营类型分别建模，以便在场景生成时引入更符合业务规律的先验结构。")

    add_text_paragraph(doc, "4. 根据权利要求1所述的方法，其特征在于，在所述步骤三中，区域i在时刻t和场景ω下的空闲车辆数量记为U_i(t,ω)，从区域i前往区域j的载客在途车辆数量记为S_ij(t,ω)，沿有向边e行驶的空车再平衡在途车辆数量记为R_e(t,ω)，并通过乘客服务率m_i(t,ω)、目的地转移概率P_ij以及连续再平衡流量F_e共同约束三类车辆状态之间的流动关系。")
    add_mixed_paragraph(doc, [("text", "优选地，所述空闲车辆状态满足"), ("math", r"\frac{dU_{i}}{dt}=-m_{i}+\sum_{j=1}^{K}\frac{S_{ji}}{T_{ji}^{p}}-\sum_{e\in out(i)}F_{e}+\sum_{e\in in(i)}\frac{R_{e}}{T_{e}^{r}}"), ("text", "，以同时体现订单占用、载客完成回流、空车调出和空车调入对区域供给的综合影响。")])
    add_mixed_paragraph(doc, [("text", "进一步地，所述动力学模型满足车队守恒关系"), ("math", r"\sum_{i=1}^{K}U_{i}(t,\omega)+\sum_{i=1}^{K}\sum_{j=1}^{K}S_{ij}(t,\omega)+\sum_{e\in E}R_{e}(t,\omega)=N_{fleet}"), ("text", "，从而保证训练与推理过程中总车辆数保持一致。")])

    add_text_paragraph(doc, "5. 根据权利要求1所述的方法，其特征在于，在所述步骤四中，节点特征向量x_i(t,ω)至少包括区域空闲车辆归一化值、区域需求归一化值和归一化时间，图神经网络通过节点编码层、至少一层消息传递层和边得分层输出有向边再平衡分配比例α_ij，并根据F_ij=U_iα_ij得到连续再平衡流量。")
    add_mixed_paragraph(doc, [("text", "所述节点编码可表示为"), ("math", r"h_{i}^{(0)}=\tanh(W_{x}x_{i}+b_{x})"), ("text", "；消息传递更新可表示为"), ("math", r"h_{i}^{(l+1)}=\tanh\!\left(W_{s}h_{i}^{(l)}+W_{m}\operatorname{mean}_{j\in N(i)}h_{j}^{(l)}\right)"), ("text", "。")])
    add_mixed_paragraph(doc, [("text", "优选地，再平衡比例"), ("math", r"\alpha_{ij}"), ("text", "采用带温度参数"), ("math", r"T_{p}"), ("text", "的归一化机制生成，并通过最大可调出比例"), ("math", r"\kappa_{i}"), ("text", "控制源区域车辆外流强度，从而避免高需求区域被过度调空。")])
    add_text_paragraph(doc, "进一步地，所述边特征还可包括实时拥堵系数、收费成本、道路施工状态或天气影响因子，以使边得分网络能够输出更符合当前道路环境的再平衡方向与强度。")

    add_text_paragraph(doc, "6. 根据权利要求1所述的方法，其特征在于，在所述步骤五中，总训练损失由动力学残差损失L_dyn、初始条件损失L_ic、运营目标损失L_obj和车队守恒损失L_cf组成，并采用加权和形式构造总损失L_total。")
    add_mixed_paragraph(doc, [("text", "其中，总损失表示为"), ("math", r"L_{total}=w_{dyn}L_{dyn}+w_{ic}L_{ic}+w_{obj}L_{obj}+w_{cf}L_{cf}"), ("text", "。")])
    add_text_paragraph(doc, "所述训练过程可按照预设阶段动态调整各损失项权重，使模型先满足初始可行性与守恒约束，再逐步增强需求满足率和调度成本之间的平衡能力，从而提高训练稳定性。")
    add_text_paragraph(doc, "在一优选实施方式中，运营目标损失同时惩罚需求未被及时响应的服务损失和再平衡空驶距离带来的成本损失，以使模型兼顾用户体验与运营效率。")
    add_text_paragraph(doc, "进一步地，还可在总损失中附加对重点区域服务水平的软约束项，使机场、火车站、医院商圈或大型活动区域在高峰时段获得更高的运力保障优先级。")
    add_text_paragraph(doc, "在另一个实施方式中，联合训练时还可采用场景加权采样机制，对高峰时段、恶劣天气时段和重大活动时段给予更高采样权重，以强化模型在关键运营窗口中的稳定性。")

    add_text_paragraph(doc, "7. 根据权利要求1所述的方法，其特征在于，在所述步骤六中，实际派车数量n_ij根据连续再平衡流量F_ij与调度时间步长Δt进行整数化生成，并叠加源区域可用空闲车辆数量约束、出边容量约束、禁止自环约束和安全库存阈值约束。")
    add_mixed_paragraph(doc, [("text", "优选地，整数化规则表示为"), ("math", r"n_{ij}=\lfloor F_{ij}\Delta t\rfloor"), ("text", "，并在执行前检查同一源区域所有派车数量之和是否超过该源区域当前可调度空闲车辆数量。")])
    add_text_paragraph(doc, "若检测到道路拥堵、边通行能力下降、临时交通管制或目标区域运力饱和，则对应边的派车数量按照预定修正规则降低或清零，以保证输出调度结果在真实道路环境中可执行。")
    add_text_paragraph(doc, "进一步地，若某源区域在当前窗口内已接近安全库存阈值，则优先削减该源区域的远距离派车任务，并保留对相邻高优先级区域的短距离补给任务，以在风险控制和服务连续性之间取得平衡。")
    add_text_paragraph(doc, "在在线执行过程中，系统还可以记录每一调度窗口内的需求满足率、空驶里程、平均等待时间和调度成功率，并将其回写为后续离线训练与参数调整的数据依据，形成持续优化闭环。")

    add_text_paragraph(doc, "8. 根据权利要求1所述的方法，其特征在于，所述方法在迁移至不同城市图或不同区域划分尺度时，保持图神经网络节点编码层、消息传递层和边得分层的共享参数主体不变，仅依据新城市图重新计算节点特征、边特征、邻接关系、最短路径成本和需求场景统计量，并通过少量新场景样本完成微调。")
    add_text_paragraph(doc, "由此，本发明方法能够在保持原有训练知识的基础上快速适配新城市、新园区或新区扩容场景，降低大规模重新训练的成本。")
    add_text_paragraph(doc, "通过上述迁移机制，本发明尤其适用于多城市平台化运营主体、分期开放运营区域以及需要快速验证新调度策略的试点业务。")
    add_text_paragraph(doc, "当区域划分策略从粗粒度行政区切换至细粒度交通分析小区时，仍可在共享参数主体不变的前提下复用既有训练知识，从而提升模型在新分区体系下的部署效率。")

    doc.save(CLAIMS_OUT)
    set_math_font(CLAIMS_OUT)
    return doc_text_length(doc)


def main() -> None:
    spec_len = build_spec()
    claims_len = build_claims()
    print(f"spec_len={spec_len}")
    print(f"claims_len={claims_len}")


if __name__ == "__main__":
    main()
