---
name: ieee-paper-figures
description: Draw and revise figures for IEEE-style academic papers (journal or conference, IEEEtran) — matplotlib result plots in IEEE transactions style and TikZ framework/overview diagrams — with consistency checks against the manuscript text. Use when the user asks to draw, redraw, restyle, or check paper figures (结果图、框架图、方法框架图、论文绘图、按参考图风格重画、图文是否一致), especially for transportation, power/energy, EV charging, or fleet-dispatch papers.
---

# IEEE 论文绘图

本 skill 总结了一次完整论文绘图的经验（EVDemand-BAGF，IEEE ISGT Asia 2026），包含以下内容：
- 参考论文的结果图、表格和框架图截图；
- 可复用的 matplotlib 样式模块和 TikZ 框架图模板；
- 一套完整的实际例子。

## 0. 开始之前：先看参考图

动手前先用 Read 查看相关参考图，模仿它们的版式，不要凭印象画。

| 要画什么 | 先看 |
|---|---|
| 曲线、柱状、箱线等结果图 | `references/result_style/1.jpeg`、`2.jpeg`、`3.jpeg`，以及 `references/result_examples/INDEX.md` 里列出的页面 |
| 表格排版 | `references/result_examples/*_p13.png`、`langts_p07.png`、`worldmodel_p05.png` 等（见 INDEX） |
| 方法框架图、总览图 | `references/framework_examples/*.png`，首选 `pinn_rebalancing_fig2_overall_framework.png` |
| 本 skill 的成品示例 | `references/evdemand_example/`，包括 Fig. 1 源码和各张结果图 |

需要更多页面时，原文 PDF 在 `references/papers/`，可用 `pdftoppm -r 150 -f P -l P -png` 渲染指定页。

## 1. 工作流程

1. **读正文**：找出每张图要支撑的论点、正文引用了图中哪些数字，以及正文的符号定义。
2. **看参考图**（见第 0 节）。
3. **写成脚本**：结果图用 `assets/ieee_style.py`，框架图从 `assets/framework_template.tex` 改起。数据一律从结果文件读，不手抄数字。
4. **渲染检查**：生成 PNG 后用 Read 查看；局部细节用 `pdftoppm -r 300 -x X -y Y -W W -H H` 只渲染一块区域放大看。
5. **放进论文后检查**：编译论文，确认页数、图号和引用顺序、有无未定义引用，再看图在页面上的实际大小。
6. **对照正文**：图中每个数字、符号、图注描述都要和正文一致（见第 5 节清单）。

## 2. 结果图规范（matplotlib）

```python
import sys; sys.path.insert(0, "~/.claude/skills/ieee-paper-figures/assets")  # 先展开成绝对路径
from ieee_style import apply_style, save, subcaptions, SERIES, PALETTE, SINGLE_COL, DOUBLE_COL
apply_style()
```

- **字体**：用 Liberation Serif（和 Times New Roman 字宽相同），数学符号用 STIX，并设置 `pdf.fonttype=42`。**不要用 Nimbus Roman**：它是 OTF 字体，嵌入后会出现字体类型不匹配，PDF eXpress 可能报错。
- **坐标轴**：四周全框，刻度朝内，灰色虚线网格，图例为黑色细边框、直角。
- **系列区分**：每个系列同时用颜色、标记形状、斜线填充三种方式区分（`SERIES`），黑白打印也能看清。主方法用蓝色，基线用黑、绿、品红。
- **尺寸**：按版面设置 `figsize`，单栏 3.45 in，双栏 7.0 in，字号 7–8 pt，之后不要在 LaTeX 里再大幅缩放。
- **子图标号**：(a)(b)(c) 放在各子图正下方并对齐高度，用 `subcaptions()`。
- **均值和标准差**：多个 seed 的结果画均值加误差棒，基线画单条线；用虚线竖线标出主实验设置。
- **时间轴**：模拟里"第 t 个区间结束后"的状态要画在 t+1 处，第一个点画初始状态；区间型的量（行驶、放电）画在 [t, t+1] 上。错位 1 小时会让正文写的时刻对不上。
- **代表性样本要用客观规则选**，例如"相对基线提升为中位数的窗口"加"结果最接近 seed 均值的那个 seed"，并把规则写进正文或图注。

## 3. 框架图规范（TikZ）

### 3.1 布局（参照 `pinn_rebalancing_fig2_overall_framework.png`）
- **分区**：用彩色虚线圆角分区划分功能，例如：
  - 环境/系统：红；
  - 方法/策略：蓝；
  - 训练：绿。
- **卡片**：每个模块一张白色卡片；方法区的模块按数据流加圆形编号（`badge`）。
- **箭头**：一律用平尾实心三角 `Triangle`。实线表示训练和评估共用的闭环；绿色虚线表示仅训练使用，底部要有图例说明。
- **画面均匀**：卡片顶部和底部对齐，分区之间间距一致。

### 3.2 内容
- **以图形为主，公式为辅**。每个模块一个示意图（地图缩略图、柱状图、水箱、带电量条的车辆、特征矩阵、图网络、热力图、匹配连线），再配 1–2 条关键公式。不要满框文字，也不要只有图标。
- **只画理论框架**，不出现代码和工程细节，例如：
  - 网络层数、MLP、池化方式；
  - replay buffer、Huber 损失、目标值 clip；
  - 具体 ID、数据源名称、实验配置。
- **符号和正文逐一核对**，包括下标、时间索引 $(t)$、求和上下限、函数参数、系数名，不能自造新符号。
- **字体与正文一致**：正文字体用 `\renewcommand{\rmdefault}{ptm}`，数学字体保持 Computer Modern。不要用 newtxmath，否则图里的公式字母会和正文不一样。

### 3.3 防遮挡
- 两张卡片间距至少约 0.4 cm，否则箭头只露出尖头，看不到箭杆。
- 节点的 `inner sep` 会把框撑大，上下相邻的框容易重叠：减小 `inner sep` 或加大间距。
- 分区标题和角上的编号圆点可能重叠：在分区顶部多留空间。
- 标签放在图标旁边或下方，不压线；长公式拆成多行。
- 跨分区的回路（如参数更新）要绕到所有分区外侧走。

### 3.4 TikZ 常见坑
| 报错或现象 | 原因 | 解决 |
|---|---|---|
| `The key '/tikz/cap' requires a value` | 自定义样式名和 TikZ 内置键重名 | 改个名字，例如 `lbl` |
| `No shape named 'm0' is known` | 节点名里有小数点（`m0.5`），`.` 被当作锚点分隔符 | 节点名只用字母和整数 |
| `Unknown operator 'a' or 'an'` | 用了 `below left=0pt and -2pt` 写法，但没加载 positioning 库 | 改用 `anchor=`，或加载 positioning 库 |
| 改了源码，图却没变 | 编译失败，旧 PDF 还在 | 编译前先 `rm -f x.pdf`，确认生成成功后再渲染预览 |
| `\begin{scope}[xshift=…]` 之后坐标对不上 | scope 内部的坐标会整体平移 | 跨 scope 连线时，scope 外的坐标要手动加上平移量 |

## 4. 正文配图写作

- **每张图对应一个论点**，并在正文首次引用时说明这张图证明了什么。不支撑核心论点的图（如训练曲线）放进补充材料。
- **图号和首次引用顺序一致**：LaTeX 按 figure 在源码中出现的顺序编号，顺序不对就挪动源码位置。在结论前加 `\usepackage{placeins}` 和 `\FloatBarrier`，防止图漂到结论之后。
- **只写支撑贡献的结论，少用保守表述**（may、includes zero、crosses zero、indicate）。图上能看出的不利现象，只在和用户讨论时说明。
- **加图前先确认会议或期刊的页数限制。**

## 5. 提交前检查清单

- [ ] 图中数字由脚本从结果文件生成，并和正文、表格逐一核对（可写脚本批量复算）
- [ ] `pdffonts` 只有 TrueType 或 Type 1 字体，`pdftotext x.pdf /dev/null` 没有输出警告
- [ ] 图中符号、公式和正文完全一致
- [ ] 渲染局部放大图检查过，没有文字、箭头、框互相遮挡，排版均匀
- [ ] 图号和首次引用顺序一致，没有图漂到结论之后
- [ ] 图注和图内容一致（删改图中元素后要同步修改图注）
- [ ] 论文重新编译：没有未定义引用，页数符合要求；用户要求冻结的章节（如老师改过的引言）一字未动

## 6. 目录

```
SKILL.md
assets/
  ieee_style.py                  matplotlib IEEE 样式、save()（含字体检查）、subcaptions()
  framework_template.tex         三分区框架图 TikZ 模板（已避开第 3.4 节的坑）
  framework_template_preview.png 模板渲染效果
references/
  result_style/                  结果图风格参考图（1–3.jpeg）
  result_examples/               4 篇参考论文的结果图和表格整页截图 + INDEX.md
  framework_examples/            4 篇参考论文的框架图裁剪
  papers/                        4 篇参考论文原文 PDF
  evdemand_example/              实际例子：Fig. 1 TikZ 源码与渲染图、结果图脚本与成品、project_notes.md
```
