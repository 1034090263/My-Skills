# 《道奇战马：最后的美式咆哮》AI 视频分镜与 MiniMax H3 提示词｜2×2 四格故事板实验版

> 成片定位：汽车历史纪录短片｜半写实二维汽车插画动画｜16:9｜约 4 分 15 秒｜30 镜｜单镜 6–10 秒  
> 车辆与关键帧参考：每镜的 `<Picture 1>` = 该镜对应的一张 4K、16:9、2×2 四格故事板；四格图在生图阶段吸收相应车型、完整场景和统一卡通画风，视频阶段不再额外上传车型图。  
> 声音工作流：H3 不上传或引用任何参考音频，不生成旁白、对白、歌声或其他人声；每镜只生成突出的画内环境声、发动机声、传动与其他机械声。中文旁白文案完整保留在本文，成片阶段另行录制并后期混音。  
> 重要说明：本文沿用用户口播中的称呼“战马”，车型历史所指为 **Dodge Charger（道奇 Charger）**。建议成片字幕首次出现时写“道奇 Charger（战马）”，以避免与 Dodge Challenger 混淆。
> **本版实验方法**：每镜参考图是同一动作的四个时间锚点，不是成片分屏。MiniMax H3 必须按左上A→右上B→左下C→右下D生成一个全屏连续镜头。生图时首张四格图不使用参考；从第二张起直接上传上一张完整四格图，生图模型自行读取其右下D，让新图左上A准确承接，用户无需裁剪。


## 一、统一生成规范

- 视觉风格：完整继承本镜 `<Picture 1>` 已经形成的二维汽车插画与渲染方式，包括实际细节程度、轮廓、明暗层次、材质、雨水或环境反光和电影感灯光；不同章节使用明确的主色、辅色和冷暖对比，但不得刻意压平、简化、照片化或改成另一种画风。“赛璐璐”只在参考图确实呈现块面式明暗时作为描述词，不再作为全片强制风格。
- 本实验版画风继承：以实际生成并采用的 `BOARD-01` 为全片画风基准。如果第一张呈现半写实二维数字汽车插画、细腻雨滴反光和电影感灯光，后续四格图与视频都原样延续，不刻意改成更扁平、更写实或其他动画风格。
- 车辆一致性：现代四门战马使用 `<Subject 1>`；不要生成错误车门数、额外车轮、融化车身、漂移的车标、变形轮毂或无法解释的车身结构。
- 历史车型：按年代改变车身，不强行套用现代参考图；保留长车头、宽车身、低重心、后驱肌肉车气质。
- 人物：以环境叙事为主，人物不抢主体；驾驶员、警察、街头青年均使用有时代特征但无明确真人身份的原创形象。
- 字幕：建议后期统一添加，不让生成模型直接绘制长段中文；画面内只保留必要的年份数字。
- 后期配音：本文继续保留完整旁白及逐镜分配，建议以约 3.8–4.2 个汉字/秒另行录制；H3 先生成无任何人声的纯画内原声，剪辑阶段再叠加旁白，每镜预留约 0.5–1 秒让发动机、换挡、轮胎或环境声独立出现。
- H3 声音限制：视频生成阶段不使用参考音频，不生成旁白、对白、歌声、呼喊、广播或可辨识人群声，也不生成任何背景音乐、旋律性铺底或非叙事节拍。H3 音轨只包含画面中实际存在且与动作同步的环境声、发动机、进排气、传动、轮胎、悬挂、制动、电驱和其他机械声；这些声源必须明显、具体、靠前。所有 H3 提示词的 `non_diegetic_music` 必须为 `N/A`。
- 剪辑：主体运动方向尽量保持左入右出；跨年代使用轮毂旋转匹配剪辑、车灯闪白或尾灯红光擦镜。
- 动感与机械感优先：多数镜头让汽车运动或机械状态变化占约65–80%；人物反应、展览、文件、排队与家庭情节尽量压缩到1–2秒，并由点火、传动、悬挂、转向、制动、燃油或电驱动作承担主要叙事。避免连续两个平淡说明镜头，也避免把所有动感都做成烧胎。
- H3 用法：每一镜独立生成，只上传本镜对应的 `BOARD-NN` 完整四格故事板并指定为 `<Picture 1>`；H3 不再接收独立车型图、上一镜图片、裁剪单格或任何参考音频。提示词会明确写出真实车型名称，但车身比例、车色、轮毂、灯组、附加装备、环境、构图和画风均严格以本镜 `<Picture 1>` 中已经画出的内容为准。
- **全片强制参考前缀**：每个英文 H3 提示词都必须同时声明：`<Picture 1>` 是本镜唯一视觉输入；四格仅是 A→B→C→D 的顺序时间锚点，绝不是成片构图；成片只能输出一个全屏连续镜头；车型名称用于确认身份，具体外观以图中车辆为唯一依据；完整保留图中当前半写实二维插画的实际渲染方式，不强制套用赛璐璐、照片写实或其他画风。
- **第0帧强制单画面**：每段 H3 视频从第0帧开始就必须是A格场景内容铺满16:9画面，四格故事板本体从头到尾完全不可见。禁止先闪现四宫格、联系表或拼贴，再放大A格；禁止从四格缩放、裁切、拆格、擦除边框、淡化分隔线或溶解进入单画面。

### 全片环境色彩脚本

画风统一指的是图中实际的线条、明暗、材质、反光、机械准确性和二维插画质感统一，并不意味着全片使用同一种灰色滤镜。场景根据年代使用以下色彩变化：

| 镜头 | 环境主色 | 色彩表现 |
|---|---|---|
| 01–04 | 深海军蓝、警灯红蓝、烟雾白、车灯暖黄 | 冷色夜景配高纯度警灯与尾灯，建立现代猛兽感 |
| 05–10 | 霓虹红、餐厅青绿、钨丝暖黄、古铜车漆 | 六十年代夜生活鲜艳热烈，酒店段落使用金色与奶油色 |
| 11–14 | 黑色车身、酒红、暗紫、仓库琥珀光 | 第二代更危险、更有犯罪电影气质，但阴影内仍保留彩色反光 |
| 15–18 | HEMI Orange、赛道天蓝、报纸米黄、B5 金属蓝 | 从橙色赛道高峰逐渐过渡到石油危机的米黄与棕色，再落到豪华蓝 |
| 19–20 | 80 年代电光蓝、洋红、青色灯管，随后转为褐色尘埃 | 先用鲜明霓虹表现时代错位，再让饱和度随名字沉寂而降低 |
| 21–24 | TorRed 鲜红、晨光金色、公路蓝天、警车黑白 | 复活段重新提高饱和度，红车成为画面视觉中心 |
| 25–27 | F8 深金属绿、停车楼青色、尾灯红、测功机橙火 | 现代燃油巅峰采用深绿与红橙互补，不再使用单一灰色车身 |
| 28–30 | Peel Out 明橙、电弧蓝、夕阳金红、沙漠紫 | 电动时代以橙蓝对比进入，结尾将历代代表色作为半透明剪影共同汇聚 |

禁止在全片叠加统一灰色、灰蓝色或黑白滤镜。即使是雨夜、仓库和衰退段落，也必须在车灯、霓虹、反光、服装或环境物件中保留可辨识色彩。

## 二、配套逐镜生图提示词文件

所有 2×2 四格故事板提示词已独立整理到 [dodge_charger_2x2_storyboard_prompts.md](dodge_charger_2x2_storyboard_prompts.md)。该文件按 `BOARD-01` 至 `BOARD-30` 与本文件镜头一一对应；每镜只上传对应的一张 4K 四格图作为 `<Picture 1>`。`BOARD-01`纯文生图；`BOARD-02`起直接上传上一张完整四格图，模型只读取其右下D作为本张A的连续入口。

## 三、新版旁白与分镜总览

> 配音方式改为“连续配音段”：一个完整段落可以覆盖多个镜头，镜头切换处不强制停顿或重新吸气。逐镜 `**旁白**` 字段是画面对位提示，不要求单独导出30条音频。镜头05和06设置了有意的机械原声留白；其余段落可用J-cut或L-cut跨越边界。

### 3.1 完整旁白母稿

以下完整保留用户提供的新版文案，清理了末尾转义符和HTML空格。实际录音优先使用3.2的分段方式；S09为适配现有结尾时长而制作了精简执行稿，母稿仍保留在这里，后期若增加尾镜可恢复完整版。

有些名字，生来就不是为了安静。

当轮胎撕开地面，当红色尾灯刺穿夜色，Charger用一场毫不收敛的咆哮，宣告自己仍在这里。

时间回到1966年。冲压机落下，焊点划过钢铁，第一代Charger带着修长车头与巨大快背驶出工厂。它既有西装般的体面，也藏着426 HEMI最原始的力量——活塞起落，气门开合，燃油在气缸中爆燃，每一次点火，都是机械在呼吸。

1968年，真正的传奇登场。隐藏式大灯、可乐瓶腰线、宽阔后肩——它低伏在黑暗中，像一张天生危险的脸。没有电子系统替你纠错，方向盘的每一次反打、轮胎的每一次滑移，都必须由驾驶者亲手掌控。危险，却让人上瘾。

1971年，第三代Charger以鲨鱼般的前脸冲上赛道。但狂欢的背后，法规收紧、保险上涨、油价攀升。石油危机让大排量时代被迫松开油门。到了1975年，它变得更宽大、更柔软；进入八十年代，甚至化作一辆紧凑的前驱掀背车。那个曾震动街道的名字，逐渐失去了熟悉的机械心跳，最终沉默了整整二十年。

直到2006年——两盏车灯在黑暗车库中同时亮起。

V8重新点火，Charger以四门轿车的姿态归来。有人质疑它不再纯粹，可四扇车门合拢的声音，也意味着热血终于能够装下生活：它可以冲出车库，也可以安稳地载着家人驶向远方。

随后，地狱猫挣脱锁链。机械增压器疯狂吞入空气，后悬下沉，宽胎咬住地面，近八百匹马力在直线上彻底释放。那是内燃机时代最后、也是最狂妄的一声怒吼。

可时代从不会停下。

2024年，火焰冷却成蓝色电弧。接触器闭合，逆变器送出电流，电机在瞬间释放扭矩。没有活塞的起伏，没有排气的脉冲，但那台明橙色Daytona依旧向前——穿过1966的快背、1968的腰线、1971的鲨鱼脸，也穿过半个多世纪的荣耀与争议。

旧日的轮廓在风中破碎，化作光带、尘埃与渐远的回声；新的Charger没有停下，也没有变成任何一代的复制品。

因为真正被传承的，从来不是某一种发动机。

而是无论世界如何改变，都要踩下踏板、冲向地平线的那股力量。

轰鸣或许终会远去——但它留下的影子，永远跑在时代前面。

### 3.2 连续配音段落分配

| 配音段 | 覆盖镜头 | 画面时长 | 连续配音文本 | 录音与剪辑方式 |
|---|---:|---:|---|---|
| S01 | 01–03 | 25秒 | 有些名字，生来就不是为了安静。当轮胎撕开地面，当红色尾灯刺穿夜色，Charger用一场毫不收敛的咆哮，宣告自己仍在这里。 | 三镜一气呵成；01短停顿，02开始加速，03落重音“仍在这里”。 |
| S02 | 04–07 | 34秒 | 时间回到1966年。冲压机落下，焊点划过钢铁，第一代Charger带着修长车头与巨大快背驶出工厂。 | 04只说时间句；05–06让车辆原声充分出现；“冲压机落下”从06尾部J-cut进入07。 |
| S03 | 08–10 | 25秒 | 它既有西装般的体面，也藏着426 HEMI最原始的力量——活塞起落，气门开合，燃油在气缸中爆燃；每一次点火，都是机械在呼吸。 | 08体面、09力量、10机械呼吸；破折号后提高力度。 |
| S04 | 11–14 | 32秒 | 1968年，真正的传奇登场。隐藏式大灯、可乐瓶腰线、宽阔后肩——它低伏在黑暗中，像一张天生危险的脸。没有电子系统替你纠错，方向盘的每一次反打、轮胎的每一次滑移，都必须由驾驶者亲手掌控。危险，却让人上瘾。 | 11–12压低声线塑造危险感；13–14逐步加速，“上瘾”后留短停顿。 |
| S05 | 15–20 | 50秒 | 1971年，第三代Charger以鲨鱼般的前脸冲上赛道。但狂欢的背后，法规收紧、保险上涨、油价攀升。石油危机让大排量时代被迫松开油门。到了1975年，它变得更宽大、更柔软；进入八十年代，甚至化作一辆紧凑的前驱掀背车。那个曾震动街道的名字，逐渐失去了熟悉的机械心跳，最终沉默了整整二十年。 | 前快后慢；从16开始逐渐收紧语气，20的“二十年”压低并让车库余响接管。 |
| S06 | 21 | 9秒 | 直到2006年——两盏车灯在黑暗车库中同时亮起。 | “直到2006年”后短停，双灯亮起时落句，随后让V8点火独立发声。 |
| S07 | 22–24 | 23秒 | V8重新点火，Charger以四门轿车的姿态归来。有人质疑它不再纯粹，可四扇车门合拢的声音，也意味着热血终于能够装下生活：它可以冲出车库，也可以安稳地载着家人驶向远方。 | 22提出争议，23完成转折；最后一句可延续到24开头，随后留出警车与制动原声。 |
| S08 | 25–27 | 26秒 | 随后，地狱猫挣脱锁链。机械增压器疯狂吞入空气，后悬下沉，宽胎咬住地面，近八百匹马力在直线上彻底释放。那是内燃机时代最后、也是最狂妄的一声怒吼。可时代从不会停下。 | 随增压器和弹射逐渐加速；“怒吼”后骤停半拍，再平静说出时代转折。 |
| S09 | 28–30 | 30秒 | 2024年，火焰冷却成蓝色电弧，电机瞬间释放扭矩。没有活塞与排气，明橙色Daytona仍穿过半个世纪的荣耀与争议。旧日轮廓碎成光带与尘埃，它却没有停下。真正传承的不是发动机，而是冲向地平线的力量。轰鸣终会远去，但它的影子永远跑在时代前面。 | 结尾执行稿；约3.8–4.0字/秒连续录制。28冷静、29逐渐开阔、30在“冲向地平线”后抬升，最后一句放慢收束。 |

### 3.3 逐镜配音定位

| 镜号 | 时长 | 时间码 | 配音段 | 本镜语句或处理 |
|---:|---:|---:|---:|---|
| 01 | 9s | 00:00–00:09 | S01 | 有些名字，生来就不是为了安静。 |
| 02 | 8s | 00:09–00:17 | S01 | 当轮胎撕开地面，当红色尾灯刺穿夜色， |
| 03 | 9s | 00:17–00:26 | S01 | Charger用一场毫不收敛的咆哮，宣告自己仍在这里。 |
| 04 | 10s | 00:26–00:36 | S02 | 时间回到1966年。随后保留历代机械声。 |
| 05 | 8s | 00:36–00:44 | S02 | 不另起句，保留街道、进气、风扇与排气原声。 |
| 06 | 7s | 00:44–00:51 | S02 | 前段原声留白；尾部J-cut进入“冲压机落下”。 |
| 07 | 9s | 00:51–01:00 | S02 | 冲压机落下……第一代Charger驶出工厂。 |
| 08 | 8s | 01:00–01:08 | S03 | 它既有西装般的体面， |
| 09 | 8s | 01:08–01:16 | S03 | 也藏着426 HEMI最原始的力量—— |
| 10 | 9s | 01:16–01:25 | S03 | 活塞、气门、爆燃；每一次点火，都是机械在呼吸。 |
| 11 | 9s | 01:25–01:34 | S04 | 1968年，真正的传奇登场。 |
| 12 | 8s | 01:34–01:42 | S04 | 隐藏式大灯、可乐瓶腰线、宽阔后肩……危险的脸。 |
| 13 | 8s | 01:42–01:50 | S04 | 没有电子系统替你纠错，方向盘的每一次反打、 |
| 14 | 7s | 01:50–01:57 | S04 | 轮胎的每一次滑移……危险，却让人上瘾。 |
| 15 | 8s | 01:57–02:05 | S05 | 1971年，第三代Charger以鲨鱼般的前脸冲上赛道。 |
| 16 | 8s | 02:05–02:13 | S05 | 法规收紧、保险上涨、油价攀升。 |
| 17 | 9s | 02:13–02:22 | S05 | 石油危机让大排量时代被迫松开油门。 |
| 18 | 8s | 02:22–02:30 | S05 | 到了1975年，它变得更宽大、更柔软。 |
| 19 | 10s | 02:30–02:40 | S05 | 八十年代，它化作紧凑的前驱掀背车。 |
| 20 | 7s | 02:40–02:47 | S05 | 熟悉的机械心跳消失，最终沉默整整二十年。 |
| 21 | 9s | 02:47–02:56 | S06 | 直到2006年——两盏车灯在黑暗车库中同时亮起。 |
| 22 | 6s | 02:56–03:02 | S07 | V8重新点火；四门姿态归来，也带来“不纯粹”的质疑。 |
| 23 | 9s | 03:02–03:11 | S07 | 四扇门合拢，热血终于能够装下生活。 |
| 24 | 8s | 03:11–03:19 | S07 | “载着家人驶向远方”在开头收尾，随后只留画内原声。 |
| 25 | 9s | 03:19–03:28 | S08 | 地狱猫挣脱锁链，机械增压器疯狂吞入空气。 |
| 26 | 9s | 03:28–03:37 | S08 | 后悬下沉、宽胎咬地，近八百匹马力彻底释放。 |
| 27 | 8s | 03:37–03:45 | S08 | 内燃机时代最后、最狂妄的怒吼；时代从不会停下。 |
| 28 | 10s | 03:45–03:55 | S09 | 蓝色电弧、电机扭矩；没有活塞与排气。 |
| 29 | 10s | 03:55–04:05 | S09 | 明橙色Daytona穿过荣耀与争议，旧日轮廓碎成光带。 |
| 30 | 10s | 04:05–04:15 | S09 | 传承的是冲向地平线的力量；影子永远跑在时代前面。 |
## 四、跨镜连续性设计

### 4.1 连续生成原则

- 30 段视频在叙事上是一条连续时间线，不按 30 条互不相关的广告片处理。每段最后 0.5–1 秒必须留下明确的视觉状态，下一段前 0.5–1 秒从这个状态继续或完成匹配剪辑。
- 四格图生成流程：`BOARD-01`不上传任何参考图，直接纯文生图。生成`BOARD-02`时，直接上传完整的`BOARD-01`作为唯一生图参考，不做裁剪；模型先识别2×2布局，只读取右下25%的D格来锁定新图左上A的主体位置、车型、车色、镜头轴线、地平线、运动方向和光线，上一张A/B/C不得复制为新图内容。之后逐镜重复。视频生成阶段仍只上传当前镜的完整四格图。
- 所有行驶镜头默认车辆从画面左侧向右侧运动；只有明确标注正面逼近、驶向远方或环绕展示时例外。跨镜不得无理由反转行驶方向。
- 后期旁白由同一位解说者连续录制，音色、响度、语速和距离感保持一致。每条旁白虽然单独导出，但剪辑后要像一次连续录音，不在镜头边界额外停顿、重新吸气或改变情绪；该配音不进入 H3 提示词。
- 旁白句末仅在章节转换处留 0.3–0.5 秒停顿；同一因果段落内只留 0.1–0.25 秒。不得为了填满镜头拉长尾字。
- 环境声使用 J-cut 或 L-cut：上一镜的声音可延续至下一镜开头约 0.2–0.5 秒，下一镜的新声音也可提前约 0.2 秒进入。全片没有配乐，声音桥主要由发动机怠速、轮胎滚动、风声、纸张、车库混响和电流声完成。
- 年代切换采用轮毂、车灯、车身轮廓、烟雾、纸张或声音匹配，避免直接硬切到完全无关的构图。历史段落纸张颗粒逐步增强，2006 年复活后再逐步恢复为第一张图确立的半写实二维汽车插画质感。
- 每个 H3 提示词末尾都应补充对应行的 `continuity_out`；下一镜开头补充 `continuity_in`。两者描述必须使用同一个物体位置、运动方向、颜色和光线状态。

### 4.2 逐镜衔接表

| 衔接 | `continuity_out`：上一镜结尾 | `continuity_in`：下一镜开头 | 画面与声音桥 |
|---|---|---|---|
| 01→02 | 红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓 | 白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾 | 警笛不保留；湿路胎噪渐弱，干地轮胎尖叫提前进入 |
| 02→03 | 车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯 | 烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿 | V8 高转降为摄影棚内低沉怠速，保持同一发动机音色 |
| 03→04 | 英雄视角车灯点亮，右前轮开始缓慢旋转 | 镜头切到同一屏幕位置的旋转轮毂，进入历代车型匹配蒙太奇 | 点火声后保持连续轮胎滚动声 |
| 04→05 | 1966 车型驶入暖色复古街道，现代城市完全退场 | 保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅 | 现代电驱声淡出，老式 V8 与街道环境声自然接管 |
| 05→06 | 一辆经典车从青年身后向右驶出画面 | 同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排 | 收音机摇滚不得保留，因为全片无配乐；只延续排气和人群环境声 |
| 06→07 | 两车冲远，红色尾灯缩成两个亮点 | 两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长 | 加速声拉远后变成铅笔划纸声 |
| 07→08 | 1966 车型驶出工厂，阳光从车头右侧扫过 | 同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下 | 工厂混响渐弱，发动机保持同一平稳怠速 |
| 08→09 | 礼宾员打开车门，镜头停在门框内的座舱 | 下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场 | 车门铰链与锁扣声跨切延续，酒店环境声降低 |
| 09→10 | 皮手套握紧挡杆，镀铬反光形成橙色亮点 | 橙色亮点变成发动机剖面中的第一束点火火焰 | 挡杆机械点击紧接气门机构声，不留静音空洞 |
| 10→11 | 后轮白烟被阳光照成横向明亮光带 | 光带在黑暗棚内扫过 1968 车型的可乐瓶腰线 | 1966 V8 拉远，1968 更粗粝的怠速从光带出现前提前进入 |
| 11→12 | 环绕镜头停在 1968 黑色车的低角度前脸 | 保持车辆角度与灯光，只让背景从暗棚变成仓库夜景 | 同一怠速无缝延续，空间混响从棚内变为仓库 |
| 12→13 | 侦探视线落到驾驶席，车窗反射遮满画面 | 反射消失后已位于车内，驾驶员双手处于方向盘同一高度 | 仓库外部怠速转为座舱内低频振动与内饰细响 |
| 13→14 | 驾驶员踩油门，发动机盖抬起，公路弯道进入前窗 | 下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右 | 发动机升转完全连续，切镜时不重启声浪 |
| 14→15 | 漂移烟迹形成一条弧形白线，车辆驶出右侧 | 白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现 | 轮胎尖叫逐渐变为赛道轮胎摩擦和观众远声 |
| 15→16 | 观众席和赛车速度线逐渐冻结成半调网点 | 网点扩展为报纸拼贴，1971 车型仍保持上一镜位置 | 赛车声像被纸张吸收般变闷，纸张翻动与盖章声进入 |
| 16→17 | 油价指针升至红区，圆形表盘占满画面 | 同一个圆形构图变成车内燃油表，指针落向空位 | 盖章声尾音接油泵点击和排队车辆怠速 |
| 17→18 | 排队车主看向前方，镜头沿车队向右移动 | 横移运动不停，车队车身逐渐变为左右分屏的两代 Charger | 多车怠速分离为左侧有力排气与右侧沉闷排气 |
| 18→19 | 右侧 1975 车型停在酒店展台般的灯光下 | 酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报 | 车门关闭声接展台电机与相机快门声 |
| 19→20 | 车迷放下相机，最后一次快门闪光把画面照白 | 白光下降成车库门下的一条光缝，车库随即关闭 | 快门回声变成金属车库门落下声 |
| 20→21 | 黑暗空车位中，一束光从左向右扫过墙面 | 光束扫到画面中央时，两盏 2006 车型前灯同时点亮 | 近乎安静的风声后直接接启动机转动和 V8 点火 |
| 21→22 | 2006 车型驶到阳光中，摄影机恰好落在完整左侧面 | 下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚 | 行驶排气声降为稳定怠速，四次门锁机械声随后出现 |
| 22→23 | 后门轮廓高亮，镜头推近后门把手 | 同一个把手被父亲拉开，背景自然变成郊区住宅 | 最后一次门锁声直接成为真实开门声 |
| 23→24 | 家庭车辆平稳行驶，侧窗反射掠过一块蓝天 | 蓝色反射变成高速公路后视镜天空，警车从镜中出现 | 巡航胎噪保持连续，家庭环境声淡出 |
| 24→25 | 速度表针下降，红色指针停在安全速度 | 红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车 | 公路风噪渐弱，停车楼通风声和低沉怠速进入 |
| 25→26 | 环绕至车尾，贯穿尾灯完全点亮，车辆准备起步 | 尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车 | 停车楼怠速升转，跨切后成为测试道弹射声 |
| 26→27 | 车辆冲过终点，速度图形的白色刻度拉成竖直线 | 竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试 | 高速风声下降，增压器与测功机负载声保持同一音高走势 |
| 27→28 | 测功机排气产生一束受控橙色火焰并充满画面 | 橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车 | V8 声浪快速衰减，继电器、电流与电机声从尾端接入 |
| 28→29 | 电动车尾灯点亮，透明电池图层从中线向左右展开 | 展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车 | 合成外放声停止，左侧机械怠速与右侧电气风扇并列出现 |
| 29→30 | 左侧老 V8 完全停火并渐暗，只留下右侧橙色 2024 Daytona 的贯穿尾灯红线 | 同一条红线延伸成黄昏公路上的高速尾灯轨迹，随即显出同一台明橙 2024 Daytona 的完整车尾；最近的 1966 Charger 铜色长快背残影已在车道正前方动态颤动并产生多层速度拖影，后续六代残影依次排向地平线 | 老 V8 在边界前已经归零；2024 电机、减速齿轮与冷却声迅速升频并连续进入高速胎噪和旷野风切，所有历史残影自身保持无声 |

### 4.3 连贯旁白逻辑

旁白不再按30个视频文件分别录制，而按S01–S09九个连续配音段录制。每段内部保持同一呼吸、语速和情绪曲线，镜头边界只作为画面对位点：

1. **S01｜镜头01–03**：安静反题 → 轮胎与尾灯 → Charger宣告仍在这里。
2. **S02｜镜头04–07**：历史回拨 → 两镜机械声留白 → 冲压与初代出厂。
3. **S03｜镜头08–10**：西装般体面 → HEMI力量 → 机械呼吸。
4. **S04｜镜头11–14**：1968封神 → 危险外形 → 无电子纠错 → 上瘾。
5. **S05｜镜头15–20**：第三代高峰 → 法规、保险和油价 → 石油危机 → 1975与八十年代迷失 → 沉默。
6. **S06｜镜头21**：黑暗中的双灯独立成段，让随后V8点火获得完整原声空间。
7. **S07｜镜头22–24**：四门争议 → 热血装下生活 → 最后一句延续到24开头。
8. **S08｜镜头25–27**：地狱猫释放 → 内燃机最后怒吼 → 时代转折。
9. **S09｜镜头28–30**：蓝色电弧 → 荣耀与争议 → 残影破碎 → 传承落点。

后期规则：段内镜头边界不额外停顿；允许旁白提前0.2–0.5秒进入下一画面或延后0.2–0.5秒收尾。镜头05、06以及21点火后的空位要优先保留车辆和机械原声，不用旁白填满。S09使用3.8–4.0字/秒，镜头30最后约0.5秒只留电机、轮胎与风声。
## 五、逐镜分镜与 H3 中英双语提示词

> **直接使用说明**：本节每个 `English H3 prompt` 代码块都是一条独立、完整、可直接复制粘贴的提示词，已经在块内包含统一画风、车型与颜色、突出且逐镜针对的环境/发动机/机械声、无任何人声、无配乐要求，以及与前后镜头的连续性描述。中文“旁白”字段仅供后期录音，不属于 H3 输入。实际提交 H3 时只复制对应英文代码块，并仅上传该镜头的 `BOARD-NN` 四格图。

### 镜头 01｜后视镜里的猎手｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-01` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-01`，建议文件名 `dodge_charger_shot_01_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-01](dodge_charger_2x2_storyboard_prompts.md#board-01)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝全片准确首帧：雨夜美国高速公路的驾驶员第一人称视角，雨滴密布的后视镜居中，黑色警用深金属绿现代四门 Charger 仍在镜中远处，驾驶员双手位于画面下缘，红蓝警灯尚小。；B 右上约 2.7s＝第一阶段动作：雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。按“驾驶员 POV，85mm 长焦压缩后车距离；缓慢推近后视镜，最后警灯闪白切镜”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。现代车辆造型严格参考 `<Picture 1>`，警用涂装仅作为外观变化。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓；画面已经具备下一镜的视觉入口——白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**动画画面 / 场景 / 人物**：雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。现代车辆造型严格参考 `<Picture 1>`，警用涂装仅作为外观变化。  
**镜头**：85mm驾驶员视角从风挡雨滴与紧握方向盘开始，快速拉焦进入后视镜；镜头随车身俯仰向镜面推进并轻微横摆，警车逼近时压缩景深，最终由镜内红蓝白闪光贴满画面。
**配音段落**：S01｜镜头01–03｜25秒｜连续录制。
**旁白**：有些名字，生来就不是为了安静。

**H3原声（无旁白、无配乐）**：突出雨刷电机与胶条刮过玻璃的节奏、暴雨敲击风挡和车顶、前车轮胎压过积水的连续水雾嘶声，以及后方警用 Charger 由远及近逐渐压满后视镜的低沉交叉曲轴 V8 排气脉冲；加入轻微仪表台和镜面震动，但绝不生成警笛。 声场动态：镜头贴近雨滴时雨刷胶条与玻璃摩擦最清楚；拉焦进入后视镜后，隔着座舱和后玻璃的警车V8从远处低频闷响逐步放大，高频仍被玻璃过滤，最终逼近时低频压迫和镜面震动达到峰值，白闪后立即衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：镜头贴近雨滴时雨刷胶条与玻璃摩擦最清楚；拉焦进入后视镜后，隔着座舱和后玻璃的警车V8从远处低频闷响逐步放大，高频仍被玻璃过滤，最终逼近时低频压迫和镜面震动达到峰值，白闪后立即衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

**中文提示词（制作阅读版）**：9 秒，半写实二维汽车插画动画。雨夜高速，驾驶员视角，后视镜内出现参考图所定义的现代灰黑四门战马警车，保持宽体比例、轮毂和灯组一致；红蓝警灯从远到近，镜面雨滴抖动，镜头缓慢推近，结尾白光充满画面。环境声为雨刷、轮胎压水和低沉 V8；除画面内自然声音外，不添加任何配乐。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door police pursuit vehicle already depicted in <Picture 1>. The model name confirms its identity; preserve the pictured black-over-F8-Green police treatment, exact wide-body proportions, hood vents, wheels, red brake calipers, fascia, lamps, roof equipment, wet reflections, and current condition without substituting another Charger design.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): partially_preserved - the reference vehicle geometry and defining details remain stable while police equipment and livery are added.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses polished semi-realistic hand-drawn 2D illustration animation with clean dark outlines, deep navy-blue shadows, saturated red-and-blue police-light reflections, wet-road cyan highlights, and no photorealistic or plastic 3D rendering. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] A driver's POV frames a rain-speckled rear-view mirror at the center of a dark American highway. <Subject 1> approaches inside the mirror from far behind, its red-and-blue police lights growing larger and brighter while the unseen driver's hands tighten on the steering wheel at the lower edge. The camera pushes in with small amplitude at slow speed toward the mirror using an 85mm compressed perspective; rain beads vibrate with the road. No on-screen character speaks and all visible lips remain closed. At the end, a police-light flare fills most of the mirror while the dark mirror rim and about fifteen percent of the vehicle silhouette remain readable for the transition.
Synchronized diegetic audio: Foreground the wiper motor and rubber blade sweep, heavy rain striking the windshield and roof, wet tire spray hissing under the camera car, and the approaching police Charger's deep cross-plane V8 exhaust pulses growing from a distant low throb into a mirror-filling rumble; add light dashboard and mirror vibration, but no siren. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Begin on rain beads and the steering wheel through an 85mm driver viewpoint, rack focus into the mirror, push and sway with the car, then compress perspective until the approaching police car and light flare fill the mirror. Rain and wiper friction are closest before the focus enters the mirror; the police V8 grows from a glass-filtered distant low-frequency pulse to a mirror-shaking peak, while high frequencies remain cabin-occluded, then the flare cuts the pressure away. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: this is the opening shot. Continuity out: during the final second, the expanding red-and-blue police lights merge into a bright textured near-white flare while the mirror rim and a faint vehicle silhouette remain visible, ready to become illuminated tire smoke in the next shot.
overall_soundscape:
Foreground the wiper motor and rubber blade sweep, heavy rain striking the windshield and roof, wet tire spray hissing under the camera car, and the approaching police Charger's deep cross-plane V8 exhaust pulses growing from a distant low throb into a mirror-filling rumble; add light dashboard and mirror vibration, but no siren. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Rain and wiper friction are closest before the focus enters the mirror; the police V8 grows from a glass-filtered distant low-frequency pulse to a mirror-shaking peak, while high frequencies remain cabin-occluded, then the flare cuts the pressure away. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Rain and wiper friction are closest before the focus enters the mirror; the police V8 grows from a glass-filtered distant low-frequency pulse to a mirror-shaking peak, while high frequencies remain cabin-occluded, then the flare cuts the pressure away. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 风格深金属绿；图中已经包含黑色警用涂装和警灯。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 01｜后视镜里的猎手｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。现代车辆造型严格参考 `<Picture 1>`，警用涂装仅作为外观变化。
 镜头执行：
驾驶员 POV，85mm 长焦压缩后车距离；缓慢推近后视镜，最后警灯闪白切镜。
 制作要求：
9 秒，半写实二维汽车插画动画。雨夜高速，驾驶员视角，后视镜内出现参考图所定义的现代灰黑四门战马警车，保持宽体比例、轮毂和灯组一致；红蓝警灯从远到近，镜面雨滴抖动，镜头缓慢推近，结尾白光充满画面。环境声为雨刷、轮胎压水和低沉 V8；除画面内自然声音外，不添加任何配乐或人声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：85mm驾驶员视角从风挡雨滴与紧握方向盘开始，快速拉焦进入后视镜；镜头随车身俯仰向镜面推进并轻微横摆，警车逼近时压缩景深，最终由镜内红蓝白闪光贴满画面。 镜头贴近雨滴时雨刷胶条与玻璃摩擦最清楚；拉焦进入后视镜后，隔着座舱和后玻璃的警车V8从远处低频闷响逐步放大，高频仍被玻璃过滤，最终逼近时低频压迫和镜面震动达到峰值，白闪后立即衰减。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
本镜为全片开场，无前置镜头。

连续性结束：
红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓

整体声景：
突出雨刷电机与胶条刮过玻璃的节奏、暴雨敲击风挡和车顶、前车轮胎压过积水的连续水雾嘶声，以及后方警用 Charger 由远及近逐渐压满后视镜的低沉交叉曲轴 V8 排气脉冲；加入轻微仪表台和镜面震动，但绝不生成警笛。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 02｜V8 烧胎宣言｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-02` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-02`，建议文件名 `dodge_charger_shot_02_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-02](dodge_charger_2x2_storyboard_prompts.md#board-02)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓；画面已经具备下一镜的视觉入口——白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。按“低机位 24mm，先锁定红色卡钳与轮胎，再快速横移到车尾；轻微手持震动”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。无人站在车辆附近。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯；画面已经具备下一镜的视觉入口——烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。无人站在车辆附近。  
**镜头**：24mm贴地锁定后胎和红卡钳，摄影机沿轮胎切线快速横移到车尾，再被烟雾推向侧后方小幅环绕；抓地恢复时镜头短促下沉，随车辆冲出后立刻甩向尾灯。
**配音段落**：S01｜镜头01–03｜25秒｜连续录制。
**旁白**：当轮胎撕开地面，当红色尾灯刺穿夜色，

**H3原声（无旁白、无配乐）**：先以机械增压 HEMI 不均匀的低怠速和节气门猛开起声，随后突出增压器尖啸、进气吞吐、大幅上扬的 V8 排气压力、后驱轮胎尖叫与橡胶在粗糙地面上的跳动、差速器受力，以及恢复抓地后的一次强硬自动升挡冲击。 声场动态：贴近后胎时橡胶尖叫、胎面跳动和差速器负载最大；镜头滑向车尾后排气与增压器从右后方变宽并掠过声场，车辆冲出时产生短促多普勒下移，胎噪、排气和烟尘声快速远去。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：贴近后胎时橡胶尖叫、胎面跳动和差速器负载最大；镜头滑向车尾后排气与增压器从右后方变宽并掠过声场，车辆冲出时产生短促多普勒下移，胎噪、排气和烟尘声快速远去。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒 2D 二维插画动画，严格参考现代四门战马三视图，并将灰色车漆一致重着色为 F8 Green 风格深金属绿。低机位拍后轮烧胎，轮胎旋转但轮毂结构不变，烟雾遮地后车冲出，镜头快速跟随。突出 V8、轮胎尖叫和换挡冲击。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door sedan already depicted in <Picture 1>. Preserve that pictured vehicle's exact F8-Green paint response, wide-body proportions, wheels, red calipers, hood treatment, rear lamps, reflections, and condition without redesign or substitution.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - body shape, four-door layout, paint, wheels, brakes, and lamps remain consistent with <Picture 1>.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses crisp semi-realistic 2D automotive illustration animation, stable mechanical geometry, bold ink contours, and layered white tire smoke. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] At a closed industrial lot before dawn, an extreme low rear-quarter close-up frames <Subject 1>'s driven wheel and red brake caliper. The rear tire spins rapidly while the wheel remains circular and mechanically coherent; smoke curls across textured asphalt. The camera trucks right with large amplitude at fast speed toward the glowing rear lamp as the car hooks up and launches forward, leaving a dense smoke wall. No visible person speaks; all lips remain closed.
Synchronized diegetic audio: Begin with a lumpy supercharged HEMI idle and throttle snap, then foreground supercharger whine, intake gulp, rapidly rising V8 exhaust pressure, driven-rear-tire squeal, rubber chatter on textured asphalt, differential load, and one hard automatic upshift as traction returns. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Start at road level on the rear tire and caliper, track rapidly along the tire tangent to the tail, arc through smoke to the rear quarter, dip with returning grip, and whip toward the shrinking tail lamps. Tire squeal and differential load peak beside the rear wheel; sliding toward the tail broadens exhaust and supercharger detail through the stereo field, and the departing car produces a short Doppler drop before tire, exhaust and dust rapidly fade. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: begin on the same bright textured white field left by the police-light flare; it resolves into dense white tire smoke around the rear wheel. Continuity out: after the car launches to the right, smoke fills the frame and one red tail-lamp shape remains visible, ready to become the rear-view line art in the next shot.
overall_soundscape:
Begin with a lumpy supercharged HEMI idle and throttle snap, then foreground supercharger whine, intake gulp, rapidly rising V8 exhaust pressure, driven-rear-tire squeal, rubber chatter on textured asphalt, differential load, and one hard automatic upshift as traction returns. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Tire squeal and differential load peak beside the rear wheel; sliding toward the tail broadens exhaust and supercharger detail through the stereo field, and the departing car produces a short Doppler drop before tire, exhaust and dust rapidly fade. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Tire squeal and differential load peak beside the rear wheel; sliding toward the tail broadens exhaust and supercharger detail through the stereo field, and the departing car produces a short Doppler drop before tire, exhaust and dust rapidly fade. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 风格深金属绿、红色卡钳。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 02｜V8 烧胎宣言｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。无人站在车辆附近。
 镜头执行：
低机位 24mm，先锁定红色卡钳与轮胎，再快速横移到车尾；轻微手持震动。
 制作要求：
9 秒 2D 二维插画动画，严格参考现代四门战马三视图，并将灰色车漆一致重着色为 F8 Green 风格深金属绿。低机位拍后轮烧胎，轮胎旋转但轮毂结构不变，烟雾遮地后车冲出，镜头快速跟随。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：24mm贴地锁定后胎和红卡钳，摄影机沿轮胎切线快速横移到车尾，再被烟雾推向侧后方小幅环绕；抓地恢复时镜头短促下沉，随车辆冲出后立刻甩向尾灯。 贴近后胎时橡胶尖叫、胎面跳动和差速器负载最大；镜头滑向车尾后排气与增压器从右后方变宽并掠过声场，车辆冲出时产生短促多普勒下移，胎噪、排气和烟尘声快速远去。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾

连续性结束：
车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯

整体声景：
先以机械增压 HEMI 不均匀的低怠速和节气门猛开起声，随后突出增压器尖啸、进气吞吐、大幅上扬的 V8 排气压力、后驱轮胎尖叫与橡胶在粗糙地面上的跳动、差速器受力，以及恢复抓地后的一次强硬自动升挡冲击。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 03｜名字出现｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-03` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-03`，建议文件名 `dodge_charger_shot_03_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-03](dodge_charger_2x2_storyboard_prompts.md#board-03)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯；画面已经具备下一镜的视觉入口——烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。按“正交图层快速匹配切换到24mm右前低机位；沿前轮、进气口和车尾做一次高速机械巡视，最后跟随车辆向右冲出”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。静态三视图只保留在最初1秒。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：英雄视角车灯点亮，右前轮开始缓慢旋转；画面已经具备下一镜的视觉入口——镜头切到同一屏幕位置的旋转轮毂，进入历代车型匹配蒙太奇。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。静态三视图只保留在最初1秒。  
**镜头**：俯视车型图层从正交视图高速合拢，镜头顺着轮毂旋转俯冲至24mm右前低机位，贴格栅、进气口和前轮做S形机械巡视，再沿车侧加速越过车尾并跟随起步。
**配音段落**：S01｜镜头01–03｜25秒｜连续录制。
**旁白**：Charger用一场毫不收敛的咆哮，宣告自己仍在这里。

**H3原声（无旁白、无配乐）**：让设计图层以干燥纸面摩擦和定位销咔嗒声拼合；随后清楚呈现启动继电器吸合、启动齿轮啮合、现代机械增压 HEMI 逐缸点燃、皮带与增压器齿轮运转、悬挂落定、轮胎咬地和整车起步时短促有力的排气爆鸣。 声场动态：纸层和定位销在俯视时清脆靠前，镜头俯冲发动机后继电器、启动齿轮和逐缸点火迅速放大；摄影机越过车尾时排气从近场移到后方，车辆驶出后发动机和轮胎按距离自然减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：纸层和定位销在俯视时清脆靠前，镜头俯冲发动机后继电器、启动齿轮和逐缸点火迅速放大；摄影机越过车尾时排气从近场移到后方，车辆驶出后发动机和轮胎按距离自然减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒，参考图的平面手绘风格。车辆三视图像设计图层一样错位滑动，再合成为真实空间中的三分之四视角，禁止出现乱码车标；最后前灯点亮。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door sedan already depicted in <Picture 1>, including its pictured front, rear, and side-view design information. Preserve the exact body, paint, wheels, lamps, vents, calipers, and proportions shown in the board rather than importing a separate model-sheet design.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - all visible proportions and design cues derive directly from the supplied turnaround.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video matches <Picture 1>'s clean 2D hand-illustrated automotive style with a white drafting background, stable black outlines, and the exact grey shading shown in <Picture 1>. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] For less than one second, the front, side, and rear engineering layers of <Subject 1> snap together around fixed wheel centers. The completed deep-green four-door wide-body car drops onto its suspension, the starter catches, the hood vents tremble, and the headlamps fire on. The camera dives from the white drafting plane to a 24mm low front-wheel angle; the wheel begins rotating while the red caliper remains mechanically fixed, and the car launches hard toward screen right. The camera tracks the moving wheel and sweeps past the intake and rear lamp, keeping all body geometry stable. No on-screen mouth is visible.
Synchronized diegetic audio: Make the drafting layers slide with dry paper friction and locating-pin clicks; follow with a starter-solenoid clack, pinion engagement, the modern supercharged HEMI catching cylinder by cylinder, belt and supercharger gear whir, suspension settling, tire bite, and a short exhaust bark as the assembled car launches. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Collapse the orthographic layers from overhead, dive through the rotating wheel into a 24mm right-front low angle, make an S-shaped mechanical sweep past grille and intake, then accelerate along the flank and follow the launch. Paper and locating pins begin crisp and close, relays, starter mesh and cylinder firing rise sharply during the dive, then exhaust moves from near field to behind the camera and weakens with tire sound as the car departs. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the prior smoke fades into the pure white model-sheet background while the remaining red tail-lamp shape aligns with the rear-view drawing. Continuity out: after the assembled car switches on its headlamps, hold the right-front wheel in a fixed screen position and begin its rotation for the next shot.
overall_soundscape:
Make the drafting layers slide with dry paper friction and locating-pin clicks; follow with a starter-solenoid clack, pinion engagement, the modern supercharged HEMI catching cylinder by cylinder, belt and supercharger gear whir, suspension settling, tire bite, and a short exhaust bark as the assembled car launches. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Paper and locating pins begin crisp and close, relays, starter mesh and cylinder firing rise sharply during the dive, then exhaust moves from near field to behind the camera and weakens with tire sound as the car departs. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Paper and locating pins begin crisp and close, relays, starter mesh and cylinder firing rise sharply during the dive, then exhaust moves from near field to behind the camera and weakens with tire sound as the car departs. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 风格深金属绿；使用完整正面、侧面和尾部三视图。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 03｜名字出现｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。静态三视图只保留在最初1秒。
 镜头执行：
正交图层快速匹配切换到24mm右前低机位；沿前轮、进气口和车尾做一次高速机械巡视，最后跟随车辆向右冲出。
 制作要求：
9 秒，参考图的平面手绘风格。车辆三视图像设计图层一样错位滑动，再合成为真实空间中的三分之四视角，禁止出现乱码车标；最后前灯点亮。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：俯视车型图层从正交视图高速合拢，镜头顺着轮毂旋转俯冲至24mm右前低机位，贴格栅、进气口和前轮做S形机械巡视，再沿车侧加速越过车尾并跟随起步。 纸层和定位销在俯视时清脆靠前，镜头俯冲发动机后继电器、启动齿轮和逐缸点火迅速放大；摄影机越过车尾时排气从近场移到后方，车辆驶出后发动机和轮胎按距离自然减弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿

连续性结束：
英雄视角车灯点亮，右前轮开始缓慢旋转

整体声景：
让设计图层以干燥纸面摩擦和定位销咔嗒声拼合；随后清楚呈现启动继电器吸合、启动齿轮啮合、现代机械增压 HEMI 逐缸点燃、皮带与增压器齿轮运转、悬挂落定、轮胎咬地和整车起步时短促有力的排气爆鸣。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 04｜跨越六十年｜10 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-04` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-04`，建议文件名 `dodge_charger_shot_04_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-04](dodge_charger_2x2_storyboard_prompts.md#board-04)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：英雄视角车灯点亮，右前轮开始缓慢旋转；画面已经具备下一镜的视觉入口——镜头切到同一屏幕位置的旋转轮毂，进入历代车型匹配蒙太奇。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：六辆车位于弧形历史展厅的独立低速滚筒测试台上；镜头掠过时，各代车型依次点火、灯组翻转或点亮、驱动轮旋转、悬挂受力，2024电动车以电机转子与蓝色电流图层回应。按“24mm轮轴高度沿弧形展线快速滑轨，利用旋转轮毂连续匹配剪辑；每代机械动作停留约1秒，最后贴近1966后轮并跟车冲出”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：六辆车位于弧形历史展厅的独立低速滚筒测试台上；镜头掠过时，各代车型依次点火、灯组翻转或点亮、驱动轮旋转、悬挂受力，2024电动车以电机转子与蓝色电流图层回应。人物和展牌全部取消；结尾1966古铜色初代冲下滚筒向右驶出。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：1966 车型驶入暖色复古街道，现代城市完全退场；画面已经具备下一镜的视觉入口——保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：六辆车位于弧形历史展厅的独立低速滚筒测试台上；镜头掠过时，各代车型依次点火、灯组翻转或点亮、驱动轮旋转、悬挂受力，2024电动车以电机转子与蓝色电流图层回应。人物和展牌全部取消；结尾1966古铜色初代冲下滚筒向右驶出。  
**镜头**：24mm轮轴高度沿弧形年代展线高速滑轨，以每代旋转轮毂作无缝匹配；镜头在各车之间时而贴近格栅、时而越过车顶，最后俯冲贴住1966后轮并跟车冲出展廊。
**配音段落**：S02｜镜头04–07｜34秒｜连续录制，镜头05保留原声留白。
**旁白**：时间回到1966年。

**H3原声（无旁白、无配乐）**：不要把历代声音混成一团：依次清楚表现 2024 电动车的接触器吸合与平滑电机啸声、2021 机械增压器覆盖在密集 HEMI 脉冲上的尖啸、2006 年 6.1 升 HEMI 干脆点火，以及 1971、1968、1966 三台化油器大排量 V8 逐渐更粗粝的启动声；每次启动之间保留滚轮轴承、胎面滚动、传动负载和展厅反射混响。 声场动态：每一代车辆靠近镜头时对应启动、进气和传动细节短暂增亮并放大，掠过时在左右声场移动并出现克制多普勒；上一代拉远衰减后下一代才接管，最后1966驶出展廊时室内混响转为开放街道声。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：每一代车辆靠近镜头时对应启动、进气和传动细节短暂增亮并放大，掠过时在左右声场移动并出现克制多普勒；上一代拉远衰减后下一代才接管，最后1966驶出展廊时室内混响转为开放街道声。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 1> is the complete curved automotive-history exhibition hall in <Picture 1>, including its polished floor, cool cyan near lighting, warm golden distant lighting, unobstructed curved camera path, and unified hand-drawn 2D cartoon style.
<Subject 2> is the bright Peel Out-style orange 2024 Dodge Charger Daytona Scat Pack two-door EV nearest the camera in <Picture 1>.
<Subject 3> is the deep metallic F8 Green-style 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door car behind <Subject 2> in <Picture 1>.
<Subject 4> is the vivid TorRed-style 2006 Dodge Charger SRT8 four-door sedan behind <Subject 3> in <Picture 1>.
<Subject 5> is the high-impact HEMI Orange 1971 Dodge Charger R/T two-door hardtop behind <Subject 4> in <Picture 1>.
<Subject 6> is the gloss-black 1968 Dodge Charger R/T two-door hardtop behind <Subject 5> in <Picture 1>.
<Subject 7> is the metallic turbine-bronze 1966 first-generation Dodge Charger at the warm golden far end of <Picture 1>.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 1> (appears throughout [Shot 1]): fully_preserved - the exhibition architecture, curved spatial order, polished floor, color transition, camera path, and cartoon rendering language remain stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - the orange 2024 EV remains a distinct two-door vehicle with no combustion exhaust.
<Subject 3> (appears in [Shot 1]): fully_preserved - the F8 Green 2021 wide-body car retains its four doors, wide arches, dark wheels, and red calipers.
<Subject 4> (appears in [Shot 1]): fully_preserved - the TorRed 2006 car retains its four-door LX proportions and period details.
<Subject 5> (appears in [Shot 1]): fully_preserved - the HEMI Orange 1971 car retains its rounded two-door body and shark-mouth fascia.
<Subject 6> (appears in [Shot 1]): fully_preserved - the gloss-black 1968 car retains its two-door coke-bottle body and concealed lamps.
<Subject 7> (appears in [Shot 1]): fully_preserved - the turbine-bronze 1966 car retains its long hood, full fastback, hidden lamps, and two-door proportions.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the polished hand-drawn 2D cartoon-animation language established by <Picture 1>: stable dark contour lines, the exact shading treatment visible in <Picture 1>, mechanically accurate simplified forms, rich era-specific colors, controlled warm-versus-cool contrast, and subtle paper texture. Preserve the six distinct vehicle identities and the exhibition geometry; never morph one car into another, exchange components between generations, duplicate wheels, or change door counts. Do not switch to photorealism, live action, painterly rendering, anime-character styling, or glossy 3D CGI. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] A continuous 24mm wheel-height tracking move races along <Subject 1>'s curved hall. Each vehicle remains on its own recessed low-speed roller bed. <Subject 2>'s electric motor graphic pulses blue and its driven wheels rotate first; <Subject 3>'s V8 starts and loads the rear rollers; <Subject 4>, <Subject 5>, and <Subject 6> each fire in sequence, their bodies settling under driveline torque while their correct lamps and driven wheels respond without exchanging parts. The camera uses each rotating wheel as a fast match transition. During the final two seconds, <Subject 7>'s concealed lamps open, its V8 catches, the rear suspension squats, and the bronze 1966 fastback rolls off the bed and accelerates toward screen right into warm street light. No person appears and no visible mouth speaks.
Synchronized diegetic audio: Separate each generation acoustically instead of blending them: a 2024 contactor clack and smooth motor whine, a 2021 supercharger howl over dense HEMI pulses, a crisp 2006 6.1-liter HEMI start, then progressively rougher carbureted 1971, 1968, and 1966 big-block V8 starts; keep roller bearings, tire hum, driveline load, and exhibition-hall reflections audible between starts. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Run a wheel-height 24mm curved dolly through the chronology, matching each rotating hub while alternately closing on grilles and cresting roofs, then dive onto the 1966 rear wheel and chase it out. Each generation grows louder and brighter in mechanical detail as it approaches, crosses the stereo field with restrained Doppler, and fades before the next takes over; the final 1966 move transitions from gallery reflection to open-street acoustics. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the right-front wheel rotating at the end of the previous shot aligns with the front wheel of <Subject 2> at the opening, then the camera pulls back enough to reveal the exhibition path. Continuity out: <Subject 7> drives toward screen right as the hall's golden illumination becomes a warm 1960s street; preserve the turbine-bronze paint, movement direction, camera height, and right-side light for the beginning of the next shot.
overall_soundscape:
Separate each generation acoustically instead of blending them: a 2024 contactor clack and smooth motor whine, a 2021 supercharger howl over dense HEMI pulses, a crisp 2006 6.1-liter HEMI start, then progressively rougher carbureted 1971, 1968, and 1966 big-block V8 starts; keep roller bearings, tire hum, driveline load, and exhibition-hall reflections audible between starts. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Each generation grows louder and brighter in mechanical detail as it approaches, crosses the stereo field with restrained Doppler, and fades before the next takes over; the final 1966 move transitions from gallery reflection to open-street acoustics. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Each generation grows louder and brighter in mechanical detail as it approaches, crosses the stereo field with restrained Doppler, and fades before the next takes over; the final 1966 move transitions from gallery reflection to open-street acoustics. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。图片中已经包含完整弧形汽车历史展厅，以及按空间顺序独立陈列的2024明橙电动车、2021深绿宽体四门车、2006鲜红四门车、1971橙色双门车、1968亮黑双门车和1966金属古铜色快背车型。。

摘要：这是10秒单镜头历史回溯。摄影机从电动时代沿展厅走向1966年，六辆车始终是互不变形的独立实体，最后1966车型驶入下一镜的六十年代街道。

保留分析：完整保留参考图中的展厅构图、六车空间顺序、每代车的正确车门数量、比例、灯组、轮毂和固定代表色。禁止交换不同年代的车头、尾灯、车门和宽体部件。

详细描述：摄影机以35毫米中广角沿弧形展线一镜到底。0–1.5秒从2024明橙电动车开始；1.5–3秒经过2021深绿宽体车；3–4.5秒经过2006红色四门车；4.5–6秒经过1971橙色双门车；6–7.5秒经过1968黑色双门车；7.5–10秒到达暖金色灯光下的1966古铜色初代。1966车型隐藏式大灯打开、V8启动，并缓慢向右驶出展厅。画面中没有说话人物，音轨不生成人声。

音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。

风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：24mm轮轴高度沿弧形年代展线高速滑轨，以每代旋转轮毂作无缝匹配；镜头在各车之间时而贴近格栅、时而越过车顶，最后俯冲贴住1966后轮并跟车冲出展廊。 每一代车辆靠近镜头时对应启动、进气和传动细节短暂增亮并放大，掠过时在左右声场移动并出现克制多普勒；上一代拉远衰减后下一代才接管，最后1966驶出展廊时室内混响转为开放街道声。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：上一镜旋转的右前轮与本镜2024车型的前轮在相同屏幕位置对齐，随后镜头拉开露出展厅。

连续性结束：1966古铜色车型向右起步，金色展厅灯光转化为六十年代街灯；车漆、运动方向、机位高度和右侧光线直接交给下一镜。

整体声景：
不要把历代声音混成一团：依次清楚表现 2024 电动车的接触器吸合与平滑电机啸声、2021 机械增压器覆盖在密集 HEMI 脉冲上的尖啸、2006 年 6.1 升 HEMI 干脆点火，以及 1971、1968、1966 三台化油器大排量 V8 逐渐更粗粝的启动声；每次启动之间保留滚轮轴承、胎面滚动、传动负载和展厅反射混响。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 05｜六十年代的躁动｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-05` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-05`，建议文件名 `dodge_charger_shot_05_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-05](dodge_charger_2x2_storyboard_prompts.md#board-05)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：1966 车型驶入暖色复古街道，现代城市完全退场；画面已经具备下一镜的视觉入口——保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。按“35mm低位并行追车形成强烈多层视差，三次快速匹配切到节气门、皮带风扇和排气口，再回到车身掠过霓虹”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。年轻人与廉价油价牌只作为不到1秒的背景信息。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：一辆经典车从青年身后向右驶出画面；画面已经具备下一镜的视觉入口——同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。年轻人与廉价油价牌只作为不到1秒的背景信息。  
**镜头**：35mm低位并行追车制造三层视差，摄影机连续贴近节气门、皮带风扇和排气口，再从车底掠回车侧；掠过霓虹餐厅时向前超车并回望车头，结尾落到后轮高度。
**配音段落**：S02｜镜头04–07｜34秒｜本镜不另起句，以车辆原声承接。
**旁白**：（本镜不另起旁白，保留街道、进气、风扇与排气原声。）

**H3原声（无旁白、无配乐）**：让行驶中的 1966 Charger 始终占据声音主体：给油时的化油器进气吞吐、皮带附件和冷却风扇旋转、稳定的大排量 V8 点火脉冲、斜交胎滚动声、双排气在餐厅墙面之间反射的节拍和掠过车身的风声；霓虹变压器只保留轻微电流嗡声，不生成收音机或年代音乐。 声场动态：并行追车时V8与胎噪保持车侧定位；镜头贴近节气门和风扇时进气与叶片高频显著增强，掠到排气口时低频脉冲移向后方并在餐厅墙面反射，摄影机超车回望后发动机声逐渐落到身后。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：并行追车时V8与胎噪保持车侧定位；镜头贴近节气门和风扇时进气与叶片高频显著增强，掠到排气口时低频脉冲移向后方并在餐厅墙面反射，摄影机超车回望后发动机声逐渐落到身后。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒 2D 复古手绘动画，1960 年代美国夜生活，霓虹、汽车影院、皮夹克青年和经典车，镜头平稳横移；无现代物件，无可辨认品牌广告。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the metallic turbine-bronze 1966 Dodge Charger two-door fastback already depicted in <Picture 1>; preserve its pictured long hood, hidden lamps, fastback roof, chrome, wheels, paint, reflections, and exact proportions.
<Subject 2> is the small background group of original 1960s American youths in leather and varsity jackets already depicted in <Picture 1>, with no resemblance to real celebrities.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the pictured 1966 Charger's body, paint, wheels, lamps, proportions, reflections, and left-to-right motion remain stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - the background youths retain their pictured clothing and placement and remain visually subordinate to the moving car.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses semi-realistic 2D illustration animation with 1960s poster colors, warm neon, paper grain, and clean automotive linework. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1>, the bronze 1966 Charger, cruises briskly toward screen right beneath diner neon while a low 35mm camera tracks beside its rotating wheels. Three sub-second mechanical inserts reveal the carburetor throttle blades opening, belt-driven accessories and the cooling fan spinning, and twin exhaust pulses rocking the tailpipes. Young people and the blurred fuel-price board pass only as background parallax; they never replace the moving car. The camera returns to the full fastback as neon reflections stretch along the long body and the car feeds into the next intersection. Visible characters do not speak and their lips remain closed.
Synchronized diegetic audio: Keep the moving 1966 Charger acoustically dominant with a carburetor induction gulp on throttle, belt-driven accessory and cooling-fan whir, steady big-block V8 firing pulses, bias-ply tire hum, twin-exhaust beats reflecting from diner walls, and passing wind; neon transformers may hum quietly, with no radio or period music. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Use a 35mm low parallel chase with layered parallax, dive near throttle, belt fan and exhaust, skim beneath the body, overtake beside the neon diner, look back at the nose, and finish at rear-wheel height. V8 and tires stay localized beside the parallel camera; intake and fan highs increase at close range, exhaust pulses broaden against diner walls at the tail, and after the camera overtakes, the engine falls behind and weakens. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: continue the turbine-bronze 1966 car moving left to right through the warm street established by the previous shot, then pull wider to reveal the drive-in and diner. Continuity out: a classic car passes behind the youths and exits frame right, to re-enter the next intersection from frame left.
overall_soundscape:
Keep the moving 1966 Charger acoustically dominant with a carburetor induction gulp on throttle, belt-driven accessory and cooling-fan whir, steady big-block V8 firing pulses, bias-ply tire hum, twin-exhaust beats reflecting from diner walls, and passing wind; neon transformers may hum quietly, with no radio or period music. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: V8 and tires stay localized beside the parallel camera; intake and fan highs increase at close range, exhaust pulses broaden against diner walls at the tail, and after the camera overtakes, the engine falls behind and weakens. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: V8 and tires stay localized beside the parallel camera; intake and fan highs increase at close range, exhaust pulses broaden against diner walls at the tail, and after the camera overtakes, the engine falls behind and weakens. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1966>`：1966 Dodge Charger，金属古铜色；背景中的其他60年代车辆仅作弱化陪衬。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 05｜六十年代的躁动｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。年轻人与廉价油价牌只作为不到1秒的背景信息。
 镜头执行：
35mm低位并行追车形成强烈多层视差，三次快速匹配切到节气门、皮带风扇和排气口，再回到车身掠过霓虹。
 制作要求：
9 秒 2D 复古手绘动画，1960 年代美国夜生活，霓虹、汽车影院、皮夹克青年和经典车，镜头平稳横移；无现代物件，无可辨认品牌广告。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：35mm低位并行追车制造三层视差，摄影机连续贴近节气门、皮带风扇和排气口，再从车底掠回车侧；掠过霓虹餐厅时向前超车并回望车头，结尾落到后轮高度。 并行追车时V8与胎噪保持车侧定位；镜头贴近节气门和风扇时进气与叶片高频显著增强，掠到排气口时低频脉冲移向后方并在餐厅墙面反射，摄影机超车回望后发动机声逐渐落到身后。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅

连续性结束：
一辆经典车从青年身后向右驶出画面

整体声景：
让行驶中的 1966 Charger 始终占据声音主体：给油时的化油器进气吞吐、皮带附件和冷却风扇旋转、稳定的大排量 V8 点火脉冲、斜交胎滚动声、双排气在餐厅墙面之间反射的节拍和掠过车身的风声；霓虹变压器只保留轻微电流嗡声，不生成收音机或年代音乐。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 06｜红绿灯的舞台｜7 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-06` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-06`，建议文件名 `dodge_charger_shot_06_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-06](dodge_charger_2x2_storyboard_prompts.md#board-06)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：一辆经典车从青年身后向右驶出画面；画面已经具备下一镜的视觉入口——同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.1s＝第一阶段动作：夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。按“路面超低机位静止，绿灯亮后快速摇摄追车”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 4.6s＝动作高潮：夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 6.5–7.0s＝共享边界关键帧：两车冲远，红色尾灯缩成两个亮点；画面已经具备下一镜的视觉入口——两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。  
**镜头**：起镜仅短暂保持路面超低静止视角；绿灯亮后立即高速摇摄追车，摄影机从两车后轮之间穿出、贴右车侧并行，再迅速升到路口上方俯看两车尾灯拉远。
**配音段落**：S02｜镜头04–07｜34秒｜本镜尾部用J-cut引入下一句。
**旁白**：（本镜前段保留起步原声；“冲压机落下”在尾部以J-cut进入。）

**H3原声（无旁白、无配乐）**：将两台经典车的不均匀化油器 V8 怠速、节气门连杆弹响和推动两副车身轻晃的排气脉冲分置于左右声道；绿灯继电器咔嗒后接短促后胎鸣叫、半轴与差速器受力、持续上扬的排气声和路边护栏震动；观众只能有脚步与衣物摩擦，绝不生成人声。 声场动态：起步前两台怠速分置左右且距离稳定；绿灯后油门、后胎和差速器形成加密节奏，摄影机追上时声压增大，随后升空并落后，排气与胎噪发生多普勒下移并快速变小，只留路口结构余振。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：起步前两台怠速分置左右且距离稳定；绿灯后油门、后胎和差速器形成加密节奏，摄影机追上时声压增大，随后升空并落后，排气与胎噪发生多普勒下移并快速变小，只留路口结构余振。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$7秒复古二维插画动画，安全封闭街区的戏剧化竞速再现，不表现真实危险教学。低机位，绿灯、轮胎烟、快速摇摄，人物远离车辆。人物保持安静。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the gloss-black 1968 Dodge Charger R/T two-door hardtop already depicted as the principal car in <Picture 1>; preserve its exact pictured coke-bottle body, concealed lamps, wheels, paint, reflections, and proportions.
<Subject 2> is the distinct fictional late-1960s competitor muscle car already depicted beside <Subject 1> in <Picture 1>; preserve its separate silhouette and never merge its components with the Charger.
summary:
[keyframe completion + reference generation] A 7-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the pictured black 1968 Charger R/T retains its exact body, paint, wheels, lamps, proportions, and lane position.
<Subject 2> (appears in [Shot 1]): fully_preserved - the pictured competitor retains its separate identity, components, and adjacent lane position.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses stylized semi-realistic 2D historical illustration animation with warm streetlamps and deep navy shadows. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] From an ultra-low static road camera, <Subject 1> and <Subject 2> wait side by side at a controlled closed intersection while spectators stand safely behind barriers. Exhaust pulses rock each body slightly. The overhead light turns green; rear tires haze once and both cars accelerate away. The camera pans right with large amplitude at fast speed, keeping the cars coherent as they recede down the wide road. All visible lips remain closed.
Synchronized diegetic audio: Place the two classic cars in distinct stereo positions with uneven carbureted V8 idles, throttle-linkage snaps, exhaust pulses rocking both bodies, a traffic-light relay click, brief rear-tire chirps, axle and differential load, rising exhaust notes, and roadside barrier vibration; spectators create footsteps and clothing movement only, never voices. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Hold a road-level static view only for the launch cue, then whip-pan after both cars, pass between their rear wheels, track the right flank, and crane rapidly above the intersection as the tail lamps recede. Twin idles hold left and right before launch; throttle, tires and differentials form accelerating accents, pressure rises as the camera catches them, then the crane falls behind and Doppler, exhaust and tire detail diminish into intersection resonance. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the same classic car enters from frame left and rolls into position at the closed intersection, maintaining the previous direction and warm neon lighting. Continuity out: the two cars accelerate away until their red tail lamps become two small red points on a dark field.
overall_soundscape:
Place the two classic cars in distinct stereo positions with uneven carbureted V8 idles, throttle-linkage snaps, exhaust pulses rocking both bodies, a traffic-light relay click, brief rear-tire chirps, axle and differential load, rising exhaust notes, and roadside barrier vibration; spectators create footsteps and clothing movement only, never voices. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Twin idles hold left and right before launch; throttle, tires and differentials form accelerating accents, pressure rises as the camera catches them, then the crane falls behind and Doppler, exhaust and tire detail diminish into intersection resonance. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Twin idles hold left and right before launch; throttle, tires and differentials form accelerating accents, pressure rises as the camera catches them, then the crane falls behind and Doppler, exhaust and tire detail diminish into intersection resonance. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1968>`：1968 Dodge Charger R/T，亮黑色；另一辆并排车辆可用原创60年代肌肉车，不得与主车造型混淆。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 06｜红绿灯的舞台｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。
 镜头执行：
路面超低机位静止，绿灯亮后快速摇摄追车。
 制作要求：
9 秒复古二维插画动画，安全封闭街区的戏剧化竞速再现，不表现真实危险教学。低机位，绿灯、轮胎烟、快速摇摄，人物远离车辆。人物保持安静，音轨不生成人声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：起镜仅短暂保持路面超低静止视角；绿灯亮后立即高速摇摄追车，摄影机从两车后轮之间穿出、贴右车侧并行，再迅速升到路口上方俯看两车尾灯拉远。 起步前两台怠速分置左右且距离稳定；绿灯后油门、后胎和差速器形成加密节奏，摄影机追上时声压增大，随后升空并落后，排气与胎噪发生多普勒下移并快速变小，只留路口结构余振。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排

连续性结束：
两车冲远，红色尾灯缩成两个亮点

整体声景：
将两台经典车的不均匀化油器 V8 怠速、节气门连杆弹响和推动两副车身轻晃的排气脉冲分置于左右声道；绿灯继电器咔嗒后接短促后胎鸣叫、半轴与差速器受力、持续上扬的排气声和路边护栏震动；观众只能有脚步与衣物摩擦，绝不生成人声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 07｜1966，初代登场｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-07` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-07`，建议文件名 `dodge_charger_shot_07_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-07](dodge_charger_2x2_storyboard_prompts.md#board-07)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：两车冲远，红色尾灯缩成两个亮点；画面已经具备下一镜的视觉入口——两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。按“俯拍草图快速俯冲进冲压模具，微距跟随焊点与启动齿圈，再以24mm低机位贴前轮追随新车驶出”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。年份只在角落短暂出现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：1966 车型驶出工厂，阳光从车头右侧扫过；画面已经具备下一镜的视觉入口——同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。年份只在角落短暂出现。  
**镜头**：从设计纸俯拍高速俯冲进冲压模具，微距沿冲压边缘、焊点和启动齿圈连续推进；车身落地时镜头随悬挂一起下沉，随后以24mm贴前轮冲出工厂并绕向侧后方。
**配音段落**：S02｜镜头04–07｜34秒｜连续录制。
**旁白**：冲压机落下，焊点划过钢铁，第一代Charger带着修长车头与巨大快背驶出工厂。

**H3原声（无旁白、无配乐）**：用冲压机重击、钣金余振、点焊爆裂声、车身夹具定位咔嗒和输送滚轮推动节奏；随后无缝转入启动齿轮啮合、1966 年化油器 V8 以沉重的第一次燃烧脉冲点火、整车落地时悬挂衬套归位，以及新轮胎滚过工厂地面的声音。 声场动态：俯冲冲压机时重击和钣金余振急剧放大，贴焊点时火花爆裂高频最清楚；镜头转向启动齿圈后机械声中心化，车辆驶出厂房时V8与胎噪由强室内混响过渡到开放空间并逐渐拉远。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：俯冲冲压机时重击和钣金余振急剧放大，贴焊点时火花爆裂高频最清楚；镜头转向启动齿圈后机械声中心化，车辆驶出厂房时V8与胎噪由强室内混响过渡到开放空间并逐渐拉远。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒 2D 手绘转场，设计草图自然变成 1966 长车头快背轿跑，年份清晰，其余文字不生成。镜头从俯视转低角度，车驶出工厂。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the metallic turbine-bronze 1966 Dodge Charger two-door fastback already depicted in <Picture 1>: preserve its pictured long hood, full-width hidden-lamp grille, sweeping fastback roof, thin chrome details, wheels, paint, and elegant proportions.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the defined 1966 silhouette and details stay coherent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses refined semi-realistic 2D ink illustration animation with vintage drafting paper. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The graphite profile completes in under one second, then the camera dives through the paper line into a stamping press as a body panel is formed. Welding sparks chase along the fastback shell; doors and roof panels locate with crisp mechanical alignment. A macro cut shows the starter ring gear turning the crankshaft. The completed bronze <Subject 1> drops onto its suspension, the tires take weight, and the car drives through the factory gate as a 24mm wheel-level camera tracks beside it. The clean year 1966 appears briefly in one corner and never becomes the visual focus. No visible character speaks.
Synchronized diegetic audio: Drive the sequence with a stamping-press impact, sheet-metal resonance, spot-welding crackle, body-jig locator clacks, and conveyor rollers; transition into starter-pinion engagement, a carbureted 1966 V8 catching with a heavy first combustion pulse, suspension bushings settling under vehicle weight, and fresh tires rolling across the factory floor. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Dive from the drawing into the press, track macro along stamped edges, welds and starter ring, drop with the suspension as the body lands, then chase the front wheel out and arc to the rear quarter. Press impacts swell during the dive, weld transients become brightest at macro range, starter and first firing center the mix, then strong factory reverberation opens and weakens as the new car exits outdoors. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the two red tail-lamp points from the previous shot become two red pencil registration marks on drafting paper, from which the 1966 design lines grow. Continuity out: the turbine-bronze 1966 car drives out of the factory to the right as warm sunlight sweeps across its front-right bodywork.
overall_soundscape:
Drive the sequence with a stamping-press impact, sheet-metal resonance, spot-welding crackle, body-jig locator clacks, and conveyor rollers; transition into starter-pinion engagement, a carbureted 1966 V8 catching with a heavy first combustion pulse, suspension bushings settling under vehicle weight, and fresh tires rolling across the factory floor. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Press impacts swell during the dive, weld transients become brightest at macro range, starter and first firing center the mix, then strong factory reverberation opens and weakens as the new car exits outdoors. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Press impacts swell during the dive, weld transients become brightest at macro range, starter and first firing center the mix, then strong factory reverberation opens and weakens as the new car exits outdoors. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1966>`：1966 Dodge Charger，金属古铜色。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 07｜1966，初代登场｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。年份只在角落短暂出现。
 镜头执行：
俯拍草图快速俯冲进冲压模具，微距跟随焊点与启动齿圈，再以24mm低机位贴前轮追随新车驶出。
 制作要求：
9 秒 2D 手绘转场，设计草图自然变成 1966 长车头快背轿跑，年份清晰，其余文字不生成。镜头从俯视转低角度，车驶出工厂。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：从设计纸俯拍高速俯冲进冲压模具，微距沿冲压边缘、焊点和启动齿圈连续推进；车身落地时镜头随悬挂一起下沉，随后以24mm贴前轮冲出工厂并绕向侧后方。 俯冲冲压机时重击和钣金余振急剧放大，贴焊点时火花爆裂高频最清楚；镜头转向启动齿圈后机械声中心化，车辆驶出厂房时V8与胎噪由强室内混响过渡到开放空间并逐渐拉远。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长

连续性结束：
1966 车型驶出工厂，阳光从车头右侧扫过

整体声景：
用冲压机重击、钣金余振、点焊爆裂声、车身夹具定位咔嗒和输送滚轮推动节奏；随后无缝转入启动齿轮啮合、1966 年化油器 V8 以沉重的第一次燃烧脉冲点火、整车落地时悬挂衬套归位，以及新轮胎滚过工厂地面的声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 08｜穿西装的公子｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-08` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-08`，建议文件名 `dodge_charger_shot_08_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-08](dodge_charger_2x2_storyboard_prompts.md#board-08)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：1966 车型驶出工厂，阳光从车头右侧扫过；画面已经具备下一镜的视觉入口——同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。按“50mm低位平行追车，贴前轮捕捉制动俯仰与悬挂回弹，再沿长车头快速滑至前脸，最后以大灯机械开启收尾”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：礼宾员打开车门，镜头停在门框内的座舱；画面已经具备下一镜的视觉入口——下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。  
**镜头**：50mm低机位追拍贴近前轮，捕捉制动俯仰与回弹；随后沿长车头快速滑向隐藏大灯，环绕前脸和左翼子板贴近车门，车辆停稳后继续微距推进至大灯机构与酒店雨棚反光。
**配音段落**：S03｜镜头08–10｜25秒｜连续录制。
**旁白**：它既有西装般的体面，

**H3原声（无旁白、无配乐）**：突出 1966 Charger 收油降挡、化油器 V8 的减速拖曳声、制动时胎面摩擦、前悬挂压缩并单次回弹，随后落到近距离低沉怠速；结尾清楚听见隐藏式大灯电机及限位停止、沉重车门铰链、锁扣啮合、礼宾员脚步与酒店雨棚下的温暖空间反射。 声场动态：贴前轮制动时胎面和悬挂声靠前，沿长车头滑动时V8低频与皮带声逐步增强；靠近隐藏大灯机构时电机和限位点击成为近场峰值，停在雨棚后排气被建筑反射包围但随镜头离车略微减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：贴前轮制动时胎面和悬挂声靠前，沿长车头滑动时V8低频与皮带声逐步增强；靠近隐藏大灯机构时电机和限位点击成为近场峰值，停在雨棚后排气被建筑反射包围但随镜头离车略微减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒复古 2D 动画，第一代长车头快背车停在高级酒店，礼宾员只做开门动作不说话；侧面滑轨到前脸，大灯翻开。车辆比例稳定、镀铬不闪烁。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the metallic turbine-bronze 1966 Dodge Charger two-door fastback already depicted in <Picture 1>, with its pictured long hood, sweeping fastback, hidden headlamps, restrained chrome, wheels, paint, and proportions preserved exactly.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - period body geometry, hidden lamps, fastback, and chrome remain stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video is polished semi-realistic 2D period illustration animation with warm hotel lighting and stable fine linework. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1> approaches the modernist hotel with purposeful speed rather than sitting on display. A low 50mm parallel track holds the bronze fastback as the driver downshifts and brakes; the nose compresses, the front tire sidewalls load, and the suspension rebounds once when the wheels stop. Twin exhaust pulses keep the chrome tips trembling at idle. The camera rushes along the long hood to the masked grille as both concealed headlamps rotate open in precise symmetry. Only during the final second does the silent doorman step in and pull the passenger door latch. The doorman's lips remain closed.
Synchronized diegetic audio: Emphasize the 1966 Charger's controlled downshift, carbureted V8 overrun, tire scrub during braking, front-suspension compression and single rebound, then a close deep idle; finish with the hidden-headlamp electric motors and stops, heavy door-hinge movement, latch engagement, valet footsteps, and warm hotel-canopy reflections. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Track the front wheel with a 50mm low camera through brake dive and rebound, slide quickly along the hood to the hidden lamps, arc around the fender and door, then push toward the lamp mechanism under the hotel canopy. Tire scrub and suspension dominate beside the front wheel, V8 and belt detail grow along the hood, the hidden-lamp motor peaks at close range, and canopy reflections surround the idle before level falls as the camera eases away. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the same turbine-bronze 1966 car continues moving right under the same warm right-side sunlight and stops at the modernist hotel. Continuity out: the doorman opens the passenger door and the camera ends looking through the door frame into the cabin.
overall_soundscape:
Emphasize the 1966 Charger's controlled downshift, carbureted V8 overrun, tire scrub during braking, front-suspension compression and single rebound, then a close deep idle; finish with the hidden-headlamp electric motors and stops, heavy door-hinge movement, latch engagement, valet footsteps, and warm hotel-canopy reflections. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Tire scrub and suspension dominate beside the front wheel, V8 and belt detail grow along the hood, the hidden-lamp motor peaks at close range, and canopy reflections surround the idle before level falls as the camera eases away. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Tire scrub and suspension dominate beside the front wheel, V8 and belt detail grow along the hood, the hidden-lamp motor peaks at close range, and canopy reflections surround the idle before level falls as the camera eases away. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1966>`：1966 Dodge Charger，金属古铜色。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 08｜穿西装的公子｜10 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。
 镜头执行：
50mm低位平行追车，贴前轮捕捉制动俯仰与悬挂回弹，再沿长车头快速滑至前脸，最后以大灯机械开启收尾。
 制作要求：
10 秒复古 2D 动画，第一代长车头快背车停在高级酒店，礼宾员只做开门动作不说话；侧面滑轨到前脸，大灯翻开。车辆比例稳定、镀铬不闪烁。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：50mm贴前轮并行捕捉制动俯仰与回弹，镜头沿长车头快速滑向隐藏大灯，再从前脸低位绕过左翼子板贴近车门；车辆停稳后微推至大灯机构与酒店雨棚反光。 贴前轮制动时胎面和悬挂声靠前，沿长车头滑动时V8低频与皮带声逐步增强；靠近隐藏大灯机构时电机和限位点击成为近场峰值，停在雨棚后排气被建筑反射包围但随镜头离车略微减弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下

连续性结束：
礼宾员打开车门，镜头停在门框内的座舱

整体声景：
突出 1966 Charger 收油降挡、化油器 V8 的减速拖曳声、制动时胎面摩擦、前悬挂压缩并单次回弹，随后落到近距离低沉怠速；结尾清楚听见隐藏式大灯电机及限位停止、沉重车门铰链、锁扣啮合、礼宾员脚步与酒店雨棚下的温暖空间反射。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 09｜豪华与力量｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-09` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-09`，建议文件名 `dodge_charger_shot_09_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-09](dodge_charger_2x2_storyboard_prompts.md#board-09)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：礼宾员打开车门，镜头停在门框内的座舱；画面已经具备下一镜的视觉入口——下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。按“100mm微距用动作匹配连续切换油门踏板、连杆、转速表、排挡和座椅接缝，最后沿传动通道快速后拉形成机械因果链”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：皮手套握紧挡杆，镀铬反光形成橙色亮点；画面已经具备下一镜的视觉入口——橙色亮点变成发动机剖面中的第一束点火火焰。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。  
**镜头**：100mm微距沿油门踏板、节气门连杆、转速表和挡杆形成一条连续因果路径；摄影机贴中控下潜到传动通道，沿变速箱方向高速后拉，再由座椅接缝抬起看整座舱震动。
**配音段落**：S03｜镜头08–10｜25秒｜连续录制。
**旁白**：也藏着426 HEMI最原始的力量——

**H3原声（无旁白、无配乐）**：以近距离收录初代座舱：皮革座椅与手套挤压声、镀铬开关和中控机械点击、油门踏板铰链、节气门连杆弹响、隔火墙前方增强的化油器进气、模拟转速表机构、挡杆定位槽、变速箱接合，以及经座椅和转向柱传入的低频大排量发动机震动。 声场动态：摄影机靠近踏板、开关、连杆和挡杆时各机械点击依次进入近场并左右定位；下潜传动通道后变速箱接合与传动低频放大，抬回座舱时这些高频被内饰吸收，只保留经座椅和转向柱传来的低频震动。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：摄影机靠近踏板、开关、连杆和挡杆时各机械点击依次进入近场并左右定位；下潜传动通道后变速箱接合与传动低频放大，抬回座舱时这些高频被内饰吸收，只保留经座椅和转向柱传来的低频震动。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒复古 2D 内饰动画，镀铬、桶椅、中控、皮手套和挡杆连续特写，结构符合 60 年代，无现代屏幕；最后手握挡杆但不换挡。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the period luxury cabin of the 1966 Dodge Charger already depicted in <Picture 1>, with its pictured bucket seats, broad center console, chrome trim, analog gauges, shifter, materials, colors, and no modern display preserved exactly.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - all cabin details remain period-correct and spatially coherent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses detailed semi-realistic 2D illustration animation with warm leather colors, crisp chrome highlights, and shallow-focus composition translated into illustration. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The luxury cabin becomes a mechanical cause-and-effect chain. A 100mm macro view catches a polished shoe depressing the throttle; a match cut follows the linkage pulling the carburetor blades open. The analog tachometer needle sweeps upward, chrome trim begins to tremble with V8 pulses, and the leather-gloved hand moves the selector through one clearly defined gate. The camera races rearward along the transmission tunnel as the bucket-seat stitching and console vibrate subtly under load. The hotel exists only as one warm reflection across the chrome, keeping the car's controls and mechanical response on screen for nearly the entire clip. The driver's face is not shown and no lips are visible.
Synchronized diegetic audio: Record the first-generation cabin at close range: leather seat and glove creaks, chrome switch and console clicks, accelerator-hinge movement, throttle-linkage snap, carburetor intake rising ahead of the firewall, analog tachometer mechanism, selector detents, transmission engagement, and low-frequency big-block vibration entering through the seat and steering column. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Build one 100mm macro path through pedal, throttle linkage, tachometer and shifter, descend into the transmission tunnel, pull rapidly rearward along the driveline, then rise through the seat seam to reveal cabin vibration. Each pedal, switch, linkage and shifter click enters close and localized; transmission engagement grows inside the tunnel, then upholstery absorbs high frequencies as the camera rises, leaving low vibration through seat and column. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: begin from the exact open passenger-door frame and push directly into the period cabin. Continuity out: the driver grips the gear selector and one warm orange reflection expands across the chrome until it fills the frame.
overall_soundscape:
Record the first-generation cabin at close range: leather seat and glove creaks, chrome switch and console clicks, accelerator-hinge movement, throttle-linkage snap, carburetor intake rising ahead of the firewall, analog tachometer mechanism, selector detents, transmission engagement, and low-frequency big-block vibration entering through the seat and steering column. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Each pedal, switch, linkage and shifter click enters close and localized; transmission engagement grows inside the tunnel, then upholstery absorbs high frequencies as the camera rises, leaving low vibration through seat and column. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Each pedal, switch, linkage and shifter click enters close and localized; transmission engagement grows inside the tunnel, then upholstery absorbs high frequencies as the camera rises, leaving low vibration through seat and column. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1966>`：1966 Dodge Charger，金属古铜色；图中已经包含年代正确的座舱细节。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 09｜豪华与力量｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。
 镜头执行：
100mm微距用动作匹配连续切换油门踏板、连杆、转速表、排挡和座椅接缝，最后沿传动通道快速后拉形成机械因果链。
 制作要求：
9 秒复古 2D 内饰动画，镀铬、桶椅、中控、皮手套和挡杆连续特写，结构符合 60 年代，无现代屏幕；最后手握挡杆但不换挡。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：100mm微距沿油门踏板、节气门连杆、转速表和挡杆形成一条连续因果路径；摄影机贴中控下潜到传动通道，沿变速箱方向高速后拉，再由座椅接缝抬起看整座舱震动。 摄影机靠近踏板、开关、连杆和挡杆时各机械点击依次进入近场并左右定位；下潜传动通道后变速箱接合与传动低频放大，抬回座舱时这些高频被内饰吸收，只保留经座椅和转向柱传来的低频震动。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场

连续性结束：
皮手套握紧挡杆，镀铬反光形成橙色亮点

整体声景：
以近距离收录初代座舱：皮革座椅与手套挤压声、镀铬开关和中控机械点击、油门踏板铰链、节气门连杆弹响、隔火墙前方增强的化油器进气、模拟转速表机构、挡杆定位槽、变速箱接合，以及经座椅和转向柱传入的低频大排量发动机震动。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 10｜426 HEMI 醒来｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-10` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-10`，建议文件名 `dodge_charger_shot_10_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-10](dodge_charger_2x2_storyboard_prompts.md#board-10)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：皮手套握紧挡杆，镀铬反光形成橙色亮点；画面已经具备下一镜的视觉入口——橙色亮点变成发动机剖面中的第一束点火火焰。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。按“微观推进气缸，爆燃闪光切换外景，低机位追车”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：后轮白烟被阳光照成横向明亮光带；画面已经具备下一镜的视觉入口——光带在黑暗棚内扫过 1968 车型的可乐瓶腰线。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。  
**镜头**：从气缸内窥微距贴近活塞和气门，燃烧闪光把镜头推出发动机舱；摄影机匹配落到后桥和驱动轮的24mm超低追拍，绕至侧后看烧胎，再升高俯看白烟轨迹。
**配音段落**：S03｜镜头08–10｜25秒｜连续录制。
**旁白**：活塞起落，气门开合，燃油在气缸中爆燃；每一次点火，都是机械在呼吸。

**H3原声（无旁白、无配乐）**：让 426 HEMI 剖面与启动齿轮、曲轴旋转、双摇臂轴气门机构敲击、八个气缸逐步汇成高密度燃烧压力、双化油器进气和排气歧管脉冲严格同步；随后释放完整的大排量咆哮、后桥扭转受力、轮胎尖叫和驱动轮冒烟。 声场动态：气缸内窥阶段曲轴、气门和燃烧压力极近且细节最亮；闪光推出发动机舱后声音扩展为整车V8、进气和排气，贴后桥时传动负载和轮胎尖叫达到峰值，升到烟雾上方后高频被烟尘与距离削弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：气缸内窥阶段曲轴、气门和燃烧压力极近且细节最亮；闪光推出发动机舱后声音扩展为整车V8、进气和排气，贴后桥时传动负载和轮胎尖叫达到峰值，升到烟雾上方后高频被烟尘与距离削弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒机械剖面加外景，2D 技术插画显示 V8 活塞有序点火，不出现错误气缸结构；火焰闪白转为后轮白烟，车辆直线冲出。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the metallic turbine-bronze 1966 Dodge Charger two-door fastback body already depicted in <Picture 1>, preserving its pictured paint, proportions, wheels, lamps, and body details.
<Subject 2> is a stylized but mechanically coherent cross-section of a 426 HEMI V8 with eight cylinders and synchronized reciprocating components.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the first-generation exterior remains stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - the eight-cylinder mechanical layout remains coherent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video blends 2D technical cutaway illustration with period 2D illustration animation. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The camera pushes through <Subject 2>'s intake passage as pistons begin a synchronized cycle and orange combustion flashes travel through eight cylinders in firing order. A final ignition flare becomes white tire smoke in a seamless match transition. Outside on a closed proving ground, <Subject 1> launches from a low rear-quarter angle, rear tires briefly smoking while the body remains controlled. No person speaks on screen.
Synchronized diegetic audio: Synchronize the 426 HEMI cutaway with starter engagement, crankshaft rotation, dual-rocker valvetrain ticks, eight distinct firing events building into dense combustion pressure, twin carburetor induction, exhaust-header pulses, then a full big-block roar, rear-axle wind-up, tire squeal, and smoking driven tires. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Move from an in-cylinder macro beside piston and valve, let the combustion flash eject the camera into the engine bay, match to a 24mm rear-axle chase, arc across the smoking driven wheel, then rise above the smoke trail. Crank, valve and combustion detail are extreme in-cylinder, the exterior transition widens into full V8, intake and exhaust, axle and tire squeal peak at the driven wheel, and rising above smoke removes high-frequency detail with distance. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the warm orange chrome reflection becomes the first combustion flash inside the 426 HEMI cutaway. Continuity out: the burnout smoke becomes a bright horizontal light band sweeping across a black background.
overall_soundscape:
Synchronize the 426 HEMI cutaway with starter engagement, crankshaft rotation, dual-rocker valvetrain ticks, eight distinct firing events building into dense combustion pressure, twin carburetor induction, exhaust-header pulses, then a full big-block roar, rear-axle wind-up, tire squeal, and smoking driven tires. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Crank, valve and combustion detail are extreme in-cylinder, the exterior transition widens into full V8, intake and exhaust, axle and tire squeal peak at the driven wheel, and rising above smoke removes high-frequency detail with distance. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Crank, valve and combustion detail are extreme in-cylinder, the exterior transition widens into full V8, intake and exhaust, axle and tire squeal peak at the driven wheel, and rising above smoke removes high-frequency detail with distance. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1966>`：1966 Dodge Charger，金属古铜色；图中已经包含 426 HEMI V8 机械结构。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 10｜426 HEMI 醒来｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。
 镜头执行：
微观推进气缸，爆燃闪光切换外景，低机位追车。
 制作要求：
9 秒机械剖面加外景，2D 技术插画显示 V8 活塞有序点火，不出现错误气缸结构；火焰闪白转为后轮白烟，车辆直线冲出。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：从气缸内窥微距贴近活塞和气门，燃烧闪光把镜头推出发动机舱；摄影机匹配落到后桥和驱动轮的24mm超低追拍，绕至侧后看烧胎，再升高俯看白烟轨迹。 气缸内窥阶段曲轴、气门和燃烧压力极近且细节最亮；闪光推出发动机舱后声音扩展为整车V8、进气和排气，贴后桥时传动负载和轮胎尖叫达到峰值，升到烟雾上方后高频被烟尘与距离削弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
橙色亮点变成发动机剖面中的第一束点火火焰

连续性结束：
后轮白烟被阳光照成横向明亮光带

整体声景：
让 426 HEMI 剖面与启动齿轮、曲轴旋转、双摇臂轴气门机构敲击、八个气缸逐步汇成高密度燃烧压力、双化油器进气和排气歧管脉冲严格同步；随后释放完整的大排量咆哮、后桥扭转受力、轮胎尖叫和驱动轮冒烟。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 11｜1968，真正封神｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-11` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-11`，建议文件名 `dodge_charger_shot_11_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-11](dodge_charger_2x2_storyboard_prompts.md#board-11)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：后轮白烟被阳光照成横向明亮光带；画面已经具备下一镜的视觉入口——光带在黑暗棚内扫过 1968 车型的可乐瓶腰线。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体；年份“1968”短暂出现。按“前低角度缓慢后拉，随后 120 度环绕展示可乐瓶曲线”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体。年份“1968”短暂出现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：环绕镜头停在 1968 黑色车的低角度前脸；画面已经具备下一镜的视觉入口——保持车辆角度与灯光，只让背景从暗棚变成仓库夜景。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体。年份“1968”短暂出现。  
**镜头**：一道横向光带先扫过车身，摄影机从前脸20mm低位快速推进，贴可乐瓶腰线完成近180度高速环绕；在后翼子板处下沉到排气高度，再以尾灯和车肩线收束。
**配音段落**：S04｜镜头11–14｜32秒｜连续录制。
**旁白**：1968年，真正的传奇登场。

**H3原声（无旁白、无配乐）**：让暗棚被 1968 R/T 粗粝的化油器大排量怠速占满，清楚保留单独的气门机构敲击、缓慢旋转的冷却风扇和皮带、车身及排气吊耳震动；一次刻意补油产生尖锐进气吞吐和宽阔排气回声，展台轴承声只作轻微底层。 声场动态：镜头推进前脸时怠速、气门和风扇由暗棚远响变为近场清晰；环绕车侧时排气脉冲横跨声场，落到车尾时排气低频达到峰值，随后镜头收束和车辆稳定使声压缓慢回落。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：镜头推进前脸时怠速、气门和风扇由暗棚远响变为近场清晰；环绕车侧时排气脉冲横跨声场，落到车尾时排气低频达到峰值，随后镜头收束和车辆稳定使声压缓慢回落。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒 2D 英雄展示，1968 第二代黑色肌肉车在暗棚中被侧光逐段照亮，车身不动但镜头环绕，突出前后宽、中段收紧；不可套用现代四门参考图。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the gloss-black 1968 Dodge Charger R/T two-door hardtop already depicted in <Picture 1>, preserving its pictured low wide nose, long hood, recessed grille, coke-bottle body, raised haunches, narrowed waist, wheels, paint, and reflections.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the two-door 1968 proportions and coke-bottle contour remain consistent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video is dramatic semi-realistic 2D illustration animation with deep black negative space, controlled grey highlights, and subtle vintage grain. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1> rolls slowly from darkness and stops in a low crouched stance. A narrow moving light traces the raised front fender, tight waist, and broad rear haunch in sequence. The camera pulls out with small amplitude at slow speed, then performs a smooth 120-degree arc from the low front to the rear quarter, keeping the body rigid and symmetrical. The on-screen text "1968" appears briefly and cleanly, then fades. No visible mouth appears.
Synchronized diegetic audio: Fill the dark studio with the 1968 R/T's rough carbureted big-block idle, individual valvetrain ticks, slow cooling-fan and belt rotation, body and exhaust hangers trembling, and a deliberate throttle blip that produces a sharp induction gulp and a broad exhaust echo; add only subtle turntable-bearing noise. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Sweep a light band over the body, push from a 20mm low nose view into a fast near-180-degree orbit along the coke-bottle waist, drop to exhaust height at the rear quarter, and resolve on lamps and shoulder line. Idle, valvetrain and fan rise during the nose push, exhaust pulses travel across stereo during the orbit, rear-exhaust low frequency peaks at tail height, then pressure eases as the camera resolves and the car steadies. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the horizontal light band from the prior smoke travels across the gloss-black 1968 Charger and reveals its coke-bottle contour. Continuity out: end on a low front-three-quarter angle with the car idling in darkness, preserving its position for the warehouse scene.
overall_soundscape:
Fill the dark studio with the 1968 R/T's rough carbureted big-block idle, individual valvetrain ticks, slow cooling-fan and belt rotation, body and exhaust hangers trembling, and a deliberate throttle blip that produces a sharp induction gulp and a broad exhaust echo; add only subtle turntable-bearing noise. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Idle, valvetrain and fan rise during the nose push, exhaust pulses travel across stereo during the orbit, rear-exhaust low frequency peaks at tail height, then pressure eases as the camera resolves and the car steadies. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Idle, valvetrain and fan rise during the nose push, exhaust pulses travel across stereo during the orbit, rear-exhaust low frequency peaks at tail height, then pressure eases as the camera resolves and the car steadies. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1968>`：1968 Dodge Charger R/T，亮黑色。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 11｜1968，真正封神｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体。年份“1968”短暂出现。
 镜头执行：
前低角度缓慢后拉，随后 120 度环绕展示可乐瓶曲线。
 制作要求：
10 秒 2D 英雄展示，1968 第二代黑色肌肉车在暗棚中被侧光逐段照亮，车身不动但镜头环绕，突出前后宽、中段收紧；不可套用现代四门参考图。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：一道横向光带先扫过车身，摄影机从前脸20mm低位快速推进，贴可乐瓶腰线完成近180度高速环绕；在后翼子板处下沉到排气高度，再以尾灯和车肩线收束。 镜头推进前脸时怠速、气门和风扇由暗棚远响变为近场清晰；环绕车侧时排气脉冲横跨声场，落到车尾时排气低频达到峰值，随后镜头收束和车辆稳定使声压缓慢回落。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
光带在黑暗棚内扫过 1968 车型的可乐瓶腰线

连续性结束：
环绕镜头停在 1968 黑色车的低角度前脸

整体声景：
让暗棚被 1968 R/T 粗粝的化油器大排量怠速占满，清楚保留单独的气门机构敲击、缓慢旋转的冷却风扇和皮带、车身及排气吊耳震动；一次刻意补油产生尖锐进气吞吐和宽阔排气回声，展台轴承声只作轻微底层。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 12｜天生像坏人｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-12` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-12`，建议文件名 `dodge_charger_shot_12_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-12](dodge_charger_2x2_storyboard_prompts.md#board-12)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：环绕镜头停在 1968 黑色车的低角度前脸；画面已经具备下一镜的视觉入口——保持车辆角度与灯光，只让背景从暗棚变成仓库夜景。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。按“85mm长焦从百叶窗缝隙锁定点火，随车高速横移并用湿地反光拉出速度线，最后低位推近制动下沉的黑色前脸”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：侦探视线落到驾驶席，车窗反射遮满画面；画面已经具备下一镜的视觉入口——反射消失后已位于车内，驾驶员双手处于方向盘同一高度。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。  
**镜头**：85mm从百叶窗缝隙长焦锁定点火，镜头冲出遮挡后贴车高速横移，以湿地反光制造速度线；随后甩到前轮旁跟随制动下沉，并在黑色前脸前短促倒退。
**配音段落**：S04｜镜头11–14｜32秒｜连续录制。
**旁白**：隐藏式大灯、可乐瓶腰线、宽阔后肩——它低伏在黑暗中，像一张天生危险的脸。

**H3原声（无旁白、无配乐）**：先从仓库黑暗中的隐藏式大灯电机及机械限位声开始，再接启动机转动和 1968 大排量 V8 猛然点火；突出湿地胎噪、短促后胎鸣叫、悬挂受力、制动摩擦、在混凝土墙间来回反射的深沉排气脉冲和松动物件震响，不生成人声或警笛。 声场动态：百叶窗后的启动声先被遮挡削去高频；镜头冲出遮挡后V8、湿地胎噪和墙面反射突然打开，侧向掠过产生明显声像移动，贴近制动前轮时摩擦峰值上升，停车后只剩近距离怠速和滴水。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：百叶窗后的启动声先被遮挡削去高频；镜头冲出遮挡后V8、湿地胎噪和墙面反射突然打开，侧向掠过产生明显声像移动，贴近制动前轮时摩擦峰值上升，停车后只剩近距离怠速和滴水。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒复古犯罪片风 2D 动画，虚构角色与片场，不复刻具体电影。黑车从阴影出现，镜头隔百叶窗横移，压迫感靠构图和光影实现，无暴力行为。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the gloss-black 1968 Dodge Charger R/T two-door hardtop already depicted in <Picture 1>, preserving the pictured body, wheels, lamps, paint, reflections, and condition.
<Subject 2> is an original 1970s fictional detective in a plain coat, not based on a real actor or existing film character.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - low, wide, two-door proportions remain stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - the original detective remains a secondary observer.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses semi-realistic 2D illustration animation styled like a grainy 1970s crime thriller, without copying any specific movie. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] Through narrow blind slats, <Subject 1>'s concealed headlamps open and the black 1968 Charger's V8 fires hard. The body trembles, the rear suspension squats, and the driven tires chirp as the coupe surges from the warehouse into a wet brick alley. An 85mm camera tracks laterally at high speed while amber reflections streak across the coke-bottle flanks. The driver brakes beneath one streetlamp; the nose dives, the front tires load, and the car stops with heat shimmer and exhaust pulses still visible. <Subject 2> appears behind the wall for less than one second, keeping the crime-film context subordinate to the car. The detective's lips remain closed.
Synchronized diegetic audio: Start with hidden-headlamp motors and their mechanical stops in the warehouse darkness, then a starter crank and violent 1968 big-block ignition; foreground wet-tire hiss, a brief rear-tire chirp, suspension loading, brake friction, deep exhaust pulses bouncing between concrete walls, and loose metal fixtures rattling, with no voices or siren. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Lock ignition through blinds with an 85mm lens, burst out of occlusion into a wet side chase, whip beside the front wheel for braking dive, and retreat tightly ahead of the black nose. Blinds initially filter starter and ignition highs; leaving occlusion opens V8, wet tire and wall reflections, the pass moves across stereo, braking friction peaks beside the wheel, and the stopped car settles to close idle and dripping water. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: retain the gloss-black 1968 car at the same low front-three-quarter angle while the dark studio background becomes an amber-lit warehouse lot. Continuity out: the camera closes on the driver-side window until its reflection completely covers the frame.
overall_soundscape:
Start with hidden-headlamp motors and their mechanical stops in the warehouse darkness, then a starter crank and violent 1968 big-block ignition; foreground wet-tire hiss, a brief rear-tire chirp, suspension loading, brake friction, deep exhaust pulses bouncing between concrete walls, and loose metal fixtures rattling, with no voices or siren. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Blinds initially filter starter and ignition highs; leaving occlusion opens V8, wet tire and wall reflections, the pass moves across stereo, braking friction peaks beside the wheel, and the stopped car settles to close idle and dripping water. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Blinds initially filter starter and ignition highs; leaving occlusion opens V8, wet tire and wall reflections, the pass moves across stereo, braking friction peaks beside the wheel, and the stopped car settles to close idle and dripping water. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1968>`：1968 Dodge Charger R/T，亮黑色。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 12｜天生像坏人｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。
 镜头执行：
85mm长焦从百叶窗缝隙锁定点火，随车高速横移并用湿地反光拉出速度线，最后低位推近制动下沉的黑色前脸。
 制作要求：
9 秒复古犯罪片风 2D 动画，虚构角色与片场，不复刻具体电影。黑车从阴影出现，镜头隔百叶窗横移，压迫感靠构图和光影实现，无暴力行为。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：85mm从百叶窗缝隙长焦锁定点火，镜头冲出遮挡后贴车高速横移，以湿地反光制造速度线；随后甩到前轮旁跟随制动下沉，并在黑色前脸前短促倒退。 百叶窗后的启动声先被遮挡削去高频；镜头冲出遮挡后V8、湿地胎噪和墙面反射突然打开，侧向掠过产生明显声像移动，贴近制动前轮时摩擦峰值上升，停车后只剩近距离怠速和滴水。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
保持车辆角度与灯光，只让背景从暗棚变成仓库夜景

连续性结束：
侦探视线落到驾驶席，车窗反射遮满画面

整体声景：
先从仓库黑暗中的隐藏式大灯电机及机械限位声开始，再接启动机转动和 1968 大排量 V8 猛然点火；突出湿地胎噪、短促后胎鸣叫、悬挂受力、制动摩擦、在混凝土墙间来回反射的深沉排气脉冲和松动物件震响，不生成人声或警笛。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 13｜没有电子保姆｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-13` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-13`，建议文件名 `dodge_charger_shot_13_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-13](dodge_charger_2x2_storyboard_prompts.md#board-13)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：侦探视线落到驾驶席，车窗反射遮满画面；画面已经具备下一镜的视觉入口——反射消失后已位于车内，驾驶员双手处于方向盘同一高度。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头。按“手部、仪表、脚部三个紧凑特写，最后回到肩后视角”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头；随后视线回到前路。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：驾驶员踩油门，发动机盖抬起，公路弯道进入前窗；画面已经具备下一镜的视觉入口——下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头；随后视线回到前路。  
**镜头**：一台连续运动的座舱稳定器从方向盘手部微距推进至转向柱，下潜到踏板和挡杆，再环绕到驾驶员肩后；油门加深时镜头穿出侧窗贴前翼子板追拍，最后由发动机盖震动带回车内。
**配音段落**：S04｜镜头11–14｜32秒｜连续录制。
**旁白**：没有电子系统替你纠错，方向盘的每一次反打、

**H3原声（无旁白、无配乐）**：让无助力操控具有明确触感：转向柱和转向机吃力摩擦、前胎侧滑回传到方向盘、仪表台与饰板细响、长行程制动踏板连杆、制动摩擦、机械挡杆移动、车窗风漏、传动系啸声，以及化油器 V8 随油门加深的音色；不得出现电子提示音或现代驾驶辅助声音。 声场动态：镜头依次靠近转向柱、踏板和挡杆时摩擦、连杆和机械定位声轮流突出；穿出侧窗后座舱滤波消失，化油器进气、风漏和V8高频变亮，返回车内时外部排气重新被玻璃与内饰压暗。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：镜头依次靠近转向柱、踏板和挡杆时摩擦、连杆和机械定位声轮流突出；穿出侧窗后座舱滤波消失，化油器进气、风漏和V8高频变亮，返回车内时外部排气重新被玻璃与内饰压暗。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒 2D 驾驶舱动画，60 年代机械内饰，无屏幕。双手吃力转向、模拟仪表振动、刹车踏板长行程，动作真实不夸张，驾驶员不说话。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is an original adult driver wearing a plain 1960s jacket and driving gloves.
<Subject 2> is the period cockpit of the gloss-black 1968 Dodge Charger R/T already depicted in <Picture 1>, with its pictured large steering wheel, analog gauges, long-travel brake pedal, shifter, materials, colors, and no electronic displays preserved exactly.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - clothing and hand placement remain coherent.
<Subject 2> (appears in [Shot 1]): fully_preserved - period controls and analog layout stay stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses tactile semi-realistic 2D illustration animation with restrained camera vibration. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] A close-up shows <Subject 1>'s gloved hands pulling the large wheel through a corner with visible effort. The shot cuts at 00:03.000 to vibrating analog needles and the rigid steering column. At 00:05.500, it cuts to the driver's shoe pressing the long-travel brake pedal; the body pitches forward gently. At 00:07.000, an over-shoulder view returns to the road as the driver rolls onto the throttle and the hood lifts slightly. <Subject 1>'s lips remain completely closed.
Synchronized diegetic audio: Make the unassisted controls tactile: steering-column and steering-box effort, tire scrub feeding back through the wheel, dashboard and trim rattles, long brake-pedal linkage travel, brake friction, manual selector movement, wind leakage, driveline whine, and the carbureted V8 deepening under throttle; include no electronic chime or modern driver-assistance sound. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Use one moving cabin rig from hands to steering column, pedals and shifter, arc behind the shoulder, pass through the side window to a fender-level chase as throttle opens, then return inside through hood vibration. Steering, pedal and shifter mechanisms peak one by one as the camera approaches; leaving the side window removes cabin filtering and brightens intake, wind leak and V8 detail, while returning inside darkens exterior exhaust again. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the window reflection clears to reveal the interior from the same side, with the driver hands already at the matching height on the wheel. Continuity out: the driver applies throttle; the hood rises slightly and the upcoming circuit curve is clearly visible through the windshield.
overall_soundscape:
Make the unassisted controls tactile: steering-column and steering-box effort, tire scrub feeding back through the wheel, dashboard and trim rattles, long brake-pedal linkage travel, brake friction, manual selector movement, wind leakage, driveline whine, and the carbureted V8 deepening under throttle; include no electronic chime or modern driver-assistance sound. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Steering, pedal and shifter mechanisms peak one by one as the camera approaches; leaving the side window removes cabin filtering and brightens intake, wind leak and V8 detail, while returning inside darkens exterior exhaust again. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Steering, pedal and shifter mechanisms peak one by one as the camera approaches; leaving the side window removes cabin filtering and brightens intake, wind leak and V8 detail, while returning inside darkens exterior exhaust again. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1968>`：1968 Dodge Charger R/T，亮黑色；图中已经包含1968车型的方向盘、模拟仪表和踏板座舱细节。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 13｜没有电子保姆｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头；随后视线回到前路。
 镜头执行：
手部、仪表、脚部三个紧凑特写，最后回到肩后视角。
 制作要求：
10 秒 2D 驾驶舱动画，60 年代机械内饰，无屏幕。双手吃力转向、模拟仪表振动、刹车踏板长行程，动作真实不夸张，驾驶员不说话。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：一台连续运动的座舱稳定器从方向盘手部贴近转向柱，下潜到踏板和挡杆，再绕到驾驶员肩后；油门加深时镜头穿出侧窗贴前翼子板并行，最后由发动机盖震动带回车内。 镜头依次靠近转向柱、踏板和挡杆时摩擦、连杆和机械定位声轮流突出；穿出侧窗后座舱滤波消失，化油器进气、风漏和V8高频变亮，返回车内时外部排气重新被玻璃与内饰压暗。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
反射消失后已位于车内，驾驶员双手处于方向盘同一高度

连续性结束：
驾驶员踩油门，发动机盖抬起，公路弯道进入前窗

整体声景：
让无助力操控具有明确触感：转向柱和转向机吃力摩擦、前胎侧滑回传到方向盘、仪表台与饰板细响、长行程制动踏板连杆、制动摩擦、机械挡杆移动、车窗风漏、传动系啸声，以及化油器 V8 随油门加深的音色；不得出现电子提示音或现代驾驶辅助声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 14｜危险而上瘾｜7 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-14` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-14`，建议文件名 `dodge_charger_shot_14_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-14](dodge_charger_2x2_storyboard_prompts.md#board-14)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：驾驶员踩油门，发动机盖抬起，公路弯道进入前窗；画面已经具备下一镜的视觉入口——下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.1s＝第一阶段动作：封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。按“外侧长焦跟拍切车内手部，再切航拍弯道烟迹”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 4.6s＝动作高潮：封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 6.5–7.0s＝共享边界关键帧：漂移烟迹形成一条弧形白线，车辆驶出右侧；画面已经具备下一镜的视觉入口——白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。  
**镜头**：从后桥与差速器超低追拍起步，摄影机沿车尾横摆方向甩到外侧并行，绕过前角捕捉反打与侧倾；轮胎烟形成弧线后镜头快速升空，俯看整条漂移轨迹。
**配音段落**：S04｜镜头11–14｜32秒｜连续录制。
**旁白**：轮胎的每一次滑移，都必须由驾驶者亲手掌控。危险，却让人上瘾。

**H3原声（无旁白、无配乐）**：让封闭场地漂移的机械因果清晰可听：持续高负荷的化油器大排量 V8、强烈进气咆哮、后桥扭转、差速器啸声、驱动轮尖叫与橡胶跳动、反打方向时的前胎摩擦、车身侧倾、悬挂压缩回弹，以及恢复抓地时的一次排气炸响。 声场动态：贴后桥时差速器、传动轴和驱动轮最强，镜头甩到车侧后轮胎尖叫横移并带多普勒；环绕前角时前胎摩擦和悬挂回弹形成节奏峰值，升空后发动机与轮胎细节逐渐合并并随距离减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：贴后桥时差速器、传动轴和驱动轮最强，镜头甩到车侧后轮胎尖叫横移并带多普勒；环绕前角时前胎摩擦和悬挂回弹形成节奏峰值，升空后发动机与轮胎细节逐渐合并并随距离减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$7秒赛道动画，明确封闭场地、专业驾驶。2D 手绘，车辆以可控漂移通过弯道，轮胎与转向角合理，烟雾连续；不可出现公共道路模仿意味。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the gloss-black 1968 Dodge Charger R/T two-door hardtop already depicted in <Picture 1>, preserving its exact pictured bodywork, wheels, lamps, proportions, reflections, and condition.
<Subject 2> is an original trained driver wearing a plain open-face period helmet.
summary:
[keyframe completion + reference generation] A 7-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - body and wheels stay coherent through the slide.
<Subject 2> (appears in [Shot 2]): fully_preserved - the driver remains controlled and nonverbal.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses dynamic semi-realistic 2D illustration animation on a clearly closed professional test circuit. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] A long-lens tracking shot follows <Subject 1> entering a marked corner; throttle rotates the rear outward and white smoke begins at both rear tires. [Shot 2] At 00:03.500, the shot cuts inside as <Subject 2> makes one measured countersteer correction, eyes fixed ahead and lips closed. [Shot 3] At 00:05.500, a high wide view shows the car completing the curve and straightening, leaving a clean crescent of smoke. Synchronized diegetic audio: Keep the closed-course drift mechanically readable with sustained carbureted big-block load, induction roar, rear-axle wind-up, differential howl, driven-tire squeal and rubber chatter, front-tire scrub at counter-steer, body roll, suspension compression and rebound, and one exhaust crack as grip returns. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Begin in a rear-axle low chase, sling to the outside of the yaw, arc around the front corner through countersteer and body roll, then crane rapidly above the smoke to reveal the complete drift path. Differential, prop shaft and driven tires peak at rear-axle range, tire squeal sweeps laterally with restrained Doppler, front-tire scrub and rebound form the cornering climax, and the aerial rise merges and weakens engine and tire detail. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: cut to the outside of the exact curve visible through the previous windshield and catch the gloss-black 1968 car entering from the left. Continuity out: the controlled slide leaves a white crescent smoke line after the car exits frame right.
overall_soundscape:
Keep the closed-course drift mechanically readable with sustained carbureted big-block load, induction roar, rear-axle wind-up, differential howl, driven-tire squeal and rubber chatter, front-tire scrub at counter-steer, body roll, suspension compression and rebound, and one exhaust crack as grip returns. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Differential, prop shaft and driven tires peak at rear-axle range, tire squeal sweeps laterally with restrained Doppler, front-tire scrub and rebound form the cornering climax, and the aerial rise merges and weakens engine and tire detail. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Differential, prop shaft and driven tires peak at rear-axle range, tire squeal sweeps laterally with restrained Doppler, front-tire scrub and rebound form the cornering climax, and the aerial rise merges and weakens engine and tire detail. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1968>`：1968 Dodge Charger R/T，亮黑色。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 14｜危险而上瘾｜7 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。
 镜头执行：
外侧长焦跟拍切车内手部，再切航拍弯道烟迹。
 制作要求：
9 秒赛道动画，明确封闭场地、专业驾驶。2D 手绘，车辆以可控漂移通过弯道，轮胎与转向角合理，烟雾连续；不可出现公共道路模仿意味。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：从后桥与差速器超低追拍起步，摄影机沿车尾横摆方向甩到外侧并行，绕过前角捕捉反打与侧倾；轮胎烟形成弧线后镜头快速升空，俯看整条漂移轨迹。 贴后桥时差速器、传动轴和驱动轮最强，镜头甩到车侧后轮胎尖叫横移并带多普勒；环绕前角时前胎摩擦和悬挂回弹形成节奏峰值，升空后发动机与轮胎细节逐渐合并并随距离减弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右

连续性结束：
漂移烟迹形成一条弧形白线，车辆驶出右侧

整体声景：
让封闭场地漂移的机械因果清晰可听：持续高负荷的化油器大排量 V8、强烈进气咆哮、后桥扭转、差速器啸声、驱动轮尖叫与橡胶跳动、反打方向时的前胎摩擦、车身侧倾、悬挂压缩回弹，以及恢复抓地时的一次排气炸响。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 15｜第三代鲨鱼脸｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-15` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-15`，建议文件名 `dodge_charger_shot_15_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-15](dodge_charger_2x2_storyboard_prompts.md#board-15)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：漂移烟迹形成一条弧形白线，车辆驶出右侧；画面已经具备下一镜的视觉入口——白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。按“地面正面长焦，车辆压过镜头上方的视觉错觉，再切外圈跟拍”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：观众席和赛车速度线逐渐冻结成半调网点；画面已经具备下一镜的视觉入口——网点扩展为报纸拼贴，1971 车型仍保持上一镜位置。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。  
**镜头**：地面正面长焦等待赛车高速逼近，车辆掠过时摄影机贴地后仰形成压顶错觉，随即从尾部弹起并追入倾斜弯道；镜头沿外圈护墙并行，再切入轮轴高度看悬挂负载。
**配音段落**：S05｜镜头15–20｜50秒｜连续录制。
**旁白**：1971年，第三代Charger以鲨鱼般的前脸冲上赛道。

**H3原声（无旁白、无配乐）**：突出 1971 赛车版 Charger 持续高转的 V8、四速变速箱硬朗接合、传动啸声、椭圆赛道胎面摩擦、倾斜弯道上的悬挂负载、宽车身周围的强风拍击，以及排气压力在护墙上的反射；看台只产生结构震动和脚步跺地，不生成人群声音。 声场动态：远处逼近时高转V8与风切较小，赛车压过镜头瞬间排气、胎噪和护墙反射形成最大声压与快速多普勒掠过；追入弯道后声源稳定在车侧，驶出时高频先消失、低频再远去。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：远处逼近时高转V8与风切较小，赛车压过镜头瞬间排气、胎噪和护墙反射形成最大声压与快速多普勒掠过；追入弯道后声源稳定在车侧，驶出时高频先消失、低频再远去。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒早 70 年代手绘赛车动画，第三代宽圆车身与分层前脸清晰，先正面冲来再椭圆赛道跟拍；不出现现代空气动力部件。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the HEMI Orange 1971 Dodge Charger R/T two-door hardtop already depicted in <Picture 1>, preserving its pictured broader rounded bodywork, divided upper-and-lower front treatment, black accents, racing wheels, paint, and proportions.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 2]): fully_preserved - rounded period proportions and divided fascia remain stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses energetic 2D vintage racing animation with screen-printed color texture. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] A ground-level telephoto camera faces <Subject 1> charging down a closed straight; its broad divided fascia resembles an open shark mouth. The car grows rapidly without changing proportions and sweeps past the lens. [Shot 2] At 00:04.000, the camera cuts to a fast tracking shot on the high line of an oval, grandstands becoming horizontal speed streaks while the car remains sharply drawn. The helmeted driver remains silent.
Synchronized diegetic audio: Foreground the 1971 race Charger's sustained high-rpm V8, hard four-speed gear engagements, driveline whine, oval-track tire scrub, suspension loading over the banking, wind buffeting around the wide body, and exhaust pressure reflecting from the retaining wall; the grandstand contributes structure vibration and foot stomps only, no crowd voices. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Wait with a ground-level telephoto view, tilt under the apparent overhead pass, spring up behind the car into the banking, track the outside wall, and finish at axle height on suspension load. The distant high-rev V8 is small, the apparent overhead pass creates the largest exhaust, tire and wall-reflection pressure with fast Doppler, side chase stabilizes the source, and the exit loses highs before low frequencies fade. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the white crescent smoke line becomes the painted boundary of an oval track as the HEMI Orange 1971 Charger enters along the same curve. Continuity out: the orange car and grandstand motion freeze into halftone dots and printed-paper texture.
overall_soundscape:
Foreground the 1971 race Charger's sustained high-rpm V8, hard four-speed gear engagements, driveline whine, oval-track tire scrub, suspension loading over the banking, wind buffeting around the wide body, and exhaust pressure reflecting from the retaining wall; the grandstand contributes structure vibration and foot stomps only, no crowd voices. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: The distant high-rev V8 is small, the apparent overhead pass creates the largest exhaust, tire and wall-reflection pressure with fast Doppler, side chase stabilizes the source, and the exit loses highs before low frequencies fade. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: The distant high-rev V8 is small, the apparent overhead pass creates the largest exhaust, tire and wall-reflection pressure with fast Doppler, side chase stabilizes the source, and the exit loses highs before low frequencies fade. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_1971>`：1971 Dodge Charger R/T，HEMI Orange 高饱和橙、黑色局部装饰。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 15｜第三代鲨鱼脸｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。
 镜头执行：
地面正面长焦，车辆压过镜头上方的视觉错觉，再切外圈跟拍。
 制作要求：
9 秒早 70 年代手绘赛车动画，第三代宽圆车身与分层前脸清晰，先正面冲来再椭圆赛道跟拍；不出现现代空气动力部件。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：地面正面长焦等待赛车高速逼近，车辆掠过时摄影机贴地后仰形成压顶错觉，随即从尾部弹起并追入倾斜弯道；镜头沿外圈护墙并行，再切入轮轴高度看悬挂负载。 远处逼近时高转V8与风切较小，赛车压过镜头瞬间排气、胎噪和护墙反射形成最大声压与快速多普勒掠过；追入弯道后声源稳定在车侧，驶出时高频先消失、低频再远去。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现

连续性结束：
观众席和赛车速度线逐渐冻结成半调网点

整体声景：
突出 1971 赛车版 Charger 持续高转的 V8、四速变速箱硬朗接合、传动啸声、椭圆赛道胎面摩擦、倾斜弯道上的悬挂负载、宽车身周围的强风拍击，以及排气压力在护墙上的反射；看台只产生结构震动和脚步跺地，不生成人群声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 16｜狂欢的阴影｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-16` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-16`，建议文件名 `dodge_charger_shot_16_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-16](dodge_charger_2x2_storyboard_prompts.md#board-16)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：观众席和赛车速度线逐渐冻结成半调网点；画面已经具备下一镜的视觉入口——网点扩展为报纸拼贴，1971 车型仍保持上一镜位置。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。按“轮轴高度贴滚筒追踪，微距切节气门与转速表，再沿排气管回到减速中的后轮；纸张图层只作快速擦镜”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。随后节气门逐步收小、转速表回落、排气流量变弱，滚筒速度下降，机械变化直接表现时代约束。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：油价指针升至红区，圆形表盘占满画面；画面已经具备下一镜的视觉入口——同一个圆形构图变成车内燃油表，指针落向空位。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。随后节气门逐步收小、转速表回落、排气流量变弱，滚筒速度下降，机械变化直接表现时代约束。  
**镜头**：轮轴高度贴测功机滚筒推进，微距顺着胎面、节气门、转速表和排气管连续移动；法规纸张只做一次高速擦镜，之后镜头倒退拉开，看后轮转速和排气共同衰减。
**配音段落**：S05｜镜头15–20｜50秒｜连续录制。
**旁白**：但狂欢的背后，法规收紧、保险上涨、油价攀升。

**H3原声（无旁白、无配乐）**：开场让 1971 V8 在测功机滚筒上承受负载：清楚呈现化油器进气、冷却风扇、轮胎压住滚筒的连续声、滚筒轴承和受压排气脉冲；随着法规与费用图层收紧，明确听见节气门关闭、转速和燃烧压力下降、排气变成更弱更分离的脉冲，纸张、印章和机械计算器只作短促点缀。 声场动态：贴滚筒时胎面、轴承和负载排气清晰放大，沿排气管推进时脉冲成为近场峰值；法规纸张擦镜时短暂遮挡并压暗高频，摄影机倒退后节气门关闭、转速下降和声压衰减同步发生。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：贴滚筒时胎面、轴承和负载排气清晰放大，沿排气管推进时脉冲成为近场峰值；法规纸张擦镜时短暂遮挡并压暗高频，摄影机倒退后节气门关闭、转速下降和声压衰减同步发生。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒 2D 编辑动画，赛道画面冻结并变报纸拼贴，法规、账单、油价用图标而非长文字表现，纸质锁链包围车轮但不真实损坏车辆。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the HEMI Orange 1971 Dodge Charger R/T two-door hardtop already depicted in <Picture 1>, preserving its pictured body, paint, black accents, wheels, lamps, and current position.
<Subject 2> is a symbolic collage of emissions paperwork, insurance-cost graphs, and rising fuel-price gauges, using icons and numbers rather than generated paragraphs.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the vehicle remains intact beneath the symbolic overlay.
<Subject 2> (appears in [Shot 1]): fully_preserved - the three pressures remain visually distinct.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video transitions from 2D racing cel animation into layered paper collage. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1>, the orange 1971 Charger, is already under load on a controlled chassis dynamometer. Its driven wheels spin against the rollers, the tire sidewalls deform, and the body sits back under torque. <Subject 2>'s regulation, insurance, and fuel-cost papers sweep across as translucent overlays for less than 1.5 seconds. The visual cause-and-effect remains mechanical: the throttle blades progressively close, the tachometer needle falls, exhaust pulse density weakens, and roller speed decays while the car remains geometrically intact. A wheel-height camera follows the roller contact patch, cuts to the throttle and gauge, then tracks beneath the body toward the slowing exhaust. No visible character speaks.
Synchronized diegetic audio: Begin with the 1971 V8 straining against dyno rollers: carburetor intake, cooling fan, tire-on-drum hum, roller bearings, and exhaust pulses under load; as regulation and cost overlays tighten, audibly close the throttle, let rpm and combustion pressure decay, reduce the exhaust to weaker separated pulses, and add only brief paper, stamp, and mechanical-calculator clicks. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Push at roller height across tire contact, throttle, tachometer and exhaust, use the regulation paper as one fast wipe, then retreat continuously while wheel speed and exhaust pressure fall. Tire, bearing and loaded exhaust grow at roller range, exhaust pulses peak inside the pipe move, the paper wipe briefly occludes high frequencies, then camera retreat aligns with throttle closure, falling rpm and lower sound pressure. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: begin with the frozen halftone racing image from the previous shot and expand it into the regulation, insurance, and fuel-price collage. Continuity out: the circular fuel-price gauge enlarges until its red-zone dial fills the frame.
overall_soundscape:
Begin with the 1971 V8 straining against dyno rollers: carburetor intake, cooling fan, tire-on-drum hum, roller bearings, and exhaust pulses under load; as regulation and cost overlays tighten, audibly close the throttle, let rpm and combustion pressure decay, reduce the exhaust to weaker separated pulses, and add only brief paper, stamp, and mechanical-calculator clicks. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Tire, bearing and loaded exhaust grow at roller range, exhaust pulses peak inside the pipe move, the paper wipe briefly occludes high frequencies, then camera retreat aligns with throttle closure, falling rpm and lower sound pressure. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Tire, bearing and loaded exhaust grow at roller range, exhaust pulses peak inside the pipe move, the paper wipe briefly occludes high frequencies, then camera retreat aligns with throttle closure, falling rpm and lower sound pressure. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1971>`：1971 Dodge Charger R/T，HEMI Orange；车辆在报纸拼贴中仍保持橙色识别点。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 16｜狂欢的阴影｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。随后节气门逐步收小、转速表回落、排气流量变弱，滚筒速度下降，机械变化直接表现时代约束。
 镜头执行：
轮轴高度贴滚筒追踪，微距切节气门与转速表，再沿排气管回到减速中的后轮；纸张图层只作快速擦镜。
 制作要求：
10 秒 2D 编辑动画，赛道画面冻结并变报纸拼贴，法规、账单、油价用图标而非长文字表现，纸质锁链包围车轮但不真实损坏车辆。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：轮轴高度贴测功机滚筒推进，微距顺着胎面、节气门、转速表和排气管连续移动；法规纸张只做一次高速擦镜，之后镜头倒退拉开，看后轮转速和排气共同衰减。 贴滚筒时胎面、轴承和负载排气清晰放大，沿排气管推进时脉冲成为近场峰值；法规纸张擦镜时短暂遮挡并压暗高频，摄影机倒退后节气门关闭、转速下降和声压衰减同步发生。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
网点扩展为报纸拼贴，1971 车型仍保持上一镜位置

连续性结束：
油价指针升至红区，圆形表盘占满画面

整体声景：
开场让 1971 V8 在测功机滚筒上承受负载：清楚呈现化油器进气、冷却风扇、轮胎压住滚筒的连续声、滚筒轴承和受压排气脉冲；随着法规与费用图层收紧，明确听见节气门关闭、转速和燃烧压力下降、排气变成更弱更分离的脉冲，纸张、印章和机械计算器只作短促点缀。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 17｜1974 石油危机｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-17` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-17`，建议文件名 `dodge_charger_shot_17_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-17](dodge_charger_2x2_storyboard_prompts.md#board-17)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：油价指针升至红区，圆形表盘占满画面；画面已经具备下一镜的视觉入口——同一个圆形构图变成车内燃油表，指针落向空位。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。按“高位广角快速俯冲到油枪微距，沿透明燃油路径推进至油表，再贴后轮跟随车辆前移；队伍和人物始终作为背景”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。油枪跳停后车主拔枪，车辆压缩后悬向前跟队。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：排队车主看向前方，镜头沿车队向右移动；画面已经具备下一镜的视觉入口——横移运动不停，车队车身逐渐变为左右分屏的两代 Charger。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。油枪跳停后车主拔枪，车辆压缩后悬向前跟队。  
**镜头**：高位广角沿加油车队快速俯冲到油枪微距，顺透明燃油路径推进至油表指针，再贴后轮跟随车辆前移一个车位；结尾从轮毂反光抬升重建整条队伍纵深。
**配音段落**：S05｜镜头15–20｜50秒｜连续录制。
**旁白**：石油危机让大排量时代被迫松开油门。

**H3原声（无旁白、无配乐）**：用远近不同的多台年代化油器发动机怠速、冷却风扇、偶发启动机转动和车辆缓慢前移构成加油站环境；突出油泵电机、机械计量器连续点击、燃油流过软管、油枪锁扣、自动跳枪、油表动作、挡位接合、悬挂吱响，以及车队整体向前挪动一个车位的声音。 声场动态：高位车队环境先是分层远近怠速，俯冲油枪后泵电机、计量点击、软管流动和跳枪进入近场；镜头贴后轮时挡位与悬挂声增强，抬升重建队伍后单车细节减弱，多台发动机恢复为宽阔背景。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：高位车队环境先是分层远近怠速，俯冲油枪后泵电机、计量点击、软管流动和跳枪进入近场；镜头贴后轮时挡位与悬挂声增强，抬升重建队伍后单车细节减弱，多台发动机恢复为宽阔背景。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒历史纪录插画动画，1974 加油站长队，车型和服装符合年代，无现代车。镜头从广角队伍移到模拟油表，人物嘴唇闭合。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the HEMI Orange 1971 Dodge Charger R/T two-door hardtop already depicted waiting in the period fuel queue in <Picture 1>, preserving its pictured body, paint, wheels, lamps, reflections, and current condition.
<Subject 2> is an original tired owner in 1970s casual clothing.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - period bodywork remains consistent.
<Subject 2> (appears in [Shot 1]): fully_preserved - the owner remains silent and secondary.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses subdued 2D documentary illustration with faded 1970s colors and newsprint grain. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] A high wide view establishes the 1974 fuel line for only one second before the camera dives to <Subject 1>'s filler neck. The nozzle locks in; a stylized transparent cutaway shows fuel pulsing through the hose into the tank while the analog gauge rises from empty. The cooling fan turns and the orange 1971 Charger's V8 rocks at a hot idle. When the nozzle clicks off, <Subject 2> removes it without speaking, the car engages gear, the rear suspension compresses, and the Charger rolls one position forward. The camera finishes beside the rotating rear wheel rather than on a waiting person. <Subject 2>'s lips remain closed.
Synchronized diegetic audio: Build the fuel-station environment from several period carbureted engines idling at different distances, cooling fans, occasional starter cranks, and tires creeping forward; foreground the pump's electric motor, mechanical meter clicks, liquid fuel rushing through the hose, nozzle latch, automatic shutoff snap, fuel-gauge movement, selector engagement, suspension creak, and the queue advancing one car length. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Dive from a high wide view along the fuel queue to a nozzle macro, follow the transparent fuel path to the gauge, chase the rear wheel forward one position, then rise in its reflection to rebuild the queue depth. The high view carries layered distant idles, the nozzle dive makes pump motor, meter, hose and shutoff close, rear-wheel tracking raises gear and suspension detail, and the final rise reduces one-car detail back into a broad queue ambience. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the full-frame circular dial becomes the analog fuel gauge inside the fuel-queue car, with its needle falling toward empty. Continuity out: the camera begins a steady rightward move along the queued cars and does not stop at the cut.
overall_soundscape:
Build the fuel-station environment from several period carbureted engines idling at different distances, cooling fans, occasional starter cranks, and tires creeping forward; foreground the pump's electric motor, mechanical meter clicks, liquid fuel rushing through the hose, nozzle latch, automatic shutoff snap, fuel-gauge movement, selector engagement, suspension creak, and the queue advancing one car length. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: The high view carries layered distant idles, the nozzle dive makes pump motor, meter, hose and shutoff close, rear-wheel tracking raises gear and suspension detail, and the final rise reduces one-car detail back into a broad queue ambience. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: The high view carries layered distant idles, the nozzle dive makes pump motor, meter, hose and shutoff close, rear-wheel tracking raises gear and suspension detail, and the final rise reduces one-car detail back into a broad queue ambience. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1971>`：1971 Dodge Charger R/T，HEMI Orange；图中已经包含年代正确的模拟油表与座舱仪表。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 17｜1974 石油危机｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。油枪跳停后车主拔枪，车辆压缩后悬向前跟队。
 镜头执行：
高位广角快速俯冲到油枪微距，沿透明燃油路径推进至油表，再贴后轮跟随车辆前移；队伍和人物始终作为背景。
 制作要求：
9 秒历史纪录插画动画，1974 加油站长队，车型和服装符合年代，无现代车。镜头从广角队伍移到模拟油表，人物嘴唇闭合。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：高位广角沿加油车队快速俯冲到油枪微距，顺透明燃油路径推进至油表指针，再贴后轮跟随车辆前移一个车位；结尾从轮毂反光抬升重建整条队伍纵深。 高位车队环境先是分层远近怠速，俯冲油枪后泵电机、计量点击、软管流动和跳枪进入近场；镜头贴后轮时挡位与悬挂声增强，抬升重建队伍后单车细节减弱，多台发动机恢复为宽阔背景。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
同一个圆形构图变成车内燃油表，指针落向空位

连续性结束：
排队车主看向前方，镜头沿车队向右移动

整体声景：
用远近不同的多台年代化油器发动机怠速、冷却风扇、偶发启动机转动和车辆缓慢前移构成加油站环境；突出油泵电机、机械计量器连续点击、燃油流过软管、油枪锁扣、自动跳枪、油表动作、挡位接合、悬挂吱响，以及车队整体向前挪动一个车位的声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 18｜发福的中年人｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-18` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-18`，建议文件名 `dodge_charger_shot_18_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-18](dodge_charger_2x2_storyboard_prompts.md#board-18)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：排队车主看向前方，镜头沿车队向右移动；画面已经具备下一镜的视觉入口——横移运动不停，车队车身逐渐变为左右分屏的两代 Charger。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。按“中央分割线，两个车辆同步起步但速度反差强烈；右侧跟随更慢”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：右侧 1975 车型停在酒店展台般的灯光下；画面已经具备下一镜的视觉入口——酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。  
**镜头**：左右分屏使用同步移动平台：先以相同轮轴高度追两车起步，随后摄影机在早期车型一侧加速超前、在豪华化车型一侧故意落后；最后通过旋转轮毂匹配跨过中线，形成一快一慢的强烈视差。
**配音段落**：S05｜镜头15–20｜50秒｜连续录制。
**旁白**：到了1975年，它变得更宽大、更柔软；

**H3原声（无旁白、无配乐）**：让左右对比保持独立声道：早期 Charger 一侧拥有敏锐的大排量油门响应、紧实传动接合、后胎短鸣、硬朗悬挂动作和开放排气；后期豪华化车型一侧则是被抑制的排放时代 V8、液力变矩器滑差、迟缓加速、柔软弹簧压缩、车身吱响、沉闷排气和更宽泛的胎噪。 声场动态：左右车辆始终独立声道；摄影机靠近哪一侧，该侧进气、传动和悬挂细节就放大，另一侧随距离和分割遮挡变暗。跨过中线时声像平滑交换，早期车快速掠过产生多普勒，后期车迟缓声保持更久后才衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：左右车辆始终独立声道；摄影机靠近哪一侧，该侧进气、传动和悬挂细节就放大，另一侧随距离和分割遮挡变暗。跨过中线时声像平滑交换，早期车快速掠过产生多普勒，后期车迟缓声保持更久后才衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒 2D 对比动画，左边早期紧绷肌肉车，右边后期更大更软的豪华车型；同一起步动作形成反差，不把车拟人成真人，不做搞笑脸。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the gloss-black 1968 Dodge Charger R/T fully shown on the left half of <Picture 1>, preserving its two-door coke-bottle body, low stance, concealed lamps, and period wheels.
<Subject 2> is the B5 Blue-style metallic-blue 1975 Dodge Charger SE fully shown on the right half of <Picture 1>, preserving its larger two-door personal-luxury body, formal roof, chrome bumpers, and taller stance.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - compact visual tension remains stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - larger scale and softer motion remain readable without anthropomorphic facial features.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the exact split-screen composition and polished cartoon-animation style of <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, the exact shading treatment visible in <Picture 1>, mechanically accurate forms, rich colors, and subtle paper texture. Preserve both distinct vehicles exactly; never morph, merge, swap, or duplicate their components. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] On the left, <Subject 1> launches toward screen right with a firm rear squat and one brief tire chirp. On the right, <Subject 2> begins from the matching position but rolls slowly toward the formal hotel entrance; its softer suspension rises and settles twice. Keep the split line fixed, both wheel centers aligned, and both bodies at equal visual scale. Neither car gains a face or human expression. Synchronized diegetic audio: Keep the comparison in two distinct channels: the early Charger side delivers a sharp big-block throttle response, firm driveline take-up, rear-tire chirp, tight suspension movement, and open exhaust; the later luxury-era side answers with a muted emissions-era V8, torque-converter slip, delayed acceleration, soft spring compression, body creak, subdued exhaust, and broad tire noise. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Move both split-screen cameras at axle height, accelerate ahead on the early-car side and deliberately lag on the luxury side, then cross the divider through a rotating-wheel match for unequal parallax. Each side remains independent; the side approached by the camera gains intake, driveline and suspension detail while the other is filtered by distance and divider, the center crossing swaps stereo, the early car Dopplers away and the slow car lingers. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: continue the same rightward camera movement; queued body panels transform cleanly into the split-screen early Charger and B5 Blue 1975 Charger SE. Continuity out: the B5 Blue 1975 car stops under formal display lighting as vertical hotel columns align with the next auto-show structure.
overall_soundscape:
Keep the comparison in two distinct channels: the early Charger side delivers a sharp big-block throttle response, firm driveline take-up, rear-tire chirp, tight suspension movement, and open exhaust; the later luxury-era side answers with a muted emissions-era V8, torque-converter slip, delayed acceleration, soft spring compression, body creak, subdued exhaust, and broad tire noise. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Each side remains independent; the side approached by the camera gains intake, driveline and suspension detail while the other is filtered by distance and divider, the center crossing swaps stereo, the early car Dopplers away and the slow car lingers. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Each side remains independent; the side approached by the camera gains intake, driveline and suspension detail while the other is filtered by distance and divider, the center crossing swaps stereo, the early car Dopplers away and the slow car lingers. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片左半边已经包含亮黑色1968 Charger R/T，右半边已经包含B5 Blue金属蓝1975 Charger SE，两车的造型、颜色、比例和分屏构图均由该图提供。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 18｜发福的中年人｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。
 镜头执行：
中央分割线，两个车辆同步起步但速度反差强烈；右侧跟随更慢。
 制作要求：
9 秒 2D 对比动画，左边早期紧绷肌肉车，右边后期更大更软的豪华车型；同一起步动作形成反差，不把车拟人成真人，不做搞笑脸。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：左右分屏使用同步移动平台：先以相同轮轴高度追两车起步，随后摄影机在早期车型一侧加速超前、在豪华化车型一侧故意落后；最后通过旋转轮毂匹配跨过中线，形成一快一慢的强烈视差。 左右车辆始终独立声道；摄影机靠近哪一侧，该侧进气、传动和悬挂细节就放大，另一侧随距离和分割遮挡变暗。跨过中线时声像平滑交换，早期车快速掠过产生多普勒，后期车迟缓声保持更久后才衰减。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
横移运动不停，车队车身逐渐变为左右分屏的两代 Charger

连续性结束：
右侧 1975 车型停在酒店展台般的灯光下

整体声景：
让左右对比保持独立声道：早期 Charger 一侧拥有敏锐的大排量油门响应、紧实传动接合、后胎短鸣、硬朗悬挂动作和开放排气；后期豪华化车型一侧则是被抑制的排放时代 V8、液力变矩器滑差、迟缓加速、柔软弹簧压缩、车身吱响、沉闷排气和更宽泛的胎噪。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 19｜八十年代的错位｜10 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-19` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-19`，建议文件名 `dodge_charger_shot_19_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-19](dodge_charger_2x2_storyboard_prompts.md#board-19)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：右侧 1975 车型停在酒店展台般的灯光下；画面已经具备下一镜的视觉入口——酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。按“海报快速上卷后俯冲进横置发动机，沿皮带、变速器和CV轴横移到前轮接地点，再拉远显示前驱车身姿态”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。观众错愕反应压缩为最后0.7秒。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：车迷放下相机，最后一次快门闪光把画面照白；画面已经具备下一镜的视觉入口——白光下降成车库门下的一条光缝，车库随即关闭。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。观众错愕反应压缩为最后0.7秒。  
**镜头**：海报上卷时镜头俯冲进入横置四缸发动机，沿皮带、变速驱动桥和CV轴高速横移至前轮接地点；随后贴前轮绕过车头并快速升高，显露紧凑三门前驱车身与展台环境。
**配音段落**：S05｜镜头15–20｜50秒｜连续录制。
**旁白**：进入八十年代，甚至化作一辆紧凑的前驱掀背车。

**H3原声（无旁白、无配乐）**：用小排量直列四缸的启动机和偏尖的点火声揭示八十年代的错位感，随后突出轻质皮带与冷却风扇、前置变速驱动桥齿轮啮合、等速万向节动作、前驱轮压上展台滚筒、单薄排气脉冲、展台电机、相机快门和荧光灯镇流器嗡声；观众完全安静。 声场动态：海报上卷时纸张和展台声较轻，俯冲发动机后四缸点火、皮带和风扇迅速放大；沿CV轴横移时齿轮与万向节声跨越声场，镜头拉远显示车身后机械高频减弱，荧光灯与展厅混响比例上升。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：海报上卷时纸张和展台声较轻，俯冲发动机后四缸点火、皮带和风扇迅速放大；沿CV轴横移时齿轮与万向节声跨越声场，镜头拉远显示车身后机械高频减弱，荧光灯与展厅混响比例上升。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$10秒 1980 年代车展 2D 动画，经典大车海报揭开后出现紧凑前驱四缸车，观众只用表情反应、不说话；避免嘲讽具体人群。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the deep-blue 1983 Shelby Charger front-wheel-drive three-door hatchback already depicted in <Picture 1>, preserving its pictured silver striping, compact proportions, roofline, wheels, lamps, paint, and current condition without unstable text rendering or classic-Charger body substitution.
<Subject 2> is a small group of original longtime car enthusiasts in period clothing.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - compact front-drive proportions remain stable.
<Subject 2> (appears in [Shot 2]): fully_preserved - the group reacts silently without caricature.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses colorful 1980s semi-realistic 2D illustration animation with geometric display lights and slight VHS grain. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The classic long-hood banner rolls upward in under 0.8 seconds, revealing <Subject 1>, the blue-and-silver 1983 Shelby Charger accelerating on display rollers. A cutaway layer exposes the transverse four-cylinder, rotating belt drive, transaxle, and both front CV shafts. The camera dives through this power path and exits at the front tire contact patch as the front wheels pull against the rollers while the rear wheels merely follow. The compact hatchback rocks forward under front-drive load. <Subject 2>'s confused audience reaction is limited to the final 0.7 seconds and contains no speech. Every visible person's lips remain closed.
Synchronized diegetic audio: Reveal the 1980s mismatch through a small inline-four starter and buzzy ignition, light belt and cooling-fan whir, front transaxle gear mesh, CV-joint articulation, front driven tires loading the display rollers, thin exhaust pulses, electric turntable motor, camera shutters, and fluorescent ballast hum; the audience remains completely silent. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Let the poster roll up as the camera dives into the transverse engine, track quickly along belt, transaxle and CV shaft to the tire patch, orbit the front wheel, then crane up to reveal the compact three-door body. Paper and display sound begin light, four-cylinder firing, belt and fan swell in the engine dive, transaxle and CV detail cross stereo along the shaft, and pulling out reduces mechanical highs while fluorescent and hall reflection gain proportion. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the formal columns become an electric-blue and magenta 1980s auto-show frame; the classic silhouette is now the banner that rolls away. Continuity out: a final camera flash turns the entire frame clean white.
overall_soundscape:
Reveal the 1980s mismatch through a small inline-four starter and buzzy ignition, light belt and cooling-fan whir, front transaxle gear mesh, CV-joint articulation, front driven tires loading the display rollers, thin exhaust pulses, electric turntable motor, camera shutters, and fluorescent ballast hum; the audience remains completely silent. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Paper and display sound begin light, four-cylinder firing, belt and fan swell in the engine dive, transaxle and CV detail cross stereo along the shaft, and pulling out reduces mechanical highs while fluorescent and hall reflection gain proportion. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Paper and display sound begin light, four-cylinder firing, belt and fan swell in the engine dive, transaxle and CV detail cross stereo along the shaft, and pulling out reduces mechanical highs while fluorescent and hall reflection gain proportion. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1983>`：1983 Dodge Shelby Charger L-body，Santa Fe Blue 风格深蓝、银色车身条纹。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 19｜八十年代的错位｜10 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。观众错愕反应压缩为最后0.7秒。
 镜头执行：
海报快速上卷后俯冲进横置发动机，沿皮带、变速器和CV轴横移到前轮接地点，再拉远显示前驱车身姿态。
 制作要求：
10 秒 1980 年代车展 2D 动画，经典大车海报揭开后出现紧凑前驱四缸车，观众只用表情反应、不说话；避免嘲讽具体人群。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：海报上卷时镜头俯冲进入横置四缸发动机，沿皮带、变速驱动桥和CV轴高速横移至前轮接地点；随后贴前轮绕过车头并快速升高，显露紧凑三门前驱车身与展台环境。 海报上卷时纸张和展台声较轻，俯冲发动机后四缸点火、皮带和风扇迅速放大；沿CV轴横移时齿轮与万向节声跨越声场，镜头拉远显示车身后机械高频减弱，荧光灯与展厅混响比例上升。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报

连续性结束：
车迷放下相机，最后一次快门闪光把画面照白

整体声景：
用小排量直列四缸的启动机和偏尖的点火声揭示八十年代的错位感，随后突出轻质皮带与冷却风扇、前置变速驱动桥齿轮啮合、等速万向节动作、前驱轮压上展台滚筒、单薄排气脉冲、展台电机、相机快门和荧光灯镇流器嗡声；观众完全安静。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 20｜沉默二十年｜7 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-20` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-20`，建议文件名 `dodge_charger_shot_20_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-20](dodge_charger_2x2_storyboard_prompts.md#board-20)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：车迷放下相机，最后一次快门闪光把画面照白；画面已经具备下一镜的视觉入口——白光下降成车库门下的一条光缝，车库随即关闭。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.1s＝第一阶段动作：同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下；日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。按“正面同机位保持车库结构稳定，微距推进旋转飞轮并利用零件运动完成时间流逝；结尾从飞轮孔位匹配下一镜亮起的双车灯”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 4.6s＝动作高潮：同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下。日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 6.5–7.0s＝共享边界关键帧：黑暗空车位中，一束光从左向右扫过墙面；画面已经具备下一镜的视觉入口——光束扫到画面中央时，两盏 2006 车型前灯同时点亮。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下。日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。  
**镜头**：镜头跟随车库门下降并进入暗处，绕旋转飞轮做半圈微距轨道，逐圈收紧到轴承和油滴；飞轮将停时穿过孔位拉远到空车位，最后让孔位匹配下一镜双灯。
**配音段落**：S05｜镜头15–20｜50秒｜连续录制。
**旁白**：那个曾震动街道的名字，逐渐失去了熟悉的机械心跳，最终沉默了整整二十年。

**H3原声（无旁白、无配乐）**：让机械声分阶段消失：棘轮扳手和工具落位、液压举升机下降、变速箱空挡滑行、轴承余转、飞轮逐圈减速、单滴机油落下、车库门链条及金属门板闭合，最后只剩封闭车库的通风气流和尘埃落定。 声场动态：工具和门链在镜头靠近时清楚有节奏，车库门合拢后所有高频被金属门过滤；绕飞轮收紧时轴承余转与油滴成为近场焦点，摄影机拉向空车位时飞轮声逐圈减弱，最后只剩远处通风。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：工具和门链在镜头靠近时清楚有节奏，车库门合拢后所有高频被金属门过滤；绕飞轮收紧时轴承余转与油滴成为近场焦点，摄影机拉向空车位时飞轮声逐圈减弱，最后只剩远处通风。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$7秒克制的 2D 时间流逝动画，老车库门关上，日历快速翻页，尘埃堆积，空车位留白；无人物，无多余文字。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is an empty private garage containing a fading chalk-like outline of a classic Charger on the back wall.
summary:
[keyframe completion + reference generation] A 7-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the empty bay and fading outline remain the central motif.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses subdued 2D hand-painted animation with long shadows and fine dust. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] In the matched empty garage of <Subject 1>, a classic Charger powertrain rests on a service lift as a compressed mechanical time-lapse begins. Intake hardware, valvetrain, crankshaft, transmission, and propshaft separate in clean layers and retreat into darkness one after another. The flywheel continues spinning after the other assemblies fade; its speed steadily decays until it stops. Calendar pages and settling dust cross the background only briefly. The static camera then pushes into two circular flywheel openings as a thin beam sweeps across them, preparing the matched pair of headlamps in the next shot. Synchronized diegetic audio: Let machinery fall silent in stages: ratchet clicks and tool placement, hydraulic-lift descent, a gearbox coasting in neutral, bearing whir, flywheel rotation slowing pulse by pulse, one oil drip, garage-door chain and metal slats closing, then only the sealed garage's ventilation draft and settling dust. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Track the descending garage door into darkness, orbit halfway around the spinning flywheel while tightening toward bearing and oil drop, then pass through a flywheel hole and pull back to the empty bay and matching headlamps. Tools and door chain are crisp nearby, the closing metal door filters all highs, bearing coast and oil drop become close during the tightening orbit, then flywheel level falls turn by turn until only distant ventilation remains. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the white camera flash narrows into the bright horizontal gap beneath a closing garage door. Continuity out: after the garage becomes dark, one beam of light sweeps left to right across the empty bay and reaches center frame.
overall_soundscape:
Let machinery fall silent in stages: ratchet clicks and tool placement, hydraulic-lift descent, a gearbox coasting in neutral, bearing whir, flywheel rotation slowing pulse by pulse, one oil drip, garage-door chain and metal slats closing, then only the sealed garage's ventilation draft and settling dust. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Tools and door chain are crisp nearby, the closing metal door filters all highs, bearing coast and oil drop become close during the tightening orbit, then flywheel level falls turn by turn until only distant ventilation remains. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Tools and door chain are crisp nearby, the closing metal door filters all highs, bearing coast and oil drop become close during the tightening orbit, then flywheel level falls turn by turn until only distant ventilation remains. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_1968>`：1968 Dodge Charger R/T 亮黑色，仅用于墙上逐渐消失的经典车轮廓。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 20｜沉默二十年｜7 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下。日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。
 镜头执行：
正面同机位保持车库结构稳定，微距推进旋转飞轮并利用零件运动完成时间流逝；结尾从飞轮孔位匹配下一镜亮起的双车灯。
 制作要求：
8 秒克制的 2D 时间流逝动画，老车库门关上，日历快速翻页，尘埃堆积，空车位留白；无人物，无多余文字。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：镜头跟随车库门下降并进入暗处，绕旋转飞轮做半圈微距轨道，逐圈收紧到轴承和油滴；飞轮将停时穿过孔位拉远到空车位，最后让孔位匹配下一镜双灯。 工具和门链在镜头靠近时清楚有节奏，车库门合拢后所有高频被金属门过滤；绕飞轮收紧时轴承余转与油滴成为近场焦点，摄影机拉向空车位时飞轮声逐圈减弱，最后只剩远处通风。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
白光下降成车库门下的一条光缝，车库随即关闭

连续性结束：
黑暗空车位中，一束光从左向右扫过墙面

整体声景：
让机械声分阶段消失：棘轮扳手和工具落位、液压举升机下降、变速箱空挡滑行、轴承余转、飞轮逐圈减速、单滴机油落下、车库门链条及金属门板闭合，最后只剩封闭车库的通风气流和尘埃落定。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 21｜2006，V8 复活｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-21` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-21`，建议文件名 `dodge_charger_shot_21_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-21](dodge_charger_2x2_storyboard_prompts.md#board-21)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：黑暗空车位中，一束光从左向右扫过墙面；画面已经具备下一镜的视觉入口——光束扫到画面中央时，两盏 2006 车型前灯同时点亮。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。按“正面静止承接上一镜，点火后缓慢后拉，让车完整出现”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：2006 车型驶到阳光中，摄影机恰好落在完整左侧面；画面已经具备下一镜的视觉入口——下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。  
**镜头**：同机位只保持最初半秒承接空车库；双灯点亮后摄影机被启动震动推动后退，快速拉远呈现完整2006车身并环绕到左前轮，随后贴后轮低机位追拍车辆冲向日光。
**配音段落**：S06｜镜头21｜9秒｜独立起句，结尾接V8点火声。
**旁白**：直到2006年——两盏车灯在黑暗车库中同时亮起。

**H3原声（无旁白、无配乐）**：让 2006 年的复活一听即明：燃油系统预供、启动继电器与齿轮转动、6.1 升 HEMI 点火后进入深沉冷怠速、附件皮带旋转、双排气脉冲在空车库中宽阔回荡、自动挡定位、传动接合、车库门链条，以及后轮滚向日光的声音。 声场动态：双灯点亮时继电器和燃油预供从安静中突显，摄影机被点火震动推远时6.1 HEMI先在车库内形成强混响；车辆驶向日光后排气和胎噪跨越门洞产生滤波变化，贴后轮时再次增强，远去后开放空间声逐渐变小。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：双灯点亮时继电器和燃油预供从安静中突显，摄影机被点火震动推远时6.1 HEMI先在车库内形成强混响；车辆驶向日光后排气和胎噪跨越门洞产生滤波变化，贴后轮时再次增强，远去后开放空间声逐渐变小。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒二维复活动画，空车库黑暗中车灯点亮，2006 四门肌肉轿车启动驶出，车身机械振动轻微真实，不与现代参考图完全相同。年份“2006”短暂出现。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the TorRed 2006 Dodge Charger SRT8 four-door sedan already depicted in <Picture 1>, preserving its pictured rear-drive proportions, long hood, high beltline, wheels, lamps, paint, reflections, and condition; do not replace it with a later wide-body generation.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the 2006 four-door geometry stays stable and era-appropriate.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses polished semi-realistic 2D illustration animation with strong shadow-to-light contrast. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The empty garage from the prior visual is black until two headlamps ignite. <Subject 1> becomes visible as the camera pulls out slowly: four doors, long hood, and rear-drive stance are clear. The engine catches, sending one subtle mechanical shiver through the hood and mirrors. The clean text "2006" appears briefly. The garage door rises and <Subject 1> drives toward warm daylight, never changing shape. No on-screen speaker appears.
Synchronized diegetic audio: Make the 2006 return unmistakable: fuel-system prime, starter-solenoid clack and pinion crank, the 6.1-liter HEMI catching into a deep cold idle, accessory-belt whir, broad twin-exhaust pulses reverberating through the empty garage, automatic-selector detent, driveline take-up, garage-door chain, and rear tires rolling into daylight. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Hold the matched empty-bay angle for only half a second, let ignition vibration push the camera backward to reveal the full 2006 car, arc to the left-front wheel, then chase the rear wheel into daylight. Relay and fuel prime emerge from silence, the 6.1 HEMI blooms into garage reverberation as ignition pushes the camera back, the doorway reshapes exhaust and tires, rear-wheel proximity raises them again, and open-air departure weakens the whole car. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: when the sweeping beam reaches center frame, it becomes the two headlamps of the TorRed 2006 Charger switching on in the same dark garage. Continuity out: the red car drives into daylight and the camera settles into a complete left-side profile.
overall_soundscape:
Make the 2006 return unmistakable: fuel-system prime, starter-solenoid clack and pinion crank, the 6.1-liter HEMI catching into a deep cold idle, accessory-belt whir, broad twin-exhaust pulses reverberating through the empty garage, automatic-selector detent, driveline take-up, garage-door chain, and rear tires rolling into daylight. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Relay and fuel prime emerge from silence, the 6.1 HEMI blooms into garage reverberation as ignition pushes the camera back, the doorway reshapes exhaust and tires, rear-wheel proximity raises them again, and open-air departure weakens the whole car. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Relay and fuel prime emerge from silence, the 6.1 HEMI blooms into garage reverberation as ignition pushes the camera back, the doorway reshapes exhaust and tires, rear-wheel proximity raises them again, and open-air departure weakens the whole car. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_2006>`：2006 Dodge Charger SRT8，TorRed 风格鲜红、深色五辐轮毂。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 21｜2006，V8 复活｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。
 镜头执行：
正面静止承接上一镜，点火后缓慢后拉，让车完整出现。
 制作要求：
10 秒二维复活动画，空车库黑暗中车灯点亮，2006 四门肌肉轿车启动驶出，车身机械振动轻微真实，不与现代参考图完全相同。年份“2006”短暂出现。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：同机位只保持最初半秒承接空车库；双灯点亮后摄影机被启动震动推动后退，快速拉出完整2006车身并绕到左前轮，随后贴后轮跟随车辆冲向日光。 双灯点亮时继电器和燃油预供从安静中突显，摄影机被点火震动推远时6.1 HEMI先在车库内形成强混响；车辆驶向日光后排气和胎噪跨越门洞产生滤波变化，贴后轮时再次增强，远去后开放空间声逐渐变小。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
光束扫到画面中央时，两盏 2006 车型前灯同时点亮

连续性结束：
2006 车型驶到阳光中，摄影机恰好落在完整左侧面

整体声景：
让 2006 年的复活一听即明：燃油系统预供、启动继电器与齿轮转动、6.1 升 HEMI 点火后进入深沉冷怠速、附件皮带旋转、双排气脉冲在空车库中宽阔回荡、自动挡定位、传动接合、车库门链条，以及后轮滚向日光的声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 22｜四门争议｜6 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-22` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-22`，建议文件名 `dodge_charger_shot_22_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-22](dodge_charger_2x2_storyboard_prompts.md#board-22)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：2006 车型驶到阳光中，摄影机恰好落在完整左侧面；画面已经具备下一镜的视觉入口——下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 1.8s＝第一阶段动作：TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。按“纯侧面快速追随门锁节奏，微距穿过锁舌和B柱后落到传动轴与后轮，最终低位跟拍车辆向右起步”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 3.9s＝动作高潮：TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。1968双门剪影只在背景保持1秒对照后被尾烟擦除。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 5.5–6.0s＝共享边界关键帧：后门轮廓高亮，镜头推近后门把手；画面已经具备下一镜的视觉入口——同一个把手被父亲拉开，背景自然变成郊区住宅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。1968双门剪影只在背景保持1秒对照后被尾烟擦除。  
**镜头**：纯侧面滑轨按四次门锁节奏逐门推进，微距穿过锁舌和B柱后下潜到传动轴、差速器与后轮；发动机加载时镜头沿后悬挂抬起，再以低位并行追拍车辆起步。
**配音段落**：S07｜镜头22–24｜23秒｜连续录制。
**旁白**：V8重新点火，Charger以四门轿车的姿态归来。有人质疑它不再纯粹，

**H3原声（无旁白、无配乐）**：以四次彼此分明的车门锁扣声作为开场节奏，每次都保留锁舌进入锁扣的细节；随后接启动机、6.1 升 HEMI 点火、液力变矩器加载、传动轴与差速器旋转、后悬挂下沉、驱动轮咬地，以及四门车离开双门剪影时密集有力的排气脉冲。 声场动态：四次锁扣随镜头逐门推进形成清晰左右节奏；下潜传动轴后液力变矩器、轴和差速器进入近场并逐级增大，镜头抬到后轮起步时排气与胎噪从左向右掠过，车辆拉开距离后自然衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：四次锁扣随镜头逐门推进形成清晰左右节奏；下潜传动轴后液力变矩器、轴和差速器进入近场并逐级增大，镜头抬到后轮起步时排气与胎噪从左向右掠过，车辆拉开距离后自然衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$6秒 2D 设计分析动画，2006 四门侧面稳定，四门轮廓逐一高亮，背后双门剪影对比；不生成争吵人群或文字评论。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the vivid TorRed-style 2006 Dodge Charger SRT8 in the foreground of <Picture 1>, shown in exact side profile with four clearly separated doors and stable handles.
<Subject 2> is the translucent gloss-black 1968 Dodge Charger R/T two-door side silhouette already positioned behind <Subject 1> in <Picture 1> for proportion comparison.
summary:
[keyframe completion + reference generation] A 6-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - four-door layout and body proportions remain exact.
<Subject 2> (appears in [Shot 1]): weak_reference - only the classic two-door silhouette is retained.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the polished 2D cartoon design-comparison composition in <Picture 1>. Preserve the TorRed four-door car and the translucent gloss-black two-door silhouette as two independent layers; do not morph them or exchange doors, rooflines, wheels, or body panels. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] In exact side profile, <Subject 1>'s four doors close in a rapid piston-like sequence. Brief cutaway inserts show each latch tongue entering its striker without changing the body seams. When the fourth latch locks, the HEMI fires, the propshaft rotates, the rear suspension squats, and the TorRed four-door car launches toward screen right. <Subject 2>, the black 1968 two-door silhouette, remains behind for only one second as a comparison layer before the moving red car's exhaust haze wipes it away. The camera follows the latch rhythm, dives beneath the sill to the driveline, and exits beside the driven rear wheel. No human is visible.
Synchronized diegetic audio: Use four separate door-latch clacks as the opening rhythm, each with latch tongue and striker detail; follow with starter engagement, 6.1-liter HEMI ignition, torque-converter load, propshaft and differential rotation, rear-suspension squat, driven-tire bite, and a dense exhaust pulse as the four-door car leaves the comparison silhouette. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Track the side profile door by door to four lock beats, pass macro through latch and B-pillar, dive to propshaft, differential and rear wheel, rise with rear-suspension squat, then follow the launch low and parallel. Four latch strikes create a moving stereo rhythm, torque converter, shaft and differential rise during the underbody dive, exhaust and tire pass left to right at launch, then all drivetrain layers weaken with vehicle distance. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: preserve the TorRed 2006 car at the same size and exact left-side profile while the real background simplifies into a dark design studio. Continuity out: the camera pushes toward the illuminated rear-door handle until it fills the central composition.
overall_soundscape:
Use four separate door-latch clacks as the opening rhythm, each with latch tongue and striker detail; follow with starter engagement, 6.1-liter HEMI ignition, torque-converter load, propshaft and differential rotation, rear-suspension squat, driven-tire bite, and a dense exhaust pulse as the four-door car leaves the comparison silhouette. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Four latch strikes create a moving stereo rhythm, torque converter, shaft and differential rise during the underbody dive, exhaust and tire pass left to right at launch, then all drivetrain layers weaken with vehicle distance. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Four latch strikes create a moving stereo rhythm, torque converter, shaft and differential rise during the underbody dive, exhaust and tire pass left to right at launch, then all drivetrain layers weaken with vehicle distance. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片中已经包含TorRed红色2006四门Charger完整侧面，以及后方亮黑色1968双门Charger半透明侧面剪影。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 22｜四门争议｜6 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。1968双门剪影只在背景保持1秒对照后被尾烟擦除。
 镜头执行：
纯侧面快速追随门锁节奏，微距穿过锁舌和B柱后落到传动轴与后轮，最终低位跟拍车辆向右起步。
 制作要求：
9 秒 2D 设计分析动画，2006 四门侧面稳定，四门轮廓逐一高亮，背后双门剪影对比；不生成争吵人群或文字评论。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：纯侧面滑轨按四次门锁节奏逐门推进，微距穿过锁舌和B柱后下潜到传动轴、差速器与后轮；发动机加载时镜头沿后悬挂抬起，再以低位并行追拍车辆起步。 四次锁扣随镜头逐门推进形成清晰左右节奏；下潜传动轴后液力变矩器、轴和差速器进入近场并逐级增大，镜头抬到后轮起步时排气与胎噪从左向右掠过，车辆拉开距离后自然衰减。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚

连续性结束：
后门轮廓高亮，镜头推近后门把手

整体声景：
以四次彼此分明的车门锁扣声作为开场节奏，每次都保留锁舌进入锁扣的细节；随后接启动机、6.1 升 HEMI 点火、液力变矩器加载、传动轴与差速器旋转、后悬挂下沉、驱动轮咬地，以及四门车离开双门剪影时密集有力的排气脉冲。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 23｜热血与生活｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-23` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-23`，建议文件名 `dodge_charger_shot_23_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-23](dodge_charger_2x2_storyboard_prompts.md#board-23)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：后门轮廓高亮，镜头推近后门把手；画面已经具备下一镜的视觉入口——同一个把手被父亲拉开，背景自然变成郊区住宅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。按“卡扣微距通过金属锁止声匹配到排挡与传动轴，随后20mm贴后轮并行跟拍，再从悬挂上抬到稳定车厢”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。外部轮胎、悬挂压缩与换挡动作占主要篇幅，车内孩子与父亲只显示稳定坐姿和掠过窗景。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：家庭车辆平稳行驶，侧窗反射掠过一块蓝天；画面已经具备下一镜的视觉入口——蓝色反射变成高速公路后视镜天空，警车从镜中出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。外部轮胎、悬挂压缩与换挡动作占主要篇幅，车内孩子与父亲只显示稳定坐姿和掠过窗景。  
**镜头**：从儿童座椅卡扣微距随车门关闭弧线转入排挡，镜头下潜到传动轴和后悬挂，再贴后轮并行追车；车辆加速后摄影机沿C柱升入车厢，稳定观察后排与外部速度视差。
**配音段落**：S07｜镜头22–24｜23秒｜连续录制。
**旁白**：可四扇车门合拢的声音，也意味着热血终于能够装下生活：

**H3原声（无旁白、无配乐）**：家庭场景不生成人声，同时突出儿童座椅插扣和安全带棘轮、后门铰链及锁扣、点火与 6.1 升 HEMI 怠速、挡杆定位、平顺的液力变矩器接合、舒缓悬挂压缩、稳定胎噪、被座舱抑制的低频发动机震动、空调气流和道路风声。 声场动态：卡扣、安全带和门锁在微距阶段清脆靠前，进入传动与后轮后发动机、变矩器、悬挂和胎噪增大；摄影机升入车厢时玻璃和内饰压低外部高频，只保留稳定低频与空调，车辆远离外景声源时整体渐弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：卡扣、安全带和门锁在微距阶段清脆靠前，进入传动与后轮后发动机、变矩器、悬挂和胎噪增大；摄影机升入车厢时玻璃和内饰压低外部高频，只保留稳定低频与空调，车辆远离外景声源时整体渐弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒温暖 2D 动画，原创父亲正确固定儿童座椅并关门，孩子已安全扣好；车辆平稳行驶，不烧胎不超速。2006 四门造型一致，人物不说话。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the TorRed 2006 Dodge Charger SRT8 four-door sedan already depicted in <Picture 1>, preserving its pictured body, four door openings, paint, wheels, lamps, cabin, reflections, and current condition.
<Subject 2> is an original young father in casual clothing.
<Subject 3> is a securely installed child safety seat with a properly restrained child.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - body, doors, and cabin remain stable.
<Subject 2> (appears in [Shot 1], [Shot 2]): fully_preserved - the father performs safe, ordinary actions and stays silent.
<Subject 3> (appears in [Shot 1], [Shot 3]): fully_preserved - the seat and restraint remain correctly positioned.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses warm semi-realistic 2D illustration animation in a quiet suburban morning. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The family setup is compressed into the first 1.5 seconds: <Subject 2> locks <Subject 3> into place, tugs the harness once, and closes the rear door. A match cut links the buckle click to the gear selector engaging. The remainder is automotive motion: <Subject 1>'s driveline loads, the rear suspension compresses smoothly, and the TorRed 2006 Charger accelerates along a closed scenic road. A 20mm wheel-level camera tracks the rotating rear tire, rises through the working suspension, and reveals a stable cabin with the father focused ahead and the child watching scenery pass. No burnout or unsafe speed occurs. All visible lips remain closed.
Synchronized diegetic audio: Keep the family scene free of voices while foregrounding the child-seat buckle and harness ratchet, rear-door hinge and latch, ignition and 6.1-liter HEMI idle, selector detent, smooth torque-converter take-up, compliant suspension compression, steady tire hum, subdued cabin bass vibration, ventilation airflow, and passing-road wind. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Follow the child-seat latch into the closing-door arc and shifter, dive beneath to driveline and rear suspension, chase beside the rear wheel, then crane up the C-pillar into the stable cabin against exterior parallax. Latch, belt ratchet and door lock are crisp in macro, engine, converter, suspension and tires rise beneath the car, cabin entry filters exterior highs into steady low vibration and HVAC, and exterior road layers weaken as distance grows. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: a father hand grasps the exact illuminated rear-door handle from the previous shot and opens the TorRed car rear door in a suburban driveway. Continuity out: while the family car cruises right, a blue-sky reflection sweeps across the side window and fills the frame.
overall_soundscape:
Keep the family scene free of voices while foregrounding the child-seat buckle and harness ratchet, rear-door hinge and latch, ignition and 6.1-liter HEMI idle, selector detent, smooth torque-converter take-up, compliant suspension compression, steady tire hum, subdued cabin bass vibration, ventilation airflow, and passing-road wind. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Latch, belt ratchet and door lock are crisp in macro, engine, converter, suspension and tires rise beneath the car, cabin entry filters exterior highs into steady low vibration and HVAC, and exterior road layers weaken as distance grows. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Latch, belt ratchet and door lock are crisp in macro, engine, converter, suspension and tires rise beneath the car, cabin entry filters exterior highs into steady low vibration and HVAC, and exterior road layers weaken as distance grows. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_2006>`：2006 Dodge Charger SRT8，TorRed 风格鲜红；图中已经包含后排与儿童座椅空间结构。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 23｜热血与生活｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。外部轮胎、悬挂压缩与换挡动作占主要篇幅，车内孩子与父亲只显示稳定坐姿和掠过窗景。
 镜头执行：
卡扣微距通过金属锁止声匹配到排挡与传动轴，随后20mm贴后轮并行跟拍，再从悬挂上抬到稳定车厢。
 制作要求：
10 秒温暖 2D 动画，原创父亲正确固定儿童座椅并关门，孩子已安全扣好；车辆平稳行驶，不烧胎不超速。2006 四门造型一致，人物不说话。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：从儿童座椅卡扣微距随车门关闭弧线转入排挡，镜头下潜到传动轴和后悬挂，再贴后轮并行追车；车辆加速后摄影机沿C柱升入车厢，稳定观察后排与外部速度视差。 卡扣、安全带和门锁在微距阶段清脆靠前，进入传动与后轮后发动机、变矩器、悬挂和胎噪增大；摄影机升入车厢时玻璃和内饰压低外部高频，只保留稳定低频与空调，车辆远离外景声源时整体渐弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
同一个把手被父亲拉开，背景自然变成郊区住宅

连续性结束：
家庭车辆平稳行驶，侧窗反射掠过一块蓝天

整体声景：
家庭场景不生成人声，同时突出儿童座椅插扣和安全带棘轮、后门铰链及锁扣、点火与 6.1 升 HEMI 怠速、挡杆定位、平顺的液力变矩器接合、舒缓悬挂压缩、稳定胎噪、被座舱抑制的低频发动机震动、空调气流和道路风声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 24｜后视镜里的警车｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-24` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-24`，建议文件名 `dodge_charger_shot_24_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-24](dodge_charger_2x2_storyboard_prompts.md#board-24)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：家庭车辆平稳行驶，侧窗反射掠过一块蓝天；画面已经具备下一镜的视觉入口——蓝色反射变成高速公路后视镜天空，警车从镜中出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。按“85mm后视镜压缩视角迅速匹配切到油门连杆、节气门、制动卡钳和速度表，最后回到镜中警车占满画面”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。人物情绪取消，全部用脚、机构和仪表的因果动作表现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：速度表针下降，红色指针停在安全速度；画面已经具备下一镜的视觉入口——红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。人物情绪取消，全部用脚、机构和仪表的因果动作表现。  
**镜头**：85mm后视镜压缩视角快速推近警车，随后一次连续甩镜进入油门连杆、制动踏板、液压管路和卡钳微距；镜头沿旋转制动盘退回座舱，再拉焦回镜中占满画面的警车。
**配音段落**：S07｜镜头22–24｜23秒｜前半句收尾，后半镜保留警车与制动原声。
**旁白**：它可以冲出车库，也可以安稳地载着家人驶向远方。

**H3原声（无旁白、无配乐）**：先保持稳定的高速胎噪与风声，再随着前车驾驶员收油清楚降低：节气门关闭、进排气压力回落、制动踏板铰链动作、液压传到卡钳、刹车片摩擦仍在旋转的制动盘，车速逐步下降；后方警用 Charger 保留克制的 V8 与胎噪，绝不出现警笛、无线电或人声。 声场动态：镜头推近后视镜时后方警车V8和胎噪由远及近放大但仍被玻璃滤波；甩入制动机构后踏板、液压、卡钳和盘片摩擦逐点成为近场节拍，回到镜中时制动使前车风噪下降，而后车声压继续逼近。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：镜头推近后视镜时后方警车V8和胎噪由远及近放大但仍被玻璃滤波；甩入制动机构后踏板、液压、卡钳和盘片摩擦逐点成为近场节拍，回到镜中时制动使前车风噪下降，而后车声压继续逼近。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒 2D 公路动画，现代黑色警车造型参考 `<Picture 1>`，只靠近不追逐；驾驶员安全松油门，速度表下降，警灯未必开启。人物保持安静。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door highway-patrol vehicle already depicted in <Picture 1>, preserving its pictured restrained black-over-F8-Green police treatment, body geometry, wheels, red calipers, lamps, roof equipment, reflections, and current condition.
<Subject 2> is an unseen ordinary driver's shoe and lower leg.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): partially_preserved - reference geometry remains while patrol livery and equipment are added.
<Subject 2> (appears in [Shot 2]): fully_preserved - the foot safely lifts from the accelerator.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses clean semi-realistic 2D illustration animation with bright interstate light and restrained motion. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1> grows steadily larger in the rear-view mirror. The sequence immediately turns mechanical: <Subject 2>'s foot lifts from the accelerator, a matched cut shows the throttle blade closing, then light brake-pedal travel sends hydraulic pressure to a caliper squeezing a still-rotating rotor. The analog speedometer needle drops as road speed bleeds away. An 85mm compressed mirror view returns for the final beat with the police Charger filling more of the glass but maintaining a legal lane and no active pursuit. No face or emotional reaction interrupts the control-to-mechanism cause-and-effect chain. No face or speaking mouth is shown.
Synchronized diegetic audio: Begin with steady highway tire and wind noise, then clearly reduce them as the lead driver's foot lifts: throttle blade closes, intake and exhaust pressure fall, brake-pedal hinge moves, hydraulic pressure reaches the calipers, pads scrub the rotating rotors, and road speed decays; retain the police Charger's restrained V8 and tire spray behind, with no siren, radio, or voice. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Push into the 85mm mirror image, whip continuously through throttle, brake pedal, hydraulic line and caliper, retreat along the rotating disc into the cabin, then rack focus back to the police car filling the mirror. The rear police V8 and tire sound grow through glass as the mirror push closes distance, brake pedal, hydraulic, caliper and rotor become close rhythmic accents during the whip, then reduced speed lowers front-car wind while the rear-car pressure keeps rising. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the blue window reflection becomes blue sky inside a highway rear-view mirror; the black patrol version of the F8 Green wide-body car approaches behind. Continuity out: the red speedometer needle lowers and holds at a safe speed, centered against a dark dial.
overall_soundscape:
Begin with steady highway tire and wind noise, then clearly reduce them as the lead driver's foot lifts: throttle blade closes, intake and exhaust pressure fall, brake-pedal hinge moves, hydraulic pressure reaches the calipers, pads scrub the rotating rotors, and road speed decays; retain the police Charger's restrained V8 and tire spray behind, with no siren, radio, or voice. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: The rear police V8 and tire sound grow through glass as the mirror push closes distance, brake pedal, hydraulic, caliper and rotor become close rhythmic accents during the whip, then reduced speed lowers front-car wind while the rear-car pressure keeps rising. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: The rear police V8 and tire sound grow through glass as the mirror push closes distance, brake pedal, hydraulic, caliper and rotor become close rhythmic accents during the whip, then reduced speed lowers front-car wind while the rear-car pressure keeps rising. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深绿；图中已经包含黑色高速巡警涂装。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 24｜后视镜里的警车｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。人物情绪取消，全部用脚、机构和仪表的因果动作表现。
 镜头执行：
85mm后视镜压缩视角迅速匹配切到油门连杆、节气门、制动卡钳和速度表，最后回到镜中警车占满画面。
 制作要求：
9 秒 2D 公路动画，现代黑色警车造型参考 `<Picture 1>`，只靠近不追逐；驾驶员安全松油门，速度表下降，警灯未必开启。人物保持安静，音轨不生成人声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：85mm后视镜压缩视角快速推近警车，随后一次连续甩镜进入油门连杆、制动踏板、液压管路和卡钳微距；镜头沿旋转制动盘退回座舱，再拉焦回镜中占满画面的警车。 镜头推近后视镜时后方警车V8和胎噪由远及近放大但仍被玻璃滤波；甩入制动机构后踏板、液压、卡钳和盘片摩擦逐点成为近场节拍，回到镜中时制动使前车风噪下降，而后车声压继续逼近。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
蓝色反射变成高速公路后视镜天空，警车从镜中出现

连续性结束：
速度表针下降，红色指针停在安全速度

整体声景：
先保持稳定的高速胎噪与风声，再随着前车驾驶员收油清楚降低：节气门关闭、进排气压力回落、制动踏板铰链动作、液压传到卡钳、刹车片摩擦仍在旋转的制动盘，车速逐步下降；后方警用 Charger 保留克制的 V8 与胎噪，绝不出现警笛、无线电或人声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 25｜夜色宽体｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-25` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-25`，建议文件名 `dodge_charger_shot_25_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-25](dodge_charger_2x2_storyboard_prompts.md#board-25)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：速度表针下降，红色指针停在安全速度；画面已经具备下一镜的视觉入口——红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。按“20mm超低机位从前轮开始贴地并行追车，红卡钳保持固定而轮毂旋转；镜头沿车侧加速环绕到车尾，跟随尾灯和双排气冲下坡道”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：环绕至车尾，贯穿尾灯完全点亮，车辆准备起步；画面已经具备下一镜的视觉入口——尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。  
**镜头**：20mm超低机位贴前轮并行，红卡钳固定而轮毂高速旋转；摄影机沿宽体侧面加速超车、绕至车尾贴贯穿尾灯与双排气，再俯冲跟随车辆冲下停车楼坡道。
**配音段落**：S08｜镜头25–27｜26秒｜连续录制。
**旁白**：随后，地狱猫挣脱锁链。机械增压器疯狂吞入空气，

**H3原声（无旁白、无配乐）**：突出 2021 Hellcat 的燃油预供、启动机、6.2 升机械增压 HEMI 点火、密集低怠速、增压器齿轮与皮带运转、推动混凝土结构震动的排气脉冲、挡位接合、轮胎压过坡道、悬挂受力、逐渐增强的进气，以及被停车楼混响塑形的深沉排气上扬。 声场动态：启动阶段近场机械增压HEMI、皮带和排气在停车楼混响中逐步放大；贴轮并行时胎噪与卡钳声靠前，绕到车尾时排气达到最宽最强，冲下坡道产生墙面反射和多普勒，驶出后混响缩短并随距离减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：启动阶段近场机械增压HEMI、皮带和排气在停车楼混响中逐步放大；贴轮并行时胎噪与卡钳声靠前，绕到车尾时排气达到最宽最强，冲下坡道产生墙面反射和多普勒，驶出后混响缩短并随距离减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒高质量 2D 手绘展示，严格参考灰色现代四门三视图，宽体、轮毂、红卡钳、尾灯全部一致；停车楼慢速 180 度环绕，车静止，灯光扫过，禁止车身变形。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the F8-Green 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door sedan already depicted in <Picture 1>, preserving its exact pictured stance, fender width, hood vents, wheels, red calipers, four-door seams, spoiler, lamps, reflections, and current condition.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - all reference geometry, grey paint, wheels, brakes, and lamp signature remain unchanged.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video closely matches <Picture 1>'s polished semi-realistic hand-drawn 2D illustration style, with clean dark outlines, controlled grey shading, and stable mechanical geometry. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1> fires its supercharged V8 in the shadowed parking structure, sending a controlled tremor through the hood and mirrors. The deep-green wide-body car engages gear and begins rolling. A 20mm ultra-low camera tracks beside the rotating front wheel while the red caliper remains fixed and mechanically coherent; sequential ceiling lights race across the arch, four-door flank, and rear haunch. The rear suspension then squats, the full-width tail lamp illuminates, and the car accelerates toward screen right down the ramp. The camera completes its arc while moving with the car rather than orbiting a stationary display object. No person is visible.
Synchronized diegetic audio: Foreground the 2021 Hellcat's fuel prime, starter crank, 6.2-liter supercharged HEMI ignition, dense low idle, supercharger gear and belt whir, exhaust pulses shaking the concrete structure, selector engagement, tire tread on the ramp, suspension loading, rising induction, and a deep exhaust surge shaped by parking-garage echoes. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Track at 20mm beside the front wheel, accelerate along the widebody flank, overtake and orbit to the continuous rear lamp and exhausts, then dive behind the car down the parking ramp. Supercharged HEMI, belt and exhaust build in parking-structure reverberation, tire and caliper lead beside the wheel, exhaust is widest and strongest at the tail, ramp walls create moving reflection and Doppler, and outdoor departure shortens and weakens the reverb. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the centered red speedometer needle becomes a short red ceiling-light reflection inside a cyan-lit parking structure, then sweeps onto the F8 Green car. Continuity out: the rear lamp illuminates completely and its red horizontal light wipes across the frame.
overall_soundscape:
Foreground the 2021 Hellcat's fuel prime, starter crank, 6.2-liter supercharged HEMI ignition, dense low idle, supercharger gear and belt whir, exhaust pulses shaking the concrete structure, selector engagement, tire tread on the ramp, suspension loading, rising induction, and a deep exhaust surge shaped by parking-garage echoes. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Supercharged HEMI, belt and exhaust build in parking-structure reverberation, tire and caliper lead beside the wheel, exhaust is widest and strongest at the tail, ramp walls create moving reflection and Doppler, and outdoor departure shortens and weakens the reverb. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Supercharged HEMI, belt and exhaust build in parking-structure reverberation, tire and caliper lead beside the wheel, exhaust is widest and strongest at the tail, ramp walls create moving reflection and Doppler, and outdoor departure shortens and weakens the reverb. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深金属绿、红卡钳。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 25｜夜色宽体｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。
 镜头执行：
20mm超低机位从前轮开始贴地并行追车，红卡钳保持固定而轮毂旋转；镜头沿车侧加速环绕到车尾，跟随尾灯和双排气冲下坡道。
 制作要求：
10 秒高质量 2D 手绘展示，严格参考灰色现代四门三视图，宽体、轮毂、红卡钳、尾灯全部一致；停车楼慢速 180 度环绕，车静止，灯光扫过，禁止车身变形。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：20mm超低机位贴前轮并行，红卡钳固定而轮毂高速旋转；摄影机沿宽体侧面加速超车、绕至车尾贴贯穿尾灯与双排气，再俯冲跟随车辆冲下停车楼坡道。 启动阶段近场机械增压HEMI、皮带和排气在停车楼混响中逐步放大；贴轮并行时胎噪与卡钳声靠前，绕到车尾时排气达到最宽最强，冲下坡道产生墙面反射和多普勒，驶出后混响缩短并随距离减弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车

连续性结束：
环绕至车尾，贯穿尾灯完全点亮，车辆准备起步

整体声景：
突出 2021 Hellcat 的燃油预供、启动机、6.2 升机械增压 HEMI 点火、密集低怠速、增压器齿轮与皮带运转、推动混凝土结构震动的排气脉冲、挡位接合、轮胎压过坡道、悬挂受力、逐渐增强的进气，以及被停车楼混响塑形的深沉排气上扬。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 26｜地狱猫释放｜9 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-26` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-26`，建议文件名 `dodge_charger_shot_26_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-26](dodge_charger_2x2_storyboard_prompts.md#board-26)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：环绕至车尾，贯穿尾灯完全点亮，车辆准备起步；画面已经具备下一镜的视觉入口——尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。按“侧面高速跟拍，切驾驶员胸前加速压迫感，再切终点远景”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：车辆冲过终点，速度图形的白色刻度拉成竖直线；画面已经具备下一镜的视觉入口——竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。  
**镜头**：从后胎与起跑线超近景开始，摄影机随弹射下沉后贴侧面高速追车，短暂穿入座舱表现加速压迫，再从车顶冲出升至终点上空；越线后回落到尾部看车辆拉远。
**配音段落**：S08｜镜头25–27｜26秒｜连续录制。
**旁白**：后悬下沉，宽胎咬住地面，近八百匹马力在直线上彻底释放。

**H3原声（无旁白、无配乐）**：让封闭测试道弹射呈现压倒性的机械层次：6.2 升机械增压 HEMI 燃烧、增压器尖啸、进气咆哮、排气压力、液力变矩器和传动轴加载、差速器扭转、后胎跳动与短促尖叫、悬挂下沉、两次强硬自动升挡、急剧增强的风噪，以及终点计时门硬件声。 声场动态：起跑贴后胎时增压器、V8、传动加载和轮胎跳动达到近场峰值；摄影机并行后声像快速横移并随升挡形成节奏，进入座舱时外部声被滤波但低频压迫增强，升空越线后高频与细节随车辆拉远逐渐消失。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：起跑贴后胎时增压器、V8、传动加载和轮胎跳动达到近场峰值；摄影机并行后声像快速横移并随升挡形成节奏，进入座舱时外部声被滤波但低频压迫增强，升空越线后高频与细节随车辆拉远逐渐消失。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$9秒封闭测试场动画，现代灰色宽体车严格参考图片，专业测试员系安全带、直线弹射，车辆不飞起、不蛇形。图形界面简洁无乱码；引擎与机械增压声突出。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the F8-Green 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door sedan already depicted in <Picture 1>, preserving its exact pictured exterior geometry, paint, wheels, red calipers, lamps, four-door construction, reflections, and current condition.
<Subject 2> is an original professional test driver wearing a helmet and secured harness.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - reference shape and components remain coherent under acceleration.
<Subject 2> (appears in [Shot 2]): fully_preserved - safety equipment and body position remain correct.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses dynamic semi-realistic 2D automotive illustration animation on a clearly marked closed test strip. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] <Subject 1> launches in perfect side profile; the rear squats, the front rises slightly, and a thin smoke ribbon remains at the start line. The camera tracks right at fast speed while the body stays rigid and wheels remain circular. [Shot 2] At 00:04.000, a cockpit close-up shows <Subject 2> pressed into the seat with both hands steady and lips closed. [Shot 3] At 00:06.000, a long telephoto view shows the car rapidly shrinking toward the timing gantry. Abstract gauge ticks rise without unreadable text. Synchronized diegetic audio: Make the closed-strip launch overwhelmingly mechanical: 6.2-liter supercharged HEMI combustion, supercharger scream, intake roar, exhaust pressure, torque-converter and driveshaft load, differential wind-up, rear-tire chatter and brief squeal, suspension squat, two hard automatic upshifts, rapidly increasing wind rush, and timing-gate hardware at the finish. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Start extremely close to rear tire and start line, sink with launch squat, chase rapidly beside the car, enter the cabin briefly for acceleration pressure, burst through the roof into an overhead finish view, then return to the tail. Supercharger, V8, loaded driveline and tire hop peak at launch range, side chase moves them rapidly through stereo and gearshifts punctuate the rise, cabin entry filters highs but strengthens low pressure, and the overhead finish loses detail as the car recedes. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the horizontal red tail-lamp wipe reveals the same F8 Green car staged on a closed test-strip start line. Continuity out: after the car crosses the finish, white timing ticks stretch vertically and remain as a bright straight line.
overall_soundscape:
Make the closed-strip launch overwhelmingly mechanical: 6.2-liter supercharged HEMI combustion, supercharger scream, intake roar, exhaust pressure, torque-converter and driveshaft load, differential wind-up, rear-tire chatter and brief squeal, suspension squat, two hard automatic upshifts, rapidly increasing wind rush, and timing-gate hardware at the finish. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Supercharger, V8, loaded driveline and tire hop peak at launch range, side chase moves them rapidly through stereo and gearshifts punctuate the rise, cabin entry filters highs but strengthens low pressure, and the overhead finish loses detail as the car recedes. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Supercharger, V8, loaded driveline and tire hop peak at launch range, side chase moves them rapidly through stereo and gearshifts punctuate the rise, cabin entry filters highs but strengthens low pressure, and the overhead finish loses detail as the car recedes. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深金属绿、红卡钳。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 26｜地狱猫释放｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。
 镜头执行：
侧面高速跟拍，切驾驶员胸前加速压迫感，再切终点远景。
 制作要求：
10 秒封闭测试场动画，现代灰色宽体车严格参考图片，专业测试员系安全带、直线弹射，车辆不飞起、不蛇形。图形界面简洁无乱码；引擎与机械增压声突出。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：从后胎与起跑线超近景开始，摄影机随弹射下沉后贴侧面高速追车，短暂穿入座舱表现加速压迫，再从车顶冲出升至终点上空；越线后回落到尾部看车辆拉远。 起跑贴后胎时增压器、V8、传动加载和轮胎跳动达到近场峰值；摄影机并行后声像快速横移并随升挡形成节奏，进入座舱时外部声被滤波但低频压迫增强，升空越线后高频与细节随车辆拉远逐渐消失。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车

连续性结束：
车辆冲过终点，速度图形的白色刻度拉成竖直线

整体声景：
让封闭测试道弹射呈现压倒性的机械层次：6.2 升机械增压 HEMI 燃烧、增压器尖啸、进气咆哮、排气压力、液力变矩器和传动轴加载、差速器扭转、后胎跳动与短促尖叫、悬挂下沉、两次强硬自动升挡、急剧增强的风噪，以及终点计时门硬件声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 27｜逆着时代咆哮｜8 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-27` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-27`，建议文件名 `dodge_charger_shot_27_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-27](dodge_charger_2x2_storyboard_prompts.md#board-27)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：车辆冲过终点，速度图形的白色刻度拉成竖直线；画面已经具备下一镜的视觉入口——竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。按“左右同步从能量源微距推进到转子、轴与滚筒接地点，最终右侧排气火焰擦过分割线转为下一镜蓝色电弧”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。工程师与效率图标压缩为背景。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：测功机排气产生一束受控橙色火焰并充满画面；画面已经具备下一镜的视觉入口——橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。工程师与效率图标压缩为背景。  
**镜头**：左右技术分屏使用两条同步微距轨道，分别沿电流链和燃烧链推进到转子、轴和滚筒；摄影机通过共同旋转轴跨越中线交换远近，最终被右侧排气火焰擦镜并转入蓝色电弧。
**配音段落**：S08｜镜头25–27｜26秒｜连续录制并转入电动时代。
**旁白**：那是内燃机时代最后、也是最狂妄的一声怒吼。可时代从不会停下。

**H3原声（无旁白、无配乐）**：让实验室对比干净且高度分离：电驱一侧包含接触器切换、逆变器脉冲、转子啸声、减速齿轮啮合、测功机滚筒和电池冷却风扇；Hellcat 一侧包含增压器转子尖啸、皮带张紧、6.2 升 V8 点火脉冲、轮胎压住滚筒的负载声、测功机轴承、冷却气流和一次受控排气炸响。 声场动态：摄影机贴近哪条能量链，该侧转子、轴承、滚筒或燃烧脉冲就获得更高响度与高频细节；跨越中线时两侧声像和房间反射平滑交换，排气火焰产生一次短促近场压力峰，转入电弧后燃油侧迅速衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：摄影机贴近哪条能量链，该侧转子、轴承、滚筒或燃烧脉冲就获得更高响度与高频细节；跨越中线时两侧声像和房间反射平滑交换，排气火焰产生一次短促近场压力峰，转入电弧后燃油侧迅速衰减。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$8秒幽默但克制的 2D 分屏动画，左侧安静新能源实验室，右侧安全测功机房测试 V8，工程师戴护具，无危险靠近；最后排气火焰只做视觉转场。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is a clean fictional efficiency laboratory using abstract battery and airflow icons.
<Subject 2> is the safe engine dynamometer cell already depicted in <Picture 1>, containing the 2021 Dodge Charger SRT Hellcat Redeye Widebody's 6.2-liter supercharged HEMI V8, belt drive, guarded machinery, rollers, and original engineers wearing hearing protection; preserve the pictured mechanical layout and do not substitute an unrelated engine.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the quiet laboratory remains orderly and abstract.
<Subject 2> (appears in [Shot 1]): fully_preserved - guards, distance, and hearing protection remain in place.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses precise semi-realistic 2D editorial illustration animation in a symmetrical split screen. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] Both halves begin inside moving hardware rather than on technicians. On the left, inverter pulses travel through blue bus bars into a fast-spinning electric rotor that drives a dyno drum. On the right, <Subject 2>'s supercharger rotors mesh, the belt pulls tight, the crankshaft accelerates, and the V8 loads its own drum. The two cameras push forward in perfect synchronization from energy source to rotating shaft to roller contact. Engineers and efficiency icons remain small background verification layers. The V8 produces one controlled orange exhaust flame that crosses the divider as a graphic wipe and becomes the blue electrical arc of the next shot. Engineers' lips remain closed.
Synchronized diegetic audio: Keep the laboratory comparison dry and highly separated: the electric side contributes contactor switching, inverter pulse, rotor whine, reduction-gear mesh, dyno-drum hum, and battery-cooling fans; the Hellcat side contributes supercharger rotor howl, belt tension, 6.2-liter V8 firing pulses, tire-on-roller load, dyno bearings, cooling airflow, and one controlled exhaust crack. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Advance two synchronized macro tracks along electric and combustion energy paths to rotor, shaft and rollers, cross the center through their common rotating axis, and let the exhaust flare wipe into the blue electric arc. Whichever energy chain is approached gains rotor, bearing, roller or combustion detail; crossing center swaps stereo and room reflection, the exhaust flare makes one brief pressure peak, and the combustion side collapses as the electric arc takes over. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the vertical white timing line becomes the edge of the dynamometer cell safety glass while the engine is already under controlled load. Continuity out: one contained orange exhaust flame expands as a graphic wipe until orange fills the frame.
overall_soundscape:
Keep the laboratory comparison dry and highly separated: the electric side contributes contactor switching, inverter pulse, rotor whine, reduction-gear mesh, dyno-drum hum, and battery-cooling fans; the Hellcat side contributes supercharger rotor howl, belt tension, 6.2-liter V8 firing pulses, tire-on-roller load, dyno bearings, cooling airflow, and one controlled exhaust crack. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Whichever energy chain is approached gains rotor, bearing, roller or combustion detail; crossing center swaps stereo and room reflection, the exhaust flare makes one brief pressure peak, and the combustion side collapses as the electric arc takes over. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Whichever energy chain is approached gains rotor, bearing, roller or combustion detail; crossing center swaps stereo and room reflection, the exhaust flare makes one brief pressure peak, and the combustion side collapses as the electric arc takes over. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<图中车型_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深金属绿；图中已经包含机械增压 V8 测功机布局。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 27｜逆着时代咆哮｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。工程师与效率图标压缩为背景。
 镜头执行：
左右同步从能量源微距推进到转子、轴与滚筒接地点，最终右侧排气火焰擦过分割线转为下一镜蓝色电弧。
 制作要求：
9 秒幽默但克制的 2D 分屏动画，左侧安静新能源实验室，右侧安全测功机房测试 V8，工程师戴护具，无危险靠近；最后排气火焰只做视觉转场。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：左右技术分屏使用两条同步微距轨道，分别沿电流链和燃烧链推进到转子、轴和滚筒；摄影机通过共同旋转轴跨越中线交换远近，最终被右侧排气火焰擦镜并转入蓝色电弧。 摄影机贴近哪条能量链，该侧转子、轴承、滚筒或燃烧脉冲就获得更高响度与高频细节；跨越中线时两侧声像和房间反射平滑交换，排气火焰产生一次短促近场压力峰，转入电弧后燃油侧迅速衰减。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试

连续性结束：
测功机排气产生一束受控橙色火焰并充满画面

整体声景：
让实验室对比干净且高度分离：电驱一侧包含接触器切换、逆变器脉冲、转子啸声、减速齿轮啮合、测功机滚筒和电池冷却风扇；Hellcat 一侧包含增压器转子尖啸、皮带张紧、6.2 升 V8 点火脉冲、轮胎压住滚筒的负载声、测功机轴承、冷却气流和一次受控排气炸响。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 28｜2024，电动化到来｜10 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-28` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-28`，建议文件名 `dodge_charger_shot_28_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-28](dodge_charger_2x2_storyboard_prompts.md#board-28)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：测功机排气产生一束受控橙色火焰并充满画面；画面已经具备下一镜的视觉入口——橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。按“从蓝色电弧微距穿过逆变器、电机与半轴，匹配到20mm后轮接地点，再高速并行跟拍明橙车冲出，最后绕至贯穿尾灯”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。模拟声浪只以车外硬件波纹短暂出现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：电动车尾灯点亮，透明电池图层从中线向左右展开；画面已经具备下一镜的视觉入口——展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。模拟声浪只以车外硬件波纹短暂出现。  
**镜头**：从蓝色电弧微距穿过接触器、逆变器、电机和半轴，匹配落到20mm后轮接地点；摄影机随即时扭矩下沉后高速并行，超到车头看R-Wing气流，再绕回贯穿尾灯。
**配音段落**：S09｜镜头28–30｜30秒｜结尾执行稿，连续录制。
**旁白**：2024年，火焰冷却成蓝色电弧，电机瞬间释放扭矩。没有活塞与排气，

**H3原声（无旁白、无配乐）**：用高压接触器吸合、冷却泵启动、逆变器切换、定子通电、平滑上扬的电机、减速齿轮与半轴负载、即时轮胎咬地、悬挂压缩、道路气流和电池冷却风明确识别 2024 Daytona 的电驱身份；车辆外部声学硬件可以发出克制的模拟脉冲，但绝不能出现活塞发动机、排气或音乐层。 声场动态：接触器和逆变器在微距阶段清脆靠前，沿电机与半轴推进时转子和减速齿轮持续升频；落到后轮时胎噪、悬挂和即时扭矩达到峰值，并行掠过产生声像移动，绕到尾灯后电驱与道路声随车辆远去逐步减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：接触器和逆变器在微距阶段清脆靠前，沿电机与半轴推进时转子和减速齿轮持续升频；落到后轮时胎噪、悬挂和即时扭矩达到峰值，并行掠过产生声像移动，绕到尾灯后电驱与道路声随车辆远去逐步减弱。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$10秒 2D 未来汽车动画，现代电动四门肌肉车保留参考图的宽体气质但不出现排气烟；蓝色电弧转场，电池包和声波仅以透明技术图层短暂显示，年份“2024”清晰。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the Peel Out orange 2024 Dodge Charger Daytona Scat Pack two-door EV already depicted in <Picture 1>, preserving its exact pictured body proportions, black roof, R-Wing front treatment, muscular fenders, wheels, continuous lamps, paint, reflections, underfloor battery treatment, and current condition without importing a combustion-era body.
<Subject 2> is a transparent technical overlay showing a flat battery pack and outward sound-wave rings, without fake engine pistons or exhaust smoke.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the exact Peel Out orange 2024 Charger Daytona Scat Pack already pictured remains stable in body, paint, wheels, lamps, R-Wing treatment, battery layout, and current condition.
<Subject 2> (appears in [Shot 1]): fully_preserved - battery and sound-wave concepts remain readable and mechanically separate.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Preserve the exact rendering language already visible in <Picture 1>, including its current semi-realistic 2D illustration detail, contours, shading behavior, materials, reflections, rain or environmental response, texture, color design, and cinematic lighting. Do not impose generic cel shading, flatten or simplify the image, photorealize it, or switch to live action, painterly rendering, anime-character styling, or glossy 3D CGI. The target video uses sleek semi-realistic 2D illustration animation with cool blue-grey lighting while retaining hand-drawn outlines. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The prior orange flame converts into a blue arc that closes <Subject 2>'s contactors. The camera travels through a transparent electric power chain: inverter pulses energize the stator, the motor rotor accelerates, and the half-shafts send instant torque toward the driven wheels. A match cut exits at <Subject 1>'s rear tire contact patch as the bright-orange 2024 Charger Daytona loads its suspension and launches from the mist toward screen right. A 20mm camera tracks beside the rotating wheel, then sweeps to the continuous tail lamp. Brief external acoustic-wave graphics appear near the sound hardware without inventing pistons, exhaust, or engine vibration. Synchronized diegetic audio: Identify the 2024 Daytona as electric through a high-current contactor clack, coolant-pump start, inverter switching, stator energizing, smooth motor rise, reduction-gear and half-shaft load, immediate tire bite, suspension compression, road rush, and battery-cooling airflow; the vehicle's external acoustic hardware may emit restrained synthesized pulses, but there is no piston engine, exhaust, or musical layer. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Travel from the blue arc through contactor, inverter, motor and half-shaft, match to a 20mm rear tire contact point, sink under instant torque, sprint parallel, overtake to read R-Wing airflow, and orbit back to the rear lamp. Contactor and inverter are crisp in macro, rotor and reduction gear rise along motor and shaft, tire, suspension and instant torque peak at the contact patch, parallel motion moves the source across stereo, and the rear-lamp orbit lets road and motor fade. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the orange flame cools into a blue electrical arc that travels over the floor and outlines the Peel Out orange 2024 Charger Daytona. Continuity out: the illuminated red rear lamp extends horizontally as the transparent battery layer opens from the center toward both sides.
overall_soundscape:
Identify the 2024 Daytona as electric through a high-current contactor clack, coolant-pump start, inverter switching, stator energizing, smooth motor rise, reduction-gear and half-shaft load, immediate tire bite, suspension compression, road rush, and battery-cooling airflow; the vehicle's external acoustic hardware may emit restrained synthesized pulses, but there is no piston engine, exhaust, or musical layer. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Contactor and inverter are crisp in macro, rotor and reduction gear rise along motor and shaft, tire, suspension and instant torque peak at the contact patch, parallel motion moves the source across stereo, and the rear-lamp orbit lets road and motor fade. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Contactor and inverter are crisp in macro, rotor and reduction gear rise along motor and shaft, tire, suspension and instant torque peak at the contact patch, parallel motion moves the source across stereo, and the rear-lamp orbit lets road and motor fade. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<图中车型_2024EV>`：2024 Dodge Charger Daytona Scat Pack 双门电动版，Peel Out 风格明橙、黑色车顶。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 28｜2024，电动化到来｜9 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。模拟声浪只以车外硬件波纹短暂出现。
 镜头执行：
从蓝色电弧微距穿过逆变器、电机与半轴，匹配到20mm后轮接地点，再高速并行跟拍明橙车冲出，最后绕至贯穿尾灯。
 制作要求：
10 秒 2D 未来汽车动画，现代电动四门肌肉车保留参考图的宽体气质但不出现排气烟；蓝色电弧转场，电池包和声波仅以透明技术图层短暂显示，年份“2024”清晰。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：从蓝色电弧微距穿过接触器、逆变器、电机和半轴，匹配落到20mm后轮接地点；摄影机随即时扭矩下沉后高速并行，超到车头看R-Wing气流，再绕回贯穿尾灯。 接触器和逆变器在微距阶段清脆靠前，沿电机与半轴推进时转子和减速齿轮持续升频；落到后轮时胎噪、悬挂和即时扭矩达到峰值，并行掠过产生声像移动，绕到尾灯后电驱与道路声随车辆远去逐步减弱。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车

连续性结束：
电动车尾灯点亮，透明电池图层从中线向左右展开

整体声景：
用高压接触器吸合、冷却泵启动、逆变器切换、定子通电、平滑上扬的电机、减速齿轮与半轴负载、即时轮胎咬地、悬挂压缩、道路气流和电池冷却风明确识别 2024 Daytona 的电驱身份；车辆外部声学硬件可以发出克制的模拟脉冲，但绝不能出现活塞发动机、排气或音乐层。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 29｜少了机械呼吸｜10 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-29` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-29`，建议文件名 `dodge_charger_shot_29_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-29](dodge_charger_2x2_storyboard_prompts.md#board-29)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：电动车尾灯点亮，透明电池图层从中线向左右展开；画面已经具备下一镜的视觉入口——展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。按“对称100mm微距沿左侧燃烧链和右侧电流链同步推进，以曲轴与电机转子的旋转轴做匹配构图，最后极慢拉远看两种机械性格”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。结尾燃油侧停火，飞轮渐停，电机仍转。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：左侧老 V8 完全停火并渐暗，只留下右侧 Peel Out 明橙 2024 Daytona 的贯穿尾灯红线；红线开始延伸成黄昏公路的高速尾灯轨迹，第一道 turbine-bronze 1966 Charger 半透明完整长快背残影已沿道路中线出现在正前方。它的长车顶弧、隐藏式大灯格栅和六灯尾部轮廓正在轻微颤动、产生2至3层纵向速度拖影并被迎面气流向后拉伸，作为下一镜主车即将高速冲破的第一个历史节点。主体位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。结尾燃油侧停火，飞轮渐停，电机仍转。  
**镜头**：对称100mm双微距沿左侧活塞曲轴与右侧电流转子同步推进，两台虚拟摄影机做方向相反的半环绕并在中心轴对齐；燃油侧停火时镜头跨中线贴近仍旋转的电机，最后快速拉远显出两种机械性格。
**配音段落**：S09｜镜头28–30｜30秒｜结尾执行稿，连续录制。
**旁白**：明橙色Daytona仍穿过半个世纪的荣耀与争议。旧日轮廓碎成光带与尘埃，它却没有停下。

**H3原声（无旁白、无配乐）**：以明确左右声道运行对照：经典燃油一侧呈现化油器进气、气门机构敲击、曲轴脉冲、机盖震动、排气节拍、一次轻微收油回火、熄火和飞轮滑行；电动车一侧呈现接触器、逆变器音、电机转子平滑啸声、减速齿轮、半轴嗡声、能量回收减速和冷却风，不添加模拟发动机声。 声场动态：双微距靠近左侧时化油器、气门和曲轴细节放大，靠近右侧时接触器、逆变器和转子高频放大；跨中线时左右声像交换。最终左侧熄火和飞轮衰减清楚可闻，镜头拉远后两侧都变弱，只留下右侧平滑电机与冷却风。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：双微距靠近左侧时化油器、气门和曲轴细节放大，靠近右侧时接触器、逆变器和转子高频放大；跨中线时左右声像交换。最终左侧熄火和飞轮衰减清楚可闻，镜头拉远后两侧都变弱，只留下右侧平滑电机与冷却风。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$10秒 2D 感官对照，左侧老车机械振动与排气回火，右侧电动车安静启动；禁止展示吸闻汽油等危险行为。镜头极慢推进，情绪克制。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, or previous storyboard is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage at about 30%, its lower-left panel defines the mechanical-action climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. These panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only the scene content of the upper-left A panel expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the very first frame and remains absent for the entire video. When a vehicle is present, its exact identity is named below; each written model name confirms identity, while the vehicle already depicted in <Picture 1> exclusively controls its visible proportions, paint, wheels, lamps, equipment, condition, and on-screen rendering.
<Subject 99> is the exact rendering language already visible in <Picture 1>, including its actual degree of semi-realistic 2D illustration detail, contour behavior, shading, materials, reflections, rain or environmental response, texture, color, and cinematic lighting; no generic cel-shading treatment or other restyle is imposed.
<Subject 1> is the warm-toned left half of <Picture 1>, containing the gloss-black 1968 Dodge Charger R/T hood edge, analog gauge, and metal exhaust tip as one coherent classic-V8 detail set.
<Subject 2> is the cool-toned right half of <Picture 1>, containing the Peel Out-style orange 2024 Dodge Charger Daytona body edge, digital instrument display, continuous rear lamp, and exhaust-free rear structure as one coherent EV detail set.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the contours, shading behavior, material detail, reflections, mechanical clarity, color control, and texture actually pictured remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - mechanical vibration and exhaust behavior remain subtle and coherent.
<Subject 2> (appears in [Shot 1]): fully_preserved - the electric car remains stable and emits no exhaust.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, its panel borders or labels, any four-panel or comic-page layout, or all four anchors onscreen at once. Render the target video full-screen as one continuous shot. From frame 0 onward, the output is already a single full-screen scene derived from panel A; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the 2-by-2 reference board. The board itself, its divider cross, and the other three panels are absent at the opening and at every later moment. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the symmetrical split-frame macro composition and polished 2D cartoon style of <Picture 1>. Preserve the vertical center line and keep all classic-V8 details on the left and all EV details on the right; never exchange or merge parts. Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The split screen becomes a synchronized power-flow comparison. On the left, <Subject 1>'s pistons, crankshaft, valvetrain, analog needle, hood vibration, and exhaust pulses operate in one visible firing chain. On the right, <Subject 2>'s inverter sends blue current into the motor stator; the rotor accelerates instantly and the half-shaft delivers torque toward the wheel. Twin 100mm macro cameras move along each energy path at the same speed, aligning crankshaft and rotor axes across the center line. In the final second the combustion side shuts down and its flywheel coasts toward rest while the electric rotor remains in smooth motion. No person appears.
Synchronized diegetic audio: Run the comparison in hard left-right stereo: the classic side exposes carburetor intake, valvetrain ticks, crankshaft pulses, hood tremor, exhaust beats, one small overrun backfire, ignition shutdown, and flywheel coast-down; the EV side exposes contactor, inverter tone, smooth rotor whine, reduction gear, half-shaft hum, regenerative deceleration, and cooling-fan airflow without synthetic engine noise. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Camera-and-audio dynamics: Push two synchronized 100mm macro cameras along piston-crank and current-rotor chains in opposite half-orbits, align on the common axis, cross the center toward the still-spinning motor as the V8 stops, then pull out rapidly. Approaching the left enlarges carburetor, valve and crank detail; approaching the right enlarges contactor, inverter and rotor highs; crossing center swaps stereo, the left shutdown and flywheel decay remain clear, and the pull-out weakens both while the EV cooling remains. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the battery layer central split becomes a symmetrical comparison frame, with the classic V8 on the left and the Peel Out orange EV on the right. Continuity out: the classic side fades to darkness while the EV rear lamp remains as one thin red horizontal line.
overall_soundscape:
Run the comparison in hard left-right stereo: the classic side exposes carburetor intake, valvetrain ticks, crankshaft pulses, hood tremor, exhaust beats, one small overrun backfire, ignition shutdown, and flywheel coast-down; the EV side exposes contactor, inverter tone, smooth rotor whine, reduction gear, half-shaft hum, regenerative deceleration, and cooling-fan airflow without synthetic engine noise. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible. Camera-relative mix: Approaching the left enlarges carburetor, valve and crank detail; approaching the right enlarges contactor, inverter and rotor highs; crossing center swaps stereo, the left shutdown and flywheel decay remain clear, and the pull-out weakens both while the EV cooling remains. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Approaching the left enlarges carburetor, valve and crank detail; approaching the right enlarges contactor, inverter and rotor highs; crossing center swaps stereo, the left shutdown and flywheel decay remain clear, and the pull-out weakens both while the EV cooling remains. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3 不再接收独立车型图、车型三视图、原始照片、裁剪单格或上一镜故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。四格只代表同一镜头的四个顺序时间锚点，绝不是成片布局。从视频第0帧开始，画面就必须已经是左上A格的场景内容铺满16:9全屏，四宫格故事板本体在开头和后续任何时刻都不能出现；禁止先闪现、展示或拼装四宫格，禁止从四格图放大、裁切、拆格、擦除边框、淡化分隔线或溶解转入A格。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。提示词写出的真实车型名称只用于确认车辆身份，车身比例、车色、轮毂、灯组、附加装备和当前状态必须严格按照<Picture 1>中已经画出的车辆生成。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、明暗、材质、雨水或环境反光和电影感灯光；不得强制改成赛璐璐、不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片左侧已经包含亮黑色1968 Charger的机械微距组合，右侧已经包含Peel Out明橙2024 Charger Daytona的电气微距组合。
 同时使用 <Picture 1> 的二维手绘卡通线条、以图中现有明暗与材质为准的二维上色、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 29｜少了机械呼吸｜8 秒
。以 <Picture 1> 中已经画出的车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。结尾燃油侧停火，飞轮渐停，电机仍转。
 镜头执行：
对称100mm微距沿左侧燃烧链和右侧电流链同步推进，以曲轴与电机转子的旋转轴做匹配构图，最后极慢拉远看两种机械性格。
 制作要求：
9 秒 2D 感官对照，左侧老车机械振动与排气回火，右侧电动车安静启动；禁止展示吸闻汽油等危险行为。镜头极慢推进，情绪克制。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：对称100mm双微距沿左侧活塞曲轴与右侧电流转子同步推进，两台虚拟摄影机做方向相反的半环绕并在中心轴对齐；燃油侧停火时镜头跨中线贴近仍旋转的电机，最后快速拉远显出两种机械性格。 双微距靠近左侧时化油器、气门和曲轴细节放大，靠近右侧时接触器、逆变器和转子高频放大；跨中线时左右声像交换。最终左侧熄火和飞轮衰减清楚可闻，镜头拉远后两侧都变弱，只留下右侧平滑电机与冷却风。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车

连续性结束：
左侧老 V8 渐暗，只留下右侧电动车尾灯红线

整体声景：
以明确左右声道运行对照：经典燃油一侧呈现化油器进气、气门机构敲击、曲轴脉冲、机盖震动、排气节拍、一次轻微收油回火、熄火和飞轮滑行；电动车一侧呈现接触器、逆变器音、电机转子平滑啸声、减速齿轮、半轴嗡声、能量回收减速和冷却风，不添加模拟发动机声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 30｜轰鸣时代的影子｜10 秒

**唯一视频参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-30` 的 4K、16:9、2×2 四格故事板；这是 H3 唯一视觉输入，不再附加独立车型图。提示词点名真实车型，实际外观严格按图中车辆生成，并锁定画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-30`，建议文件名 `dodge_charger_shot_30_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-30](dodge_charger_2x2_storyboard_prompts.md#board-30)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝24mm贴地正后方高速追拍，同一台 Peel Out 明橙 2024 Daytona 从上一镜尾灯红线中完整显现并立即强力加速，1966铜色动态残影在最近处剧烈颤动，另外六道按年代排向地平线；B 右上约 3.0s＝主车已高速冲破1966与1968残影，铜色长快背弧、六枚尾灯点、黑色可乐瓶弧与四个红色尾灯环正在车后破灭，摄影机已连续甩到左后轮高度，主车正冲向1971残影；C 左下约 6.5s＝主车已经冲破1971与1975，此刻从1983 Shelby Charger蓝色楔形残影中心爆发式穿出，摄影机沿左侧超车后连续环绕到右前方极低角度回望，蓝色轮廓、银色条纹和后扰流板线向后瓦解，2006与2021残影仍在前方；D 右下 9.5–10.0s＝主车刚刚连续冲破2006与2021残影，红色十字格栅线、绿色宽体翼子板弧与红色racetrack尾灯环在后方形成最后一次动态破灭，摄影机沿光带高速升到高位后方，橙色Daytona驶向地平线，最后0.5秒稳定。

**七道动态残影识别锁定**：

1. **1966｜turbine-bronze**：双门长快背，极长连续下坠的fastback车顶、全宽隐藏式大灯格栅、细长全宽六灯尾部面板；破灭为铜色长车顶弧、横向格栅光栅与六个红色尾灯点。
2. **1968 R/T｜gloss-black**：双门硬顶，可乐瓶腰线、鼓起后翼子板、飞扶壁式凹入后窗、深藏式全宽隐藏大灯格栅、四枚圆形尾灯；破灭为黑色收腰弧线、宽格栅碎线与四个红色圆环。
3. **1971 R/T｜HEMI Orange**：双门第三代，圆润fuselage机身式侧面、双环分体格栅、半快背车顶和短鸭尾；破灭时双环向左右弹开，翼子板弧与鸭尾线被气流卷走。
4. **1975 SE｜B5 Blue**：双门个人豪华轿跑，长车头、较直立正式车顶、opera window小侧窗、厚重镀铬保险杠与豪华比例；破灭为蓝色车顶折线、opera window光片和银色镀铬碎光。
5. **1983 Shelby Charger｜Santa Fe Blue**：紧凑型三门前驱掀背，短轴距楔形车头、低矮hatchback、陡斜后掀背、银色中央条纹、黑色轮眉和小型后扰流板；破灭为蓝色楔形速度片、两条银色纵向光带与扰流板轮廓。
6. **2006 SRT8｜TorRed**：四门性能轿车，高腰线、crosshair十字格栅、四门长车舱、短行李厢、宽厚后肩和五辐轮毂；破灭为红色十字光线、四道门框线与后肩弧。
7. **2021 SRT Hellcat Widebody｜F8 Green**：现代四门宽体，通风隆起机盖、夸张宽体轮拱、黑色多辐轮毂、红色卡钳和贯穿式racetrack LED尾灯；破灭为绿色翼子板弧、机盖通风线、黑色轮圈与红色尾灯环，形成最终高潮。

**画面**：空旷封闭的黄昏沙漠测试公路上，Peel Out 明橙 2024 Dodge Charger Daytona Scat Pack 双门电动车是唯一实体主车，以高速依次冲破七道动态半透明完整车身残影。每道残影在主车接近前已经发生2至3层前后错位、颤动和向后拉伸；主车贯穿后的0.15–0.25秒内，残影从接触中心向外破灭成该年代车型特征形状的彩色轮廓光带、断续线条与尘粒，并在0.4秒内消散。全程强调高速车轮、轮胎侧壁受力、悬挂压缩回弹、道路纹理流动、长尘尾、车身扫光与强烈分层视差；破灭没有实体碎片、火球、撞击或车辆受损。  
**镜头**：一条无剪切高速复合追车轨迹：24mm贴地正后方起步，甩到左后轮高度，沿左侧超车并环绕至右前低角度回望；最后借残影破灭光带高速升空、越过车顶回到高位后方，直到末尾0.5秒才稳定。
**配音段落**：S09｜镜头28–30｜30秒｜结尾执行稿，连续录制至最终停帧。
**旁白**：真正传承的不是发动机，而是冲向地平线的力量。轰鸣终会远去，但它的影子永远跑在时代前面。

**H3原声（无旁白、无配乐）**：突出2024 Daytona真实电驱与高速公路声：电机持续升频、单级减速齿轮高频轻啸、轮胎高速滚动与路缝冲击、悬挂压缩回弹、车底气流、R-Wing附近风切、电池冷却泵与风扇、长尘尾砂石。每次穿越残影只同步出现由主车真实高速气流造成的短促空气压力“扑”声、侧向风切和尘粒甩散声；残影自身无魔法声、玻璃碎裂声、爆炸声、金属撞击声或音乐节拍。七次气流脉冲随速度逐步加密，最后全部随车辆远去。无旁白、对白、歌声、广播或其他人声。 声场动态：贴地后追时电机、减速齿轮、胎噪和砂石快速升频；摄影机依次靠近轮毂、车侧和车头时对应机械与风切细节轮流放大，七次冲破形成逐渐加密的空气压力脉冲。镜头升空并落后后高频、声压和细节随距离衰减，最终只留道路风。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。 声场动态：贴地后追时电机、减速齿轮、胎噪和砂石快速升频；摄影机依次靠近轮毂、车侧和车头时对应机械与风切细节轮流放大，七次冲破形成逐渐加密的空气压力脉冲。镜头升空并落后后高频、声压和细节随距离衰减，最终只留道路风。 所有重要声源都必须随A→B→C→D变化，不得以恒定响度循环。

$10秒高速收束镜头；唯一实体主车为Peel Out明橙、黑色车顶的2024 Dodge Charger Daytona Scat Pack双门电动车，快速连续冲破1966、1968、1971、1975、1983、2006、2021七道车型特征清楚的动态半透明完整车身残影。每道残影先颤动并产生2至3层速度拖影，被主车贯穿后立刻以自身格栅、车顶、尾灯、轮拱特征形状向外破灭成彩色光带与尘粒；主车不减速、不受损、不变形、不换代、不变色。镜头连续从贴地后追甩到左侧轮毂、环绕右前低角度，再高速升空回到高位后方；从第0帧起即为全屏连续视频，绝不出现四宫格。H3不生成人声或配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is this shot's sole visual input: one complete 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. No separate vehicle reference image, model sheet, source photograph, cropped panel, previous storyboard, or audio reference is supplied to H3. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first high-speed action stage at about 30%, its lower-left panel defines the mechanical and visual climax at about 65%, and its lower-right panel defines the exact final frame held for the final 0.5 seconds. The panels are sequential temporal anchors only and must never appear together in the target video. At frame 0, show only panel A's scene content expanded to fill the 16:9 output; the 2-by-2 board itself is absent from the first rendered frame and remains absent throughout.
<Subject 99> is the exact semi-realistic 2D automotive illustration language already visible in <Picture 1>, including its contour behavior, nuanced shading, vehicle materials, sunset reflections, dust response, texture, rich era-specific colors, and cinematic lighting; do not flatten, photorealize, or restyle it.
<Subject 1> is the only solid vehicle: the exact Peel Out orange 2024 Dodge Charger Daytona Scat Pack two-door EV with black roof already depicted in <Picture 1>, preserving its pictured low wide stance, two-door fastback proportions, R-Wing front aero passage, wide fenders, black wheels, continuous front and rear lamps, paint, reflections, and current undamaged condition. It must never become four-door, F8 Green, combustion-powered, or any historical generation.
<Subject 2> is the turbine-bronze 1966 Dodge Charger translucent full-body ghost depicted in <Picture 1>, recognizable by its two-door long fastback, extremely long descending roof arc, full-width rotating hidden-headlamp grille, and slim full-width six-lamp rear panel.
<Subject 3> is the gloss-black 1968 Dodge Charger R/T translucent full-body ghost depicted in <Picture 1>, recognizable by its two-door hardtop, coke-bottle waist, swollen rear quarters, flying-buttress recessed rear window, deeply recessed full-width hidden-headlamp grille, and four round tail lamps.
<Subject 4> is the HEMI Orange 1971 Dodge Charger R/T translucent full-body ghost depicted in <Picture 1>, recognizable by its rounded fuselage-style sides, twin split-loop grille, semi-fastback roof, and short ducktail.
<Subject 5> is the B5 Blue 1975 Dodge Charger SE translucent full-body ghost depicted in <Picture 1>, recognizable as a two-door personal-luxury coupe with a long hood, more upright formal roof, small opera window, heavy chrome bumpers, and softer luxury proportions.
<Subject 6> is the Santa Fe Blue 1983 Dodge Shelby Charger translucent full-body ghost depicted in <Picture 1>, recognizable as a compact front-wheel-drive three-door hatchback with short wheelbase, wedge nose, steep rear hatch, silver center stripes, black wheel-arch trim, and small rear spoiler.
<Subject 7> is the TorRed 2006 Dodge Charger SRT8 translucent full-body ghost depicted in <Picture 1>, recognizable as a four-door performance sedan with high beltline, crosshair grille, long four-door cabin, short deck, broad rear shoulders, and five-spoke wheels.
<Subject 8> is the F8 Green 2021 Dodge Charger SRT Hellcat Widebody translucent full-body ghost depicted in <Picture 1>, recognizable by its four-door widebody shell, vented power-bulge hood, exaggerated fender flares, black multi-spoke wheels, red brake calipers, and continuous racetrack LED rear lamp.
summary:
[keyframe completion + reference generation] A 10-second full-screen high-speed finale uses <Picture 1>'s four temporal anchors to keep <Subject 1> accelerating through and dynamically shattering the seven chronological ghost vehicles <Subject 2> through <Subject 8>, while a continuously moving chase camera changes viewpoint without cuts. The generated soundtrack contains only prominent vehicle and environment sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first high-speed stage, panel C the peak pass-through, and panel D the ending; the panels remain temporal anchors and are never shown together.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the pictured contours, shading, material detail, sunset reflection, dust, color, and cinematic 2D rendering remain consistent.
<Subject 1> (appears throughout [Shot 1]): fully_preserved - the exact orange two-door 2024 Daytona remains the only solid, undamaged vehicle through all seven break-throughs.
<Subject 2> (appears in [Shot 1]): fully_preserved - its long 1966 fastback, hidden-headlamp grille, six-lamp rear panel, bronze color, translucency, speed echo, and feature-shaped breakup remain readable.
<Subject 3> (appears in [Shot 1]): fully_preserved - its 1968 coke-bottle body, recessed grille, four round lamps, black color, translucency, speed echo, and feature-shaped breakup remain readable.
<Subject 4> (appears in [Shot 1]): fully_preserved - its 1971 fuselage curves, split-loop grille, semi-fastback, ducktail, orange color, and dynamic breakup remain readable.
<Subject 5> (appears in [Shot 1]): fully_preserved - its 1975 formal luxury roof, opera window, chrome mass, blue color, and dynamic breakup remain readable.
<Subject 6> (appears in [Shot 1]): fully_preserved - its 1983 compact three-door wedge, hatch, silver stripes, blue color, and dynamic breakup remain readable.
<Subject 7> (appears in [Shot 1]): fully_preserved - its 2006 four-door shell, crosshair grille, broad shoulders, red color, and dynamic breakup remain readable.
<Subject 8> (appears in [Shot 1]): fully_preserved - its 2021 vented hood, widebody arches, black wheels, red calipers, racetrack lamp, green color, and final dynamic breakup remain readable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the 2-by-2 storyboard grid, panel borders or labels, a contact sheet, a comic-page layout, or all four anchors onscreen at once. Render one continuous full-screen 16:9 shot. From frame 0 onward, the output is already panel A's scene content filling the screen; never first display, flash, assemble, zoom into, crop from, dissolve from, or transition away from the storyboard board. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. For this 10-second clip, those anchors correspond to A at 0.0 seconds, B near 3.0 seconds, C near 6.5 seconds, and D from 9.5 seconds through the end. Interpolate continuous vehicle and camera motion without resetting identity, road, sunset, weather, direction, or axis. Preserve the exact rendering language already visible in <Picture 1>, including <Subject 99>; do not impose generic cel shading, photorealism, live action, glossy 3D CGI, or another art style.

Rendering energy directive: Preserve the exact board style while emphasizing physically credible vehicle geometry, material response, tire and suspension load, moving reflections, airflow, restrained technological light accents, mechanical precision, and readable speed; energetic and passionate, never live-action photorealism or glossy plastic CGI.
[Shot 1] The setting is an empty controlled desert test road at gold-purple sunset. Speed is immediate from the first frame: <Subject 1>'s rear wheels spin rapidly, tire sidewalls load, the body settles under electric torque, pavement texture streams beneath the camera, dust forms a long wake, and sunset reflections race over the unchanged orange body. The seven ghosts stand chronologically along the same lane toward the horizon, but they are not static drawings: before contact each complete translucent car body vibrates, produces two or three longitudinally offset motion echoes, and stretches backward under the approaching slipstream. Each pass-through lasts only a fraction of a second. Once the EV's center crosses a ghost, that ghost ruptures outward from the contact plane within 0.15 to 0.25 seconds into era-colored contour ribbons, broken light strokes, and dust, then disappears within 0.4 seconds. This is weightless afterimage disintegration, never glass breakage, metal debris, fire, collision, damage, or a portal. <Subject 1> never slows, morphs, changes color, absorbs a part, or loses its exact geometry.

From 0.0 to about 1.2 seconds, a 24mm road-level rear chase camera follows as <Subject 1> punches through <Subject 2>. The bronze 1966 ghost tears into one long fastback roof arc, horizontal hidden-grille light bars, and six red tail-lamp points stretched backward. From about 1.2 to 3.0 seconds, the camera accelerates toward the left-rear wheel while the EV breaks <Subject 3> into black coke-bottle side ribbons, recessed grille strokes, and four red circular lamp echoes. Around B at 3.0 seconds, the camera is low at wheel height, strong parallax sweeps the lane markings, and <Subject 4> fills the road ahead. From about 2.4 to 3.4 seconds, the EV bursts through the 1971 ghost; its orange split grille loops spring apart while rounded fender arcs and the ducktail line whip rearward. From about 3.4 to 4.5 seconds, the camera overtakes along the EV's left flank and the car breaks <Subject 5> into blue formal-roof angles, vertical opera-window slivers, and short chrome flashes. From about 4.5 to 6.5 seconds, the same uncut camera continuously arcs to a low front-right view looking back as the EV explodes out of <Subject 6>; the 1983 ghost disintegrates into blue wedge-shaped speed plates, twin silver longitudinal streaks, hatch lines, and a curling spoiler outline. At C, tire load, suspension rebound, dust, road streaks, and reflection speed are strongest.

From about 5.9 to 7.0 seconds, the camera swings upward across the roof while <Subject 1> destroys <Subject 7>; red crosshair grille bars separate in four directions, four door-frame ribbons and broad shoulder arcs stream backward. From about 7.0 to 9.5 seconds, the camera uses the final light trails to rise rapidly into a high rear chase as <Subject 1> smashes through <Subject 8>; green widebody-fender arcs, vented-hood strokes, black wheel rings, red caliper flashes, and the red racetrack lamp loop burst outward as the strongest final afterimage storm. The camera path is one continuous compound chase move—low rear, left wheel-level, left-side overtake, low right-front look-back, over-roof rise, high rear aerial—with no cut, teleport, fixed viewpoint, axis jump, vehicle-direction reversal, or camera reset. During D's final 0.5 seconds, the camera stabilizes high behind the road; the orange EV remains identifiable near the horizon, all seven ghosts have vanished, and only a long dust wake and thin red tail-lamp trail remain beneath empty title space with no generated text.

Synchronized diegetic audio: <Subject 1> carries all real sound with continuously rising electric-motor frequency, single-speed reduction-gear whine, high-speed tire roar, road-joint impacts, suspension compression and rebound, underbody airflow, R-Wing wind shear, battery coolant-pump and fan airflow, and grit striking through the dust wake. At each pass-through, synchronize only a short physical slipstream pressure pulse, lateral wind snap, and dust scatter caused by the fast-moving EV; increase the rhythm and density across all seven passes. The ghosts themselves produce no supernatural tone, magic chime, glass crack, explosion, metal impact, engine sound, or musical beat. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, radio voice, or other human vocalization.
Camera-and-audio dynamics: Use one uncut compound chase: 24mm road-level rear, sling to left-rear wheel height, overtake along the flank, arc to a low right-front look-back, then ride the breakup trails rapidly above the roof into a high rear aerial and stabilize only for the final 0.5 seconds. Motor, reduction gear, tires and grit rise immediately in the road-level chase; wheel, flank and nose proximity foreground different mechanical and wind layers while seven pressure pulses accelerate, then the aerial fall-behind removes highs and pressure until only road wind remains. Keep the motion physically continuous and do not render any important source as a flat constant loop.
Continuity in: the prior shot's thin red tail-lamp line immediately resolves into the same complete orange 2024 Daytona at speed, with the vibrating bronze 1966 fastback ghost already centered close ahead and the other six ghosts receding chronologically toward the horizon. Continuity out: after the rapid final 2006 and 2021 break-throughs, the unchanged orange EV recedes toward the horizon while its motor, gear, tires, cooling, wind, and dust layers diminish naturally to road wind.
overall_soundscape:
A close, prominent electric-motor rise and single-speed reduction-gear whine remain centered on the orange EV, surrounded by high-speed tire roar, suspension impacts, underbody airflow, R-Wing wind shear, cooling-system airflow, and fine gravel in the wake. Seven increasingly rapid physical slipstream pressure pulses and dust snaps align precisely with the seven visible ghost breakups, but there is no sound emitted by the ghosts themselves, no combustion engine, exhaust, glass, explosion, collision, human voice, radio, score, or musical rhythm. Camera-relative mix: Motor, reduction gear, tires and grit rise immediately in the road-level chase; wheel, flank and nose proximity foreground different mechanical and wind layers while seven pressure pulses accelerate, then the aerial fall-behind removes highs and pressure until only road wind remains. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible. Camera-relative mix: Motor, reduction gear, tires and grit rise immediately in the road-level chase; wheel, flank and nose proximity foreground different mechanical and wind layers while seven pressure pulses accelerate, then the aerial fall-behind removes highs and pressure until only road wind remains. The mix follows the A-to-B-to-C-to-D action rhythm with a clear intensity rise or fall; no listed source remains at a flat constant level. No human voice, narration, dialogue, singing, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
主体定义：
<Picture 1> 是本镜唯一视觉输入，也是一张完整的4K、16:9、2×2四格故事板；H3不接收独立车型图、车型三视图、原始照片、裁剪单格、上一镜故事板或参考音频。左上A是准确首帧，右上B是约30%的高速第一阶段，左下C是约65%的机械与视觉高潮，右下D是最后0.5秒保持的准确尾帧。四格只是顺序时间锚点，成片从第0帧开始就只显示A格场景铺满全屏，整个视频绝不出现四宫格。
<Subject 99> 是 <Picture 1> 已经形成的半写实二维汽车插画语言，包括轮廓、细腻明暗、车辆材质、夕阳反光、尘土、纹理、年代色彩和电影灯光，不得压平、照片化或改画风。
<Subject 1> 是图中唯一实体车：Peel Out明橙、黑色车顶的2024 Dodge Charger Daytona Scat Pack双门电动车，保持低宽姿态、双门快背、R-Wing、宽体翼子板、黑色轮毂、贯穿灯组、橙色车漆和无损状态；不得变成四门、F8 Green、燃油车或任何旧代车。
<Subject 2> 是turbine-bronze 1966 Dodge Charger长快背半透明残影，锁定长车顶弧、全宽隐藏大灯格栅和六灯尾部。
<Subject 3> 是gloss-black 1968 Charger R/T双门半透明残影，锁定可乐瓶腰线、鼓起后翼子板、飞扶壁凹入后窗、隐藏大灯格栅和四圆尾灯。
<Subject 4> 是HEMI Orange 1971 Charger R/T半透明残影，锁定fuselage圆润侧面、双环分体格栅、半快背和短鸭尾。
<Subject 5> 是B5 Blue 1975 Charger SE个人豪华轿跑残影，锁定长车头、正式车顶、opera window、厚镀铬保险杠和豪华比例。
<Subject 6> 是Santa Fe Blue 1983 Shelby Charger三门前驱掀背残影，锁定短轴距楔形车头、陡斜后掀背、银色中央条纹、黑轮眉和小扰流板。
<Subject 7> 是TorRed 2006 Charger SRT8四门残影，锁定高腰线、crosshair格栅、四门长车舱、短行李厢、宽后肩和五辐轮毂。
<Subject 8> 是F8 Green 2021 Charger SRT Hellcat Widebody四门宽体残影，锁定通风隆起机盖、宽体轮拱、黑色多辐轮毂、红卡钳和racetrack贯穿尾灯。

摘要：
9秒全屏高速终章，使用 <Picture 1> 的四个时间锚点，让 <Subject 1> 依次高速冲破 <Subject 2> 至 <Subject 8> 七道动态历史残影；摄影机在无剪切状态下持续改变追车视角。只生成车辆和环境声，不生成人声或配乐。

保留分析：
完整保留 <Picture 1> 的A、B、C、D时序、半写实二维画风、实体橙色2024 Daytona和七道残影各自的准确年代车身、代表色、透明度、速度拖影与特征形状破灭。主车始终是唯一实体且保持无损。

详细描述：
把四格仅作为时间锚点，绝不显示四格网格、边框、字母、联系表或漫画分屏。第0帧已经是A格铺满16:9；0秒从A开始，约2.7秒到B，约5.9秒到C，8.5秒进入D并保持最后0.5秒。车型、道路、夕阳、天气、运动方向和镜头轴线连续，不重置。

场景是空旷封闭的黄昏沙漠测试公路。主车从第一帧就高速加速：后轮快速旋转，轮胎侧壁受力，车身随电驱扭矩下沉，路面高速流动，长尘尾和夕阳反光掠过橙色车身。七道残影沿同一车道按年代排列，但不是静态线稿；每道完整车身残影在接触前持续颤动，产生2至3层纵向错位速度拖影，并被主车气流向后拉伸。主车中心贯穿残影后的0.15至0.25秒内，残影从接触面向外破灭成对应年代颜色的轮廓光带、断续线条和尘粒，并在0.4秒内消失。它是无重量光影瓦解，不是玻璃、金属、火球、撞击、传送门或车辆损坏；主车不减速、不变形、不变色、不吸收零件。

0至约1.2秒，24mm贴地正后方追拍，主车冲破1966残影，铜色长快背车顶弧、隐藏格栅横线和六个红色尾灯点向后拉碎。约1.2至2.4秒，摄影机加速甩向左后轮，主车冲破1968残影，黑色可乐瓶弧、深藏格栅线和四个红色圆环破灭。约2.4至3.4秒，主车冲破1971残影，橙色双环格栅向左右弹开，圆润翼子板和鸭尾线被卷走。约3.4至4.5秒，摄影机沿左侧超车，主车冲破1975残影，蓝色正式车顶折线、opera window光片和镀铬闪线甩散。约4.5至5.9秒，摄影机连续环绕到右前方低角度回望，主车从1983残影中爆发穿出，蓝色楔形速度片、两道银色纵线、掀背与扰流板轮廓动态瓦解，C格达到轮胎、悬挂、尘尾和扫光高潮。约5.9至7.0秒，摄影机掠过车顶上升，主车冲破2006残影，红色十字格栅线向四方断开，四道门框和后肩弧向后飞散。约7.0至8.5秒，摄影机借最后光带高速升到高位后方，主车冲破2021宽体残影，绿色宽体翼子板弧、机盖通风线、黑色轮圈、红卡钳闪光和racetrack尾灯环共同向外破灭，形成最终高潮。镜头轨迹始终连续：低位后追、左轮毂、左侧超车、右前低角度回望、越过车顶、高位后方；没有剪切、瞬移、固定机位、跳轴或反向。最后0.5秒高位稳定，主车驶向地平线，七道残影全部消失，只留下长尘尾和红色尾灯线，天空不生成文字。

同步原声：
只让2024 Daytona产生真实声音：持续升频电机、单级减速齿轮轻啸、高速胎噪、路缝冲击、悬挂压缩回弹、车底气流、R-Wing风切、电池冷却泵与风扇、尘尾砂石。每次穿越只同步由真实高速气流造成的短促空气压力声、侧向风切和尘粒甩散声，七次脉冲逐渐加密；残影自身无魔法声、玻璃破裂、爆炸、金属撞击、发动机声或音乐节拍。不生成人声、广播或配乐。

风格执行：在<Picture 1>既有半写实二维画风内强化真实车身比例、材质反光、轮胎和悬挂受力、空气流动、克制科技光效、机械精度与速度感；激情来自运镜、机械和环境原声，不改成真人照片或塑料3D。
运镜与声场动态：一条无剪切高速复合追车轨迹：24mm贴地正后方起步，甩到左后轮高度，沿左侧超车并环绕至右前低角度回望；最后借残影破灭光带高速升空、越过车顶回到高位后方，直到末尾0.5秒才稳定。 贴地后追时电机、减速齿轮、胎噪和砂石快速升频；摄影机依次靠近轮毂、车侧和车头时对应机械与风切细节轮流放大，七次冲破形成逐渐加密的空气压力脉冲。镜头升空并落后后高频、声压和细节随距离衰减，最终只留道路风。 所有重要声源必须随镜头与主体距离产生清楚的响度、频谱、遮挡和声像变化，不能恒定循环。
连续性进入：
上一镜红色尾灯线立即显出同一台完整橙色2024 Daytona并处于高速状态，1966铜色长快背残影已经在车道近处动态颤动，另外六道按年代排向地平线。

连续性结束：
主车快速冲破2006与2021残影后仍保持原样驶向地平线，电机、齿轮、轮胎、冷却、风与尘土声自然远去。

整体声景：
以橙色电动车为中心的电机升频、减速齿轮轻啸、高速胎噪、悬挂冲击、车底气流、R-Wing风切、冷却气流与砂石声保持清晰靠前；七次逐渐加密的空气压力脉冲和尘粒声与七次破灭精确同步。无燃油发动机、排气、玻璃、爆炸、撞击、人声、广播、配乐或音乐节拍。

非叙事配乐：
无。
```


## 六、配音与剪辑执行建议

1. 根据“分镜总览”和每镜“旁白”字段另行录制 30 条后期旁白，每条单独导出，文件名建议为 `VO_01.wav` 至 `VO_30.wav`；这些音频不上传给 H3。
2. 配音不可机械地卡满全镜：每条开头留 0.2–0.4 秒，结尾留 0.5–1 秒，让发动机、轮胎、车门或环境声完成信息收尾。
3. 若实际参考声音语速低于 3.8 字/秒，优先把镜头 08、13、16、21、23、25、26、28 延长到 10 秒；不要用粗暴加速音频解决。
4. 画面生成时，镜头 01、02、03、24、25、26、30 必须绑定 `<Picture 1>`；镜头 04、28、29 可作为弱参考绑定；历史镜头不要绑定现代车图，以免年代造型串代。
5. H3 每次只生成一镜，避免把 30 镜一次性输入。成片中的年份、车型名、功率数字和中文字幕统一后期制作，避免生成文字漂移。
6. H3 原声音轨以发动机、进排气、传动、轮胎、悬挂、车门、风雨和街道环境声为主体，不生成人声或音乐。后期混音时再叠加旁白，并仅在旁白出现处将环境与机械声自动化降低约 3–6 dB；关键点火、增压器、换挡和轮胎动作仍保留短促而清晰的自然强调。
7. 全片最终混音建议在镜头 30 的旁白结束后保留 0.5 秒道路风声，再淡出至黑。



