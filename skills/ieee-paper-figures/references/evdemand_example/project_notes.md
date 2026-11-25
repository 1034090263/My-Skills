# 论文绘图经验总结

本文总结 EVDemand-BAGF 论文（IEEE ISGT Asia 2026）绘图过程中的做法和踩过的坑，供后续改图或画新图时参考。

## 1. 文件与命令

| 内容 | 位置 |
|---|---|
| 结果图脚本（Fig. 3–7 及训练曲线） | `experiments/generate_ieee_style_figures.py` |
| 框架图源码（Fig. 1，TikZ） | `paper/ieee_isgt_asia_2026/figures/framework_src/fig_framework.tex` |
| 结果数据 | `outputs/formal_causal/*.json` |
| 逐小时轨迹（Fig. 3、Fig. 4 用） | `outputs/formal_causal/trace_main_hourly.json` |
| 图片输出 | `paper/ieee_isgt_asia_2026/figures/*_ieee.pdf`、`fig_framework.pdf` |

```bash
conda activate evdemand-graphplanner
cd ~/桌面/EVDemand-BAGF-migration-workspace

# 结果图
python experiments/generate_ieee_style_figures.py

# 框架图：先删旧 PDF，编译成功后再复制
cd paper/ieee_isgt_asia_2026/figures/framework_src
rm -f fig_framework.pdf && tectonic fig_framework.tex && cp fig_framework.pdf ../fig_framework.pdf

# 论文
cd ../.. && tectonic main.tex
```

逐小时轨迹需要用评估脚本的 `--trace-out` 参数重新生成。只加这个参数不改变模拟结果，重跑得到的数字和论文 Table II 完全一致。

## 2. 结果图风格（参照 IEEE 期刊图）

参考论文见 `paper/写作绘图参考/`。

- **字体**：衬线体，与正文 Times 一致。matplotlib 使用 `Liberation Serif`，它和 Times New Roman 的字形、字宽相同；数学符号使用 `mathtext.fontset = "stix"`。
- **坐标轴**：四周全框，刻度朝内（`xtick.top`、`ytick.right` 都打开），使用灰色虚线网格。
- **颜色和标记**：饱和的蓝、红、绿、品红。每条线同时用颜色和标记形状区分，黑白打印也能分辨。柱状图和箱线图用白底加彩色斜线填充。
- **图例**：黑色细边框，直角。
- **子图标号**：(a)(b)(c) 放在子图正下方，各子图的标号对齐在同一高度。
- **尺寸**：按最终版面设置 `figsize`，单栏宽 3.45 in，双栏宽 7.0 in，正文字号 7–8 pt。之后不要再在 LaTeX 里大幅缩放图片。

```python
mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "xtick.direction": "in", "ytick.direction": "in",
    "xtick.top": True, "ytick.right": True,
    "axes.grid": True, "grid.linestyle": (0, (3, 3)),
    "legend.fancybox": False, "legend.edgecolor": "black",
    "pdf.fonttype": 42, "ps.fonttype": 42,
})
```

## 3. 字体嵌入

- **不要用 Nimbus Roman**：它是 OTF/CFF 字体，嵌入 PDF 后会报 "Mismatch between font type and embedded font file"，提交 IEEE PDF eXpress 时可能出问题。要用 TrueType 字体，并设置 `pdf.fonttype = 42`。
- **TikZ 框架图要和正文用同一套字体**：正文字体用 `\renewcommand{\rmdefault}{ptm}`，数学字体用 Computer Modern。图里的公式字母要和正文公式长得一样，不能用 `newtxmath` 这类会改变数学字体的宏包。
- **检查方法**：`pdffonts xxx.pdf` 查看嵌入的字体；`pdftotext xxx.pdf /dev/null` 没有输出警告，才说明字体正常。

## 4. 数据与正文必须一致

- **从结果文件读数据，不手抄数字。** 图和正文用的应该是同一份 JSON。
- **改图后复算正文里的数字。** 本次写了一个脚本，从原始结果复算摘要、正文、表 I–VI 和图中的 160 多个数字，逐一和论文比对，发现并改正了几处不一致。
- **代表性样本要用客观规则选**：选择相对 RHC 提升排在中位数的测试窗口，再选结果最接近 5 个 seed 均值的那个 seed，并在正文写明这条规则，避免被认为是挑了最好的样本。
- **时间轴的含义要对**：模拟记录的是"第 t 个区间结束后"的状态，应画在 t+1 处，第一个点是初始状态；区间型的量（行驶、放电）画在 [t, t+1] 上。本次一开始整体错位了 1 小时，导致正文写的"10:00 清除"实际应为 11:00。
- **核对机制性表述**：例如行驶时间按小时向上取整，所以 4 倍以内的行驶时间倍数几乎不影响结果。写这类解释之前，先查代码和数据确认。

## 5. 图号与版面

- **LaTeX 按 figure 在源码中出现的顺序编号。** 要保证正文第一次引用的顺序和图号一致（Fig. 1 → 2 → … → 7），否则需要挪动 figure 在源码中的位置。
- **在结论前加 `\FloatBarrier`**（需要 `placeins` 宏包），防止图漂到结论或参考文献之后。
- **加图前先确认页数限制。** 不直接支撑核心论点的图（例如训练曲线）留给补充材料或回复审稿意见时用。

## 6. 框架图（Fig. 1）经验

### 6.1 布局

- **分区**：参照 PINN 车队再平衡那篇论文的分区方式，用三个彩色虚线圆角分区：
  - (a) 闭环环境，红色；
  - (b) 策略，蓝色；
  - (c) 训练，绿色。
- **卡片和编号**：每个模块一张白色卡片，策略区的模块按数据流用编号 ①–⑥ 标注。
- **两种箭头**：实线表示训练和评估都在用的在线闭环；绿色虚线表示仅训练时使用（权重更新），并在图底部加图例说明。
- **画面均匀**：卡片顶部和底部尽量对齐，各分区之间留出相同的间距。

### 6.2 内容

- **以图形为主，公式为辅**，不要满框都是文字，也不要只有图标。每个模块配一个示意图（地图、柱状图、水箱、车辆电量条、特征矩阵、图网络、热力图、车辆匹配连线），再加 1–2 条关键公式。
- **只画理论框架**，不出现代码和工程细节，例如：
  - 网络层数、MLP、池化方式；
  - replay buffer、Huber 损失、目标值 clip；
  - 具体 TAZ 编号、数据源名称、实验配置（如 N=12）。
- **符号必须和正文逐一核对。** 本次改过的地方：
  - 行驶时段应写成 $\max\{1,\lceil\tau_{ij}/\Delta t\rceil\}$，原来漏了外层的 max；
  - 正文中带 $(t)$ 的变量，图里也要带 $(t)$；
  - 公式参数和求和上下限要写全；
  - 距离惩罚系数要用正文的 $\lambda_{\mathrm{dec}}$。
- **图注、正文和图三者描述一致**：图里删掉数据源名后，图注也要相应修改。

### 6.3 防遮挡、防拥挤

- **箭头要露出箭杆**：两张卡片之间间距至少约 0.4 cm，否则只能看到箭头尖。
- **框的实际高度大于设定的间距**：节点的 `inner sep` 会把框撑大，上下两个框容易叠在一起。把 `inner sep` 调小，或者加大间距。
- **分区标题和角上的编号圆点可能重叠**：在分区顶部多留一点空间。
- **标签放在图标旁边或下方**，不要压在线上。长公式拆成多行，并用 `anchor=west` 对齐。
- **跨分区的回路（如 update $\theta$）绕到所有分区外侧走**，不要穿过卡片和文字。
- **每次修改后渲染局部放大图检查**：`pdftoppm -r 300 -x … -y … -W … -H …` 可以只渲染某一块区域。

### 6.4 TikZ 常见坑

| 现象 | 原因 | 解决 |
|---|---|---|
| `The key '/tikz/cap' requires a value` | 自定义样式名和 TikZ 内置的键重名 | 改成 `lbl` 之类不冲突的名字 |
| `No shape named 'm0' is known` | 节点名里有小数点（如 `m0.5`），`.` 会被当作锚点分隔符 | 节点名只用字母和整数 |
| `Unknown operator 'a' or 'an'` | 使用了 `below left=0pt and -2pt` 写法，但没有加载 positioning 库 | 改用 `anchor=…`，或加载 positioning 库 |
| 改了源码，预览图却没变 | 编译失败了，旧 PDF 还在 | 每次先删除旧 PDF，编译成功后才渲染和复制 |
| 箭头不是平尾 | 默认箭头样式 | 设置 `>={Triangle[length=4.2pt, width=3.6pt]}` |

## 7. 正文配图的写作原则

- **只写支撑论文贡献的内容。** 图上能看出的不利现象（例如某时段基线更好、电量耗尽），只在讨论时说明，不写进正文。
- **少用保守表述**，例如 "may differ""includes zero""crosses zero""indicate"；能用 "show""confirms" 的地方就直接写。
- **每张图要对应一个论点。** 本次新增的图对应关系如下：

| 图 | 对应论点 |
|---|---|
| 积压与车队电量曲线 | 引言贡献 (i)：时间积分积压能区分清除时间不同的策略 |
| 车辆调度图 | 车辆到达后才服务的延迟机制 |
| 参数敏感性 | 可用电量越多，相对 RHC 的优势越大 |
| 鲁棒性汇总 | 30 组参数设置和留出热点下的稳健性 |
| 服务–行驶权衡 | 每公里缓解的积压最多 |

## 8. 提交前检查清单

- [ ] 图中数字由脚本从结果文件生成，并和正文、表格一致
- [ ] `pdffonts` 只有 TrueType 或 Type 1 字体，`pdftotext` 没有字体警告
- [ ] 图中符号和正文公式逐一一致
- [ ] 没有文字、箭头、框互相遮挡（渲染局部放大图检查过）
- [ ] 图号和正文首次引用顺序一致，没有图漂到结论之后
- [ ] 图注描述和图内容一致
- [ ] 重新编译论文：没有未定义引用，页数符合要求，引言未被改动
