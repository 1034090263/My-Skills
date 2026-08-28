# 《道奇战马：最后的美式咆哮》AI 视频分镜与 MiniMax H3 提示词｜2×2 四格故事板实验版

> 成片定位：汽车历史纪录短片｜2D 手绘赛璐璐动画｜16:9｜约 4 分 40 秒｜30 镜｜单镜 8–10 秒  
> 车辆与关键帧参考：每镜的 `<Picture 1>` = 该镜对应的一张 4K、16:9、2×2 四格故事板；四格图在生图阶段吸收相应车型、完整场景和统一卡通画风，视频阶段不再额外上传车型图。  
> 声音工作流：H3 不上传或引用任何参考音频，不生成旁白、对白、歌声或其他人声；每镜只生成突出的画内环境声、发动机声、传动与其他机械声。中文旁白文案完整保留在本文，成片阶段另行录制并后期混音。  
> 重要说明：本文沿用用户口播中的称呼“战马”，车型历史所指为 **Dodge Charger（道奇 Charger）**。建议成片字幕首次出现时写“道奇 Charger（战马）”，以避免与 Dodge Challenger 混淆。
> **本版实验方法**：每镜参考图是同一动作的四个时间锚点，不是成片分屏。MiniMax H3 必须按左上A→右上B→左下C→右下D生成一个全屏连续镜头。生图时首张四格图不使用参考；从第二张起直接上传上一张完整四格图，生图模型自行读取其右下D，让新图左上A准确承接，用户无需裁剪。


## 一、统一生成规范

- 视觉风格：与参考图一致的高质量 2D 手绘汽车插画动画，粗细稳定的深色轮廓线、干净赛璐璐阴影、丰富但受控的年代化色彩；不同章节使用明确的主色、辅色和冷暖对比，历史段落加入纸张颗粒与复古胶片感，但禁止突然变成照片写实或 3D 塑料质感。
- 本实验版画风继承：以实际生成并采用的 `BOARD-01` 为全片画风基准。如果第一张呈现半写实二维数字汽车插画、细腻雨滴反光和电影感灯光，后续四格图与视频都原样延续，不刻意改成更扁平、更写实或其他动画风格。
- 车辆一致性：现代四门战马使用 `<Subject 1>`；不要生成错误车门数、额外车轮、融化车身、漂移的车标、变形轮毂或无法解释的车身结构。
- 历史车型：按年代改变车身，不强行套用现代参考图；保留长车头、宽车身、低重心、后驱肌肉车气质。
- 人物：以环境叙事为主，人物不抢主体；驾驶员、警察、街头青年均使用有时代特征但无明确真人身份的原创形象。
- 字幕：建议后期统一添加，不让生成模型直接绘制长段中文；画面内只保留必要的年份数字。
- 后期配音：本文继续保留完整旁白及逐镜分配，建议以约 3.8–4.2 个汉字/秒另行录制；H3 先生成无任何人声的纯画内原声，剪辑阶段再叠加旁白，每镜预留约 0.5–1 秒让发动机、换挡、轮胎或环境声独立出现。
- H3 声音限制：视频生成阶段不使用参考音频，不生成旁白、对白、歌声、呼喊、广播或可辨识人群声，也不生成任何背景音乐、旋律性铺底或非叙事节拍。H3 音轨只包含画面中实际存在且与动作同步的环境声、发动机、进排气、传动、轮胎、悬挂、制动、电驱和其他机械声；这些声源必须明显、具体、靠前。所有 H3 提示词的 `non_diegetic_music` 必须为 `N/A`。
- 剪辑：主体运动方向尽量保持左入右出；跨年代使用轮毂旋转匹配剪辑、车灯闪白或尾灯红光擦镜。
- 动感与机械感优先：多数镜头让汽车运动或机械状态变化占约65–80%；人物反应、展览、文件、排队与家庭情节尽量压缩到1–2秒，并由点火、传动、悬挂、转向、制动、燃油或电驱动作承担主要叙事。避免连续两个平淡说明镜头，也避免把所有动感都做成烧胎。
- H3 用法：每一镜独立生成，只上传本镜对应的 `BOARD-NN` 四格故事板并指定为 `<Picture 1>`；不要上传原车型图、上一镜图片或任何参考音频。直接复制本文件的英文 H3 代码块，先生成无旁白、无人物声音、无配乐的纯画内原声视频。
- **全片强制风格前缀**：每次生成视频时，都把下面这段放在提示词 `detailed_description` 的第一句：`The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language across every historical era; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI.` 即使该镜头不把现代车型作为造型参考，也要上传原参考图作为**画风参考**，历史车型仅参考其线条、上色和材质，不继承现代车身。

### 全片环境色彩脚本

画风统一指的是线条、赛璐璐阴影、机械准确性和卡通质感统一，并不意味着全片使用同一种灰色滤镜。场景根据年代使用以下色彩变化：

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

## 三、分镜总览

> 动感重剪：本版已将静态展览、人物反应、文件拼贴、排队和家庭动作压缩为短促信息层；多数镜头由车辆运动或可见机械因果链主导。

| 镜号 | 时长 | 时间码 | 叙事重点 | 优化后旁白 |
|---:|---:|---:|---|---|
| 01 | 9s | 00:00–00:09 | 警灯压迫感钩子 | 它是美国街头最凶狠的四门猛兽，也是后视镜里最让人发怵的警灯座驾。 |
| 02 | 9s | 00:09–00:18 | V8 与烧胎 | 大排量 V8、后驱、烧胎；它存在的意义，仿佛就是让肾上腺素失控。 |
| 03 | 9s | 00:18–00:27 | 主题揭示 | 它就是道奇 Charger——车迷口中的战马，一台从不打算温柔讲理的美式机器。 |
| 04 | 10s | 00:27–00:37 | 时代跨度 | 跨越近六十年，从汽油狂欢到电动化，它的一生，就是美式肌肉车文化的缩影。 |
| 05 | 9s | 00:37–00:46 | 60 年代美国 | 六十年代的美国，摇滚、大排量和廉价汽油，共同点燃了年轻人的夜晚。 |
| 06 | 9s | 00:46–00:55 | 街头竞速文化 | 排气更响、起步更猛，就更有面子；宽阔公路成了天然舞台。 |
| 07 | 9s | 00:55–01:04 | 市场背景 | 福特野马爆火后，道奇不愿旁观。1966 年，第一代 Charger 正式登场。 |
| 08 | 10s | 01:04–01:14 | 第一代外形 | 长车头、大溜背、隐藏式大灯，它不像恶霸，更像穿西装的富家公子。 |
| 09 | 9s | 01:14–01:23 | 豪华轿跑理念 | 道奇想造的，不只是烧胎机器，更是一台能体面停在酒店门口的豪华轿跑。 |
| 10 | 9s | 01:23–01:32 | 426 HEMI | 当 426 HEMI 被塞进车头，优雅外表下终于传来让后轮冒烟的咆哮。 |
| 11 | 10s | 01:32–01:42 | 1968 第二代 | 但真正封神的是 1968 年第二代：可乐瓶腰线，让整台车像蓄势扑出的猛兽。 |
| 12 | 9s | 01:42–01:51 | 电影恶人气质 | 它低矮、宽大、凶狠，频繁闯进警匪电影；停着不动，也像个危险角色。 |
| 13 | 10s | 01:51–02:01 | 原始驾驶 | 没有电子辅助，方向沉、刹车软；可 V8 一响，所有缺点都变成了诱惑。 |
| 14 | 9s | 02:01–02:10 | 失控魅力 | 一脚油门，车尾横摆、轮胎尖叫；危险、粗暴，却让人上瘾。 |
| 15 | 9s | 02:10–02:19 | 第三代 | 七十年代，第三代更宽、更圆，鲨鱼般的前脸仍在赛道上保持凶悍。 |
| 16 | 10s | 02:19–02:29 | 法规阴影 | 可环保法规、保险费用和油价，开始给大马力后驱车套上枷锁。 |
| 17 | 9s | 02:29–02:38 | 石油危机 | 1974 年后，石油危机改变市场；五六升排量，突然从荣耀变成负担。 |
| 18 | 9s | 02:38–02:47 | 性格消退 | 战马越来越大、越来越软，曾经的街头霸王，像发福后赴宴的中年人。 |
| 19 | 10s | 02:47–02:57 | 80 年代前驱四缸 | 八十年代，道奇甚至把 Charger 之名贴上前驱四缸小车，车迷几乎无法接受。 |
| 20 | 8s | 02:57–03:05 | 名字沉寂 | 性能版本没能挽回灵魂，真正的战马就此沉默了近二十年。 |
| 21 | 10s | 03:05–03:15 | 2006 复活 | 直到 2006 年：后驱回归，HEMI V8 回归，熟悉的美式咆哮终于再次醒来。 |
| 22 | 9s | 03:15–03:24 | 四门争议 | 争议也随之而来——它从双门轿跑，变成了四门轿车。 |
| 23 | 10s | 03:24–03:34 | 四门的聪明 | 可四扇门、后排和儿童座椅，让成家的车迷终于能把热血与生活装进同一台车。 |
| 24 | 9s | 03:34–03:43 | 警车文化 | 它也成了经典警车：黑色车身贴近后视镜，很多人会本能地松开油门。 |
| 25 | 10s | 03:43–03:53 | 宽体现代造型 | 最后一代把宽体、低趴、大轮毂和贯穿尾灯全部拉满，像一头伏在夜里的野兽。 |
| 26 | 10s | 03:53–04:03 | 地狱猫 | 地狱猫更把功率推到七百匹以上；两吨多的四门轿车，三秒多就能破百。 |
| 27 | 9s | 04:03–04:12 | 逆时代 | 别人研究省油和安静，道奇却在研究怎样让发动机更响、轮胎寿命更短。 |
| 28 | 10s | 04:12–04:22 | 2024 电动化 | 2024 年，电动战马登场：轮廓和声浪模拟仍在，发动机却离开了舞台。 |
| 29 | 9s | 04:22–04:31 | 缺失的机械感 | 没有震动、回火和汽油味，它依旧很快，却少了那种会呼吸的机械脾气。 |
| 30 | 9s | 04:31–04:40 | 情绪收束 | 时代终会向前，而战马，会一直是那个轰鸣、白烟与自由年代最鲜明的影子。 |

## 四、跨镜连续性设计

### 4.1 连续生成原则

- 30 段视频在叙事上是一条连续时间线，不按 30 条互不相关的广告片处理。每段最后 0.5–1 秒必须留下明确的视觉状态，下一段前 0.5–1 秒从这个状态继续或完成匹配剪辑。
- 四格图生成流程：`BOARD-01`不上传任何参考图，直接纯文生图。生成`BOARD-02`时，直接上传完整的`BOARD-01`作为唯一生图参考，不做裁剪；模型先识别2×2布局，只读取右下25%的D格来锁定新图左上A的主体位置、车型、车色、镜头轴线、地平线、运动方向和光线，上一张A/B/C不得复制为新图内容。之后逐镜重复。视频生成阶段仍只上传当前镜的完整四格图。
- 所有行驶镜头默认车辆从画面左侧向右侧运动；只有明确标注正面逼近、驶向远方或环绕展示时例外。跨镜不得无理由反转行驶方向。
- 后期旁白由同一位解说者连续录制，音色、响度、语速和距离感保持一致。每条旁白虽然单独导出，但剪辑后要像一次连续录音，不在镜头边界额外停顿、重新吸气或改变情绪；该配音不进入 H3 提示词。
- 旁白句末仅在章节转换处留 0.3–0.5 秒停顿；同一因果段落内只留 0.1–0.25 秒。不得为了填满镜头拉长尾字。
- 环境声使用 J-cut 或 L-cut：上一镜的声音可延续至下一镜开头约 0.2–0.5 秒，下一镜的新声音也可提前约 0.2 秒进入。全片没有配乐，声音桥主要由发动机怠速、轮胎滚动、风声、纸张、车库混响和电流声完成。
- 年代切换采用轮毂、车灯、车身轮廓、烟雾、纸张或声音匹配，避免直接硬切到完全无关的构图。历史段落纸张颗粒逐步增强，2006 年复活后再逐步恢复为参考图的干净卡通赛璐璐质感。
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
| 29→30 | 左侧老 V8 渐暗，只留下右侧电动车尾灯红线 | 红线横向延伸成黄昏公路中心的尾灯轨迹，历代剪影从中浮现 | 机械怠速与电机声共同拉远，最后只剩轮胎与旷野风声 |

### 4.3 连贯旁白逻辑

30 条旁白按以下六个逻辑段落连续录制。段内不要改变讲述姿态，段与段之间只留短暂停顿：

1. **镜头 01–04｜先给结论**：警车压迫感 → V8 性格 → 揭示 Charger 身份 → 提出“它的一生就是肌肉车史”的总命题。
2. **镜头 05–10｜为什么诞生**：六十年代社会氛围 → 街头性能文化 → 市场竞争 → 初代设计 → 豪华定位 → HEMI 赋予力量。
3. **镜头 11–18｜封神与衰退**：1968 造型封神 → 银幕形象 → 原始驾驶 → 动态魅力 → 第三代仍强 → 法规压力 → 石油危机 → 性格被磨平。
4. **镜头 19–23｜迷失与复活**：80 年代身份错位 → 名字沉寂 → 2006 V8 后驱复活 → 四门争议 → 四门最终成为现实优势。
5. **镜头 24–27｜现代燃油巅峰**：警车文化 → 宽体外观 → Hellcat 性能 → 逆新能源趋势的品牌性格。
6. **镜头 28–30｜电动化与怀念**：电动时代到来 → 机械感消失 → 回扣开头的“猛兽”，把结论落在时代记忆而非单纯快慢。

旁白剪辑时不要在每镜开头重复车型名，也不要插入“接下来”“再来看”等栏目化口头语。镜头 04、10、16、20、23、27 的句末承担章节转折；其余镜头的语气保持向前，形成“因为—于是—但是—直到—最终”的因果链。

## 五、逐镜分镜与 H3 中英双语提示词

> **直接使用说明**：本节每个 `English H3 prompt` 代码块都是一条独立、完整、可直接复制粘贴的提示词，已经在块内包含统一画风、车型与颜色、突出且逐镜针对的环境/发动机/机械声、无任何人声、无配乐要求，以及与前后镜头的连续性描述。中文“旁白”字段仅供后期录音，不属于 H3 输入。实际提交 H3 时只复制对应英文代码块，并仅上传该镜头的 `BOARD-NN` 四格图。

### 镜头 01｜后视镜里的猎手｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-01` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-01`，建议文件名 `dodge_charger_shot_01_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-01](dodge_charger_2x2_storyboard_prompts.md#board-01)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝全片准确首帧：雨夜美国高速公路的驾驶员第一人称视角，雨滴密布的后视镜居中，黑色警用深金属绿现代四门 Charger 仍在镜中远处，驾驶员双手位于画面下缘，红蓝警灯尚小。；B 右上约 2.7s＝第一阶段动作：雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。按“驾驶员 POV，85mm 长焦压缩后车距离；缓慢推近后视镜，最后警灯闪白切镜”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。现代车辆造型严格参考 `<Picture 1>`，警用涂装仅作为外观变化。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓；画面已经具备下一镜的视觉入口——白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**动画画面 / 场景 / 人物**：雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。现代车辆造型严格参考 `<Picture 1>`，警用涂装仅作为外观变化。  
**镜头语言**：驾驶员 POV，85mm 长焦压缩后车距离；缓慢推近后视镜，最后警灯闪白切镜。  
**旁白**：它是美国街头最凶狠的四门猛兽，也是后视镜里最让人发怵的警灯座驾。

**H3原声（无旁白、无配乐）**：突出雨刷电机与胶条刮过玻璃的节奏、暴雨敲击风挡和车顶、前车轮胎压过积水的连续水雾嘶声，以及后方警用 Charger 由远及近逐渐压满后视镜的低沉交叉曲轴 V8 排气脉冲；加入轻微仪表台和镜面震动，但绝不生成警笛。

**中文提示词（制作阅读版）**：9 秒，2D 手绘赛璐璐汽车动画。雨夜高速，驾驶员视角，后视镜内出现参考图所定义的现代灰黑四门战马警车，保持宽体比例、轮毂和灯组一致；红蓝警灯从远到近，镜面雨滴抖动，镜头缓慢推近，结尾白光充满画面。环境声为雨刷、轮胎压水和低沉 V8；除画面内自然声音外，不添加任何配乐。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the deep metallic-green modern four-door muscle sedan defined by <Picture 1>, preserving its wide stance, hood vents, wheel design, red brake calipers, front fascia, and rear light signature; this shot applies a restrained black police livery and roof lights.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): partially_preserved - the reference vehicle geometry and defining details remain stable while police equipment and livery are added.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses polished 2D hand-drawn cel animation with clean dark outlines, deep navy-blue shadows, saturated red-and-blue police-light reflections, wet-road cyan highlights, and no photorealistic or plastic 3D rendering. [Shot 1] A driver's POV frames a rain-speckled rear-view mirror at the center of a dark American highway. <Subject 1> approaches inside the mirror from far behind, its red-and-blue police lights growing larger and brighter while the unseen driver's hands tighten on the steering wheel at the lower edge. The camera pushes in with small amplitude at slow speed toward the mirror using an 85mm compressed perspective; rain beads vibrate with the road. No on-screen character speaks and all visible lips remain closed. At the end, a police-light flare fills most of the mirror while the dark mirror rim and about fifteen percent of the vehicle silhouette remain readable for the transition.
Synchronized diegetic audio: Foreground the wiper motor and rubber blade sweep, heavy rain striking the windshield and roof, wet tire spray hissing under the camera car, and the approaching police Charger's deep cross-plane V8 exhaust pulses growing from a distant low throb into a mirror-filling rumble; add light dashboard and mirror vibration, but no siren. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: this is the opening shot. Continuity out: during the final second, the expanding red-and-blue police lights merge into a bright textured near-white flare while the mirror rim and a faint vehicle silhouette remain visible, ready to become illuminated tire smoke in the next shot.
overall_soundscape:
Foreground the wiper motor and rubber blade sweep, heavy rain striking the windshield and roof, wet tire spray hissing under the camera car, and the approaching police Charger's deep cross-plane V8 exhaust pulses growing from a distant low throb into a mirror-filling rumble; add light dashboard and mirror vibration, but no siren. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 风格深金属绿；警车镜头在此基础上添加黑色警用涂装和警灯。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 01｜后视镜里的猎手｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
雨夜高速公路，普通轿车驾驶员双手握紧方向盘；后视镜占据画面中心，一辆黑灰色四门警用战马从远处逼近，红蓝警灯逐渐吞满镜面。现代车辆造型严格参考 `<Picture 1>`，警用涂装仅作为外观变化。
 镜头执行：
驾驶员 POV，85mm 长焦压缩后车距离；缓慢推近后视镜，最后警灯闪白切镜。
 制作要求：
9 秒，2D 手绘赛璐璐汽车动画。雨夜高速，驾驶员视角，后视镜内出现参考图所定义的现代灰黑四门战马警车，保持宽体比例、轮毂和灯组一致；红蓝警灯从远到近，镜面雨滴抖动，镜头缓慢推近，结尾白光充满画面。环境声为雨刷、轮胎压水和低沉 V8；除画面内自然声音外，不添加任何配乐或人声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
本镜为全片开场，无前置镜头。

连续性结束：
红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓

整体声景：
突出雨刷电机与胶条刮过玻璃的节奏、暴雨敲击风挡和车顶、前车轮胎压过积水的连续水雾嘶声，以及后方警用 Charger 由远及近逐渐压满后视镜的低沉交叉曲轴 V8 排气脉冲；加入轻微仪表台和镜面震动，但绝不生成警笛。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 02｜V8 烧胎宣言｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-02` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-02`，建议文件名 `dodge_charger_shot_02_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-02](dodge_charger_2x2_storyboard_prompts.md#board-02)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：红蓝警灯在后视镜中扩张，形成占据大部分镜面的近白色闪光，同时保留后视镜边框和约15%的车辆深色轮廓；画面已经具备下一镜的视觉入口——白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。按“低机位 24mm，先锁定红色卡钳与轮胎，再快速横移到车尾；轻微手持震动”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。无人站在车辆附近。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯；画面已经具备下一镜的视觉入口——烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。无人站在车辆附近。  
**镜头**：低机位 24mm，先锁定红色卡钳与轮胎，再快速横移到车尾；轻微手持震动。  
**旁白**：大排量 V8、后驱、烧胎；它存在的意义，仿佛就是让肾上腺素失控。

**H3原声（无旁白、无配乐）**：先以机械增压 HEMI 不均匀的低怠速和节气门猛开起声，随后突出增压器尖啸、进气吞吐、大幅上扬的 V8 排气压力、后驱轮胎尖叫与橡胶在粗糙地面上的跳动、差速器受力，以及恢复抓地后的一次强硬自动升挡冲击。

**中文提示词**：9 秒 2D 赛璐璐动画，严格参考现代四门战马三视图，并将灰色车漆一致重着色为 F8 Green 风格深金属绿。低机位拍后轮烧胎，轮胎旋转但轮毂结构不变，烟雾遮地后车冲出，镜头快速跟随。突出 V8、轮胎尖叫和换挡冲击。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the deep metallic-green modern four-door muscle sedan from <Picture 1>, preserving the exact wide-body proportions, wheels, red calipers, hood treatment, and rear lamps.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - body shape, four-door layout, paint, wheels, brakes, and lamps remain consistent with <Picture 1>.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses crisp 2D automotive cel animation, stable mechanical geometry, bold ink contours, and layered white tire smoke. [Shot 1] At a closed industrial lot before dawn, an extreme low rear-quarter close-up frames <Subject 1>'s driven wheel and red brake caliper. The rear tire spins rapidly while the wheel remains circular and mechanically coherent; smoke curls across textured asphalt. The camera trucks right with large amplitude at fast speed toward the glowing rear lamp as the car hooks up and launches forward, leaving a dense smoke wall. No visible person speaks; all lips remain closed.
Synchronized diegetic audio: Begin with a lumpy supercharged HEMI idle and throttle snap, then foreground supercharger whine, intake gulp, rapidly rising V8 exhaust pressure, driven-rear-tire squeal, rubber chatter on textured asphalt, differential load, and one hard automatic upshift as traction returns. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: begin on the same bright textured white field left by the police-light flare; it resolves into dense white tire smoke around the rear wheel. Continuity out: after the car launches to the right, smoke fills the frame and one red tail-lamp shape remains visible, ready to become the rear-view line art in the next shot.
overall_soundscape:
Begin with a lumpy supercharged HEMI idle and throttle snap, then foreground supercharger whine, intake gulp, rapidly rising V8 exhaust pressure, driven-rear-tire squeal, rubber chatter on textured asphalt, differential load, and one hard automatic upshift as traction returns. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 风格深金属绿、红色卡钳。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 02｜V8 烧胎宣言｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
封闭工业区空地，现代深金属绿色战马侧后方特写；后轮高速旋转，白烟沿地面翻卷，尾灯像红眼。无人站在车辆附近。
 镜头执行：
低机位 24mm，先锁定红色卡钳与轮胎，再快速横移到车尾；轻微手持震动。
 制作要求：
9 秒 2D 赛璐璐动画，严格参考现代四门战马三视图，并将灰色车漆一致重着色为 F8 Green 风格深金属绿。低机位拍后轮烧胎，轮胎旋转但轮毂结构不变，烟雾遮地后车冲出，镜头快速跟随。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
白光不立刻消失，而是变成后轮周围被灯照亮的白色烧胎烟雾

连续性结束：
车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯

整体声景：
先以机械增压 HEMI 不均匀的低怠速和节气门猛开起声，随后突出增压器尖啸、进气吞吐、大幅上扬的 V8 排气压力、后驱轮胎尖叫与橡胶在粗糙地面上的跳动、差速器受力，以及恢复抓地后的一次强硬自动升挡冲击。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 03｜名字出现｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-03` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-03`，建议文件名 `dodge_charger_shot_03_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-03](dodge_charger_2x2_storyboard_prompts.md#board-03)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：车辆冲出，只留下充满画面的白烟，烟中露出红色尾灯；画面已经具备下一镜的视觉入口——烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。按“正交图层快速匹配切换到24mm右前低机位；沿前轮、进气口和车尾做一次高速机械巡视，最后跟随车辆向右冲出”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。静态三视图只保留在最初1秒。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：英雄视角车灯点亮，右前轮开始缓慢旋转；画面已经具备下一镜的视觉入口——镜头切到同一屏幕位置的旋转轮毂，进入历代车型匹配蒙太奇。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。静态三视图只保留在最初1秒。  
**镜头**：正交图层快速匹配切换到24mm右前低机位；沿前轮、进气口和车尾做一次高速机械巡视，最后跟随车辆向右冲出。  
**旁白**：它就是道奇 Charger——车迷口中的战马，一台从不打算温柔讲理的美式机器。

**H3原声（无旁白、无配乐）**：让设计图层以干燥纸面摩擦和定位销咔嗒声拼合；随后清楚呈现启动继电器吸合、启动齿轮啮合、现代机械增压 HEMI 逐缸点燃、皮带与增压器齿轮运转、悬挂落定、轮胎咬地和整车起步时短促有力的排气爆鸣。

**中文提示词**：9 秒，参考图的平面手绘风格。车辆三视图像设计图层一样错位滑动，再合成为真实空间中的三分之四视角，禁止出现乱码车标；最后前灯点亮。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the grey modern four-door muscle sedan in <Picture 1>, including its front, rear, and side-view design information.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - all visible proportions and design cues derive directly from the supplied turnaround.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video matches <Picture 1>'s clean 2D hand-illustrated automotive style with a white drafting background, stable black outlines, and flat grey cel shading. [Shot 1] For less than one second, the front, side, and rear engineering layers of <Subject 1> snap together around fixed wheel centers. The completed deep-green four-door wide-body car drops onto its suspension, the starter catches, the hood vents tremble, and the headlamps fire on. The camera dives from the white drafting plane to a 24mm low front-wheel angle; the wheel begins rotating while the red caliper remains mechanically fixed, and the car launches hard toward screen right. The camera tracks the moving wheel and sweeps past the intake and rear lamp, keeping all body geometry stable. No on-screen mouth is visible.
Synchronized diegetic audio: Make the drafting layers slide with dry paper friction and locating-pin clicks; follow with a starter-solenoid clack, pinion engagement, the modern supercharged HEMI catching cylinder by cylinder, belt and supercharger gear whir, suspension settling, tire bite, and a short exhaust bark as the assembled car launches. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the prior smoke fades into the pure white model-sheet background while the remaining red tail-lamp shape aligns with the rear-view drawing. Continuity out: after the assembled car switches on its headlamps, hold the right-front wheel in a fixed screen position and begin its rotation for the next shot.
overall_soundscape:
Make the drafting layers slide with dry paper friction and locating-pin clicks; follow with a starter-solenoid clack, pinion engagement, the modern supercharged HEMI catching cylinder by cylinder, belt and supercharger gear whir, suspension settling, tire bite, and a short exhaust bark as the assembled car launches. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 风格深金属绿；使用完整正面、侧面和尾部三视图。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 03｜名字出现｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
白色工程图层高速咬合成完整2021深绿色四门宽体Charger；轮毂锁定后立即旋转，红卡钳保持固定，进气口震动、前灯点亮，整车从模型台向右弹射冲出。静态三视图只保留在最初1秒。
 镜头执行：
正交图层快速匹配切换到24mm右前低机位；沿前轮、进气口和车尾做一次高速机械巡视，最后跟随车辆向右冲出。
 制作要求：
9 秒，参考图的平面手绘风格。车辆三视图像设计图层一样错位滑动，再合成为真实空间中的三分之四视角，禁止出现乱码车标；最后前灯点亮。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
烟雾退成纯白背景，红色尾灯轮廓变成三视图中的尾部线稿

连续性结束：
英雄视角车灯点亮，右前轮开始缓慢旋转

整体声景：
让设计图层以干燥纸面摩擦和定位销咔嗒声拼合；随后清楚呈现启动继电器吸合、启动齿轮啮合、现代机械增压 HEMI 逐缸点燃、皮带与增压器齿轮运转、悬挂落定、轮胎咬地和整车起步时短促有力的排气爆鸣。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 04｜跨越六十年｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-04` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-04`，建议文件名 `dodge_charger_shot_04_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-04](dodge_charger_2x2_storyboard_prompts.md#board-04)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：英雄视角车灯点亮，右前轮开始缓慢旋转；画面已经具备下一镜的视觉入口——镜头切到同一屏幕位置的旋转轮毂，进入历代车型匹配蒙太奇。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：六辆车位于弧形历史展厅的独立低速滚筒测试台上；镜头掠过时，各代车型依次点火、灯组翻转或点亮、驱动轮旋转、悬挂受力，2024电动车以电机转子与蓝色电流图层回应。按“24mm轮轴高度沿弧形展线快速滑轨，利用旋转轮毂连续匹配剪辑；每代机械动作停留约1秒，最后贴近1966后轮并跟车冲出”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：六辆车位于弧形历史展厅的独立低速滚筒测试台上；镜头掠过时，各代车型依次点火、灯组翻转或点亮、驱动轮旋转、悬挂受力，2024电动车以电机转子与蓝色电流图层回应。人物和展牌全部取消；结尾1966古铜色初代冲下滚筒向右驶出。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：1966 车型驶入暖色复古街道，现代城市完全退场；画面已经具备下一镜的视觉入口——保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：六辆车位于弧形历史展厅的独立低速滚筒测试台上；镜头掠过时，各代车型依次点火、灯组翻转或点亮、驱动轮旋转、悬挂受力，2024电动车以电机转子与蓝色电流图层回应。人物和展牌全部取消；结尾1966古铜色初代冲下滚筒向右驶出。  
**镜头**：24mm轮轴高度沿弧形展线快速滑轨，利用旋转轮毂连续匹配剪辑；每代机械动作停留约1秒，最后贴近1966后轮并跟车冲出。  
**旁白**：跨越近六十年，从汽油狂欢到电动化，它的一生，就是美式肌肉车文化的缩影。

**H3原声（无旁白、无配乐）**：不要把历代声音混成一团：依次清楚表现 2024 电动车的接触器吸合与平滑电机啸声、2021 机械增压器覆盖在密集 HEMI 脉冲上的尖啸、2006 年 6.1 升 HEMI 干脆点火，以及 1971、1968、1966 三台化油器大排量 V8 逐渐更粗粝的启动声；每次启动之间保留滚轮轴承、胎面滚动、传动负载和展厅反射混响。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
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
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the polished hand-drawn 2D cartoon-animation language established by <Picture 1>: stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled warm-versus-cool contrast, and subtle paper texture. Preserve the six distinct vehicle identities and the exhibition geometry; never morph one car into another, exchange components between generations, duplicate wheels, or change door counts. Do not switch to photorealism, live action, painterly rendering, anime-character styling, or glossy 3D CGI. [Shot 1] A continuous 24mm wheel-height tracking move races along <Subject 1>'s curved hall. Each vehicle remains on its own recessed low-speed roller bed. <Subject 2>'s electric motor graphic pulses blue and its driven wheels rotate first; <Subject 3>'s V8 starts and loads the rear rollers; <Subject 4>, <Subject 5>, and <Subject 6> each fire in sequence, their bodies settling under driveline torque while their correct lamps and driven wheels respond without exchanging parts. The camera uses each rotating wheel as a fast match transition. During the final two seconds, <Subject 7>'s concealed lamps open, its V8 catches, the rear suspension squats, and the bronze 1966 fastback rolls off the bed and accelerates toward screen right into warm street light. No person appears and no visible mouth speaks.
Synchronized diegetic audio: Separate each generation acoustically instead of blending them: a 2024 contactor clack and smooth motor whine, a 2021 supercharger howl over dense HEMI pulses, a crisp 2006 6.1-liter HEMI start, then progressively rougher carbureted 1971, 1968, and 1966 big-block V8 starts; keep roller bearings, tire hum, driveline load, and exhibition-hall reflections audible between starts. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the right-front wheel rotating at the end of the previous shot aligns with the front wheel of <Subject 2> at the opening, then the camera pulls back enough to reveal the exhibition path. Continuity out: <Subject 7> drives toward screen right as the hall's golden illumination becomes a warm 1960s street; preserve the turbine-bronze paint, movement direction, camera height, and right-side light for the beginning of the next shot.
overall_soundscape:
Separate each generation acoustically instead of blending them: a 2024 contactor clack and smooth motor whine, a 2021 supercharger howl over dense HEMI pulses, a crisp 2006 6.1-liter HEMI start, then progressively rougher carbureted 1971, 1968, and 1966 big-block V8 starts; keep roller bearings, tire hum, driveline load, and exhibition-hall reflections audible between starts. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。图片中已经包含完整弧形汽车历史展厅，以及按空间顺序独立陈列的2024明橙电动车、2021深绿宽体四门车、2006鲜红四门车、1971橙色双门车、1968亮黑双门车和1966金属古铜色快背车型。。

摘要：这是10秒单镜头历史回溯。摄影机从电动时代沿展厅走向1966年，六辆车始终是互不变形的独立实体，最后1966车型驶入下一镜的六十年代街道。

保留分析：完整保留参考图中的展厅构图、六车空间顺序、每代车的正确车门数量、比例、灯组、轮毂和固定代表色。禁止交换不同年代的车头、尾灯、车门和宽体部件。

详细描述：摄影机以35毫米中广角沿弧形展线一镜到底。0–1.5秒从2024明橙电动车开始；1.5–3秒经过2021深绿宽体车；3–4.5秒经过2006红色四门车；4.5–6秒经过1971橙色双门车；6–7.5秒经过1968黑色双门车；7.5–10秒到达暖金色灯光下的1966古铜色初代。1966车型隐藏式大灯打开、V8启动，并缓慢向右驶出展厅。画面中没有说话人物，音轨不生成人声。

音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。

连续性进入：上一镜旋转的右前轮与本镜2024车型的前轮在相同屏幕位置对齐，随后镜头拉开露出展厅。

连续性结束：1966古铜色车型向右起步，金色展厅灯光转化为六十年代街灯；车漆、运动方向、机位高度和右侧光线直接交给下一镜。

整体声景：
不要把历代声音混成一团：依次清楚表现 2024 电动车的接触器吸合与平滑电机啸声、2021 机械增压器覆盖在密集 HEMI 脉冲上的尖啸、2006 年 6.1 升 HEMI 干脆点火，以及 1971、1968、1966 三台化油器大排量 V8 逐渐更粗粝的启动声；每次启动之间保留滚轮轴承、胎面滚动、传动负载和展厅反射混响。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 05｜六十年代的躁动｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-05` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-05`，建议文件名 `dodge_charger_shot_05_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-05](dodge_charger_2x2_storyboard_prompts.md#board-05)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：1966 车型驶入暖色复古街道，现代城市完全退场；画面已经具备下一镜的视觉入口——保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。按“35mm低位并行追车形成强烈多层视差，三次快速匹配切到节气门、皮带风扇和排气口，再回到车身掠过霓虹”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。年轻人与廉价油价牌只作为不到1秒的背景信息。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：一辆经典车从青年身后向右驶出画面；画面已经具备下一镜的视觉入口——同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。年轻人与廉价油价牌只作为不到1秒的背景信息。  
**镜头**：35mm低位并行追车形成强烈多层视差，三次快速匹配切到节气门、皮带风扇和排气口，再回到车身掠过霓虹。  
**旁白**：六十年代的美国，摇滚、大排量和廉价汽油，共同点燃了年轻人的夜晚。

**H3原声（无旁白、无配乐）**：让行驶中的 1966 Charger 始终占据声音主体：给油时的化油器进气吞吐、皮带附件和冷却风扇旋转、稳定的大排量 V8 点火脉冲、斜交胎滚动声、双排气在餐厅墙面之间反射的节拍和掠过车身的风声；霓虹变压器只保留轻微电流嗡声，不生成收音机或年代音乐。

**中文提示词**：9 秒 2D 复古手绘动画，1960 年代美国夜生活，霓虹、汽车影院、皮夹克青年和经典车，镜头平稳横移；无现代物件，无可辨认品牌广告。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a group of original 1960s American youths in leather and varsity jackets, with no resemblance to real celebrities.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - period clothing and youthful street behavior remain consistent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses 2D cel animation with 1960s poster colors, warm neon, paper grain, and clean automotive linework. [Shot 1] <Subject 1>, the bronze 1966 Charger, cruises briskly toward screen right beneath diner neon while a low 35mm camera tracks beside its rotating wheels. Three sub-second mechanical inserts reveal the carburetor throttle blades opening, belt-driven accessories and the cooling fan spinning, and twin exhaust pulses rocking the tailpipes. Young people and the blurred fuel-price board pass only as background parallax; they never replace the moving car. The camera returns to the full fastback as neon reflections stretch along the long body and the car feeds into the next intersection. Visible characters do not speak and their lips remain closed.
Synchronized diegetic audio: Keep the moving 1966 Charger acoustically dominant with a carburetor induction gulp on throttle, belt-driven accessory and cooling-fan whir, steady big-block V8 firing pulses, bias-ply tire hum, twin-exhaust beats reflecting from diner walls, and passing wind; neon transformers may hum quietly, with no radio or period music. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: continue the turbine-bronze 1966 car moving left to right through the warm street established by the previous shot, then pull wider to reveal the drive-in and diner. Continuity out: a classic car passes behind the youths and exits frame right, to re-enter the next intersection from frame left.
overall_soundscape:
Keep the moving 1966 Charger acoustically dominant with a carburetor induction gulp on throttle, belt-driven accessory and cooling-fan whir, steady big-block V8 firing pulses, bias-ply tire hum, twin-exhaust beats reflecting from diner walls, and passing wind; neon transformers may hum quietly, with no radio or period music. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1966>`：1966 Dodge Charger，金属古铜色；背景中的其他60年代车辆仅作弱化陪衬。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 05｜六十年代的躁动｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
古铜色1966 Charger穿过霓虹餐厅和汽车影院，后轮与镀铬轮盖持续转动；短促机械微距穿插化油器节气门开启、皮带与冷却风扇旋转、双排气脉冲。年轻人与廉价油价牌只作为不到1秒的背景信息。
 镜头执行：
35mm低位并行追车形成强烈多层视差，三次快速匹配切到节气门、皮带风扇和排气口，再回到车身掠过霓虹。
 制作要求：
9 秒 2D 复古手绘动画，1960 年代美国夜生活，霓虹、汽车影院、皮夹克青年和经典车，镜头平稳横移；无现代物件，无可辨认品牌广告。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
保持相同行驶方向与暖色街灯，拉远露出汽车影院和霓虹餐厅

连续性结束：
一辆经典车从青年身后向右驶出画面

整体声景：
让行驶中的 1966 Charger 始终占据声音主体：给油时的化油器进气吞吐、皮带附件和冷却风扇旋转、稳定的大排量 V8 点火脉冲、斜交胎滚动声、双排气在餐厅墙面之间反射的节拍和掠过车身的风声；霓虹变压器只保留轻微电流嗡声，不生成收音机或年代音乐。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 06｜红绿灯的舞台｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-06` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-06`，建议文件名 `dodge_charger_shot_06_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-06](dodge_charger_2x2_storyboard_prompts.md#board-06)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：一辆经典车从青年身后向右驶出画面；画面已经具备下一镜的视觉入口——同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。按“路面超低机位静止，绿灯亮后快速摇摄追车”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：两车冲远，红色尾灯缩成两个亮点；画面已经具备下一镜的视觉入口——两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。  
**镜头**：路面超低机位静止，绿灯亮后快速摇摄追车。  
**旁白**：排气更响、起步更猛，就更有面子；宽阔公路成了天然舞台。

**H3原声（无旁白、无配乐）**：将两台经典车的不均匀化油器 V8 怠速、节气门连杆弹响和推动两副车身轻晃的排气脉冲分置于左右声道；绿灯继电器咔嗒后接短促后胎鸣叫、半轴与差速器受力、持续上扬的排气声和路边护栏震动；观众只能有脚步与衣物摩擦，绝不生成人声。

**中文提示词**：9 秒复古赛璐璐动画，安全封闭街区的戏剧化竞速再现，不表现真实危险教学。低机位，绿灯、轮胎烟、快速摇摄，人物远离车辆。人物保持安静。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a pair of fictional late-1960s American muscle cars with clearly different silhouettes and no unstable badges.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - both car identities and lane positions remain stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses stylized 2D historical cel animation with warm streetlamps and deep navy shadows. [Shot 1] From an ultra-low static road camera, <Subject 1> wait side by side at a controlled closed intersection while spectators stand safely behind barriers. Exhaust pulses rock each body slightly. The overhead light turns green; rear tires haze once and both cars accelerate away. The camera pans right with large amplitude at fast speed, keeping the cars coherent as they recede down the wide road. All visible lips remain closed.
Synchronized diegetic audio: Place the two classic cars in distinct stereo positions with uneven carbureted V8 idles, throttle-linkage snaps, exhaust pulses rocking both bodies, a traffic-light relay click, brief rear-tire chirps, axle and differential load, rising exhaust notes, and roadside barrier vibration; spectators create footsteps and clothing movement only, never voices. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the same classic car enters from frame left and rolls into position at the closed intersection, maintaining the previous direction and warm neon lighting. Continuity out: the two cars accelerate away until their red tail lamps become two small red points on a dark field.
overall_soundscape:
Place the two classic cars in distinct stereo positions with uneven carbureted V8 idles, throttle-linkage snaps, exhaust pulses rocking both bodies, a traffic-light relay click, brief rear-tire chirps, axle and differential load, rising exhaust notes, and roadside barrier vibration; spectators create footsteps and clothing movement only, never voices. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1968>`：1968 Dodge Charger R/T，亮黑色；另一辆并排车辆可用原创60年代肌肉车，不得与主车造型混淆。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 06｜红绿灯的舞台｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
夜晚十字路口，两台原创 60 年代肌肉车并排，围观青年退到路边；绿灯亮，后轮轻烟，两车冲出。
 镜头执行：
路面超低机位静止，绿灯亮后快速摇摄追车。
 制作要求：
9 秒复古赛璐璐动画，安全封闭街区的戏剧化竞速再现，不表现真实危险教学。低机位，绿灯、轮胎烟、快速摇摄，人物远离车辆。人物保持安静，音轨不生成人声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
同一辆车从左侧进入下一个夜间十字路口，与另一辆车并排

连续性结束：
两车冲远，红色尾灯缩成两个亮点

整体声景：
将两台经典车的不均匀化油器 V8 怠速、节气门连杆弹响和推动两副车身轻晃的排气脉冲分置于左右声道；绿灯继电器咔嗒后接短促后胎鸣叫、半轴与差速器受力、持续上扬的排气声和路边护栏震动；观众只能有脚步与衣物摩擦，绝不生成人声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 07｜1966，初代登场｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-07` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-07`，建议文件名 `dodge_charger_shot_07_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-07](dodge_charger_2x2_storyboard_prompts.md#board-07)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：两车冲远，红色尾灯缩成两个亮点；画面已经具备下一镜的视觉入口——两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。按“俯拍草图快速俯冲进冲压模具，微距跟随焊点与启动齿圈，再以24mm低机位贴前轮追随新车驶出”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。年份只在角落短暂出现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：1966 车型驶出工厂，阳光从车头右侧扫过；画面已经具备下一镜的视觉入口——同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。年份只在角落短暂出现。  
**镜头**：俯拍草图快速俯冲进冲压模具，微距跟随焊点与启动齿圈，再以24mm低机位贴前轮追随新车驶出。  
**旁白**：福特野马爆火后，道奇不愿旁观。1966 年，第一代 Charger 正式登场。

**H3原声（无旁白、无配乐）**：用冲压机重击、钣金余振、点焊爆裂声、车身夹具定位咔嗒和输送滚轮推动节奏；随后无缝转入启动齿轮啮合、1966 年化油器 V8 以沉重的第一次燃烧脉冲点火、整车落地时悬挂衬套归位，以及新轮胎滚过工厂地面的声音。

**中文提示词**：9 秒 2D 手绘转场，设计草图自然变成 1966 长车头快背轿跑，年份清晰，其余文字不生成。镜头从俯视转低角度，车驶出工厂。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a historically inspired 1966 first-generation Charger: long hood, full-width hidden-lamp grille, sweeping fastback roof, thin chrome details, and elegant proportions.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the defined 1966 silhouette and details stay coherent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses refined 2D ink-and-cel animation with vintage drafting paper. [Shot 1] The graphite profile completes in under one second, then the camera dives through the paper line into a stamping press as a body panel is formed. Welding sparks chase along the fastback shell; doors and roof panels locate with crisp mechanical alignment. A macro cut shows the starter ring gear turning the crankshaft. The completed bronze <Subject 1> drops onto its suspension, the tires take weight, and the car drives through the factory gate as a 24mm wheel-level camera tracks beside it. The clean year 1966 appears briefly in one corner and never becomes the visual focus. No visible character speaks.
Synchronized diegetic audio: Drive the sequence with a stamping-press impact, sheet-metal resonance, spot-welding crackle, body-jig locator clacks, and conveyor rollers; transition into starter-pinion engagement, a carbureted 1966 V8 catching with a heavy first combustion pulse, suspension bushings settling under vehicle weight, and fresh tires rolling across the factory floor. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the two red tail-lamp points from the previous shot become two red pencil registration marks on drafting paper, from which the 1966 design lines grow. Continuity out: the turbine-bronze 1966 car drives out of the factory to the right as warm sunlight sweeps across its front-right bodywork.
overall_soundscape:
Drive the sequence with a stamping-press impact, sheet-metal resonance, spot-welding crackle, body-jig locator clacks, and conveyor rollers; transition into starter-pinion engagement, a carbureted 1966 V8 catching with a heavy first combustion pulse, suspension bushings settling under vehicle weight, and fresh tires rolling across the factory floor. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1966>`：1966 Dodge Charger，金属古铜色。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 07｜1966，初代登场｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
设计草图在0.8秒内完成，随即匹配到冲压机落下、焊点火花沿车身骨架掠过、车门与大溜背钣件合拢；启动齿圈带动曲轴，古铜色1966 Charger落地压缩悬挂并驶出工厂。年份只在角落短暂出现。
 镜头执行：
俯拍草图快速俯冲进冲压模具，微距跟随焊点与启动齿圈，再以24mm低机位贴前轮追随新车驶出。
 制作要求：
9 秒 2D 手绘转场，设计草图自然变成 1966 长车头快背轿跑，年份清晰，其余文字不生成。镜头从俯视转低角度，车驶出工厂。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
两个尾灯亮点变成设计纸上的两个红色铅笔定位点，草图开始生长

连续性结束：
1966 车型驶出工厂，阳光从车头右侧扫过

整体声景：
用冲压机重击、钣金余振、点焊爆裂声、车身夹具定位咔嗒和输送滚轮推动节奏；随后无缝转入启动齿轮啮合、1966 年化油器 V8 以沉重的第一次燃烧脉冲点火、整车落地时悬挂衬套归位，以及新轮胎滚过工厂地面的声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 08｜穿西装的公子｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-08` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-08`，建议文件名 `dodge_charger_shot_08_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-08](dodge_charger_2x2_storyboard_prompts.md#board-08)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：1966 车型驶出工厂，阳光从车头右侧扫过；画面已经具备下一镜的视觉入口——同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。按“50mm低位平行追车，贴前轮捕捉制动俯仰与悬挂回弹，再沿长车头快速滑至前脸，最后以大灯机械开启收尾”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：礼宾员打开车门，镜头停在门框内的座舱；画面已经具备下一镜的视觉入口——下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。  
**镜头**：50mm低位平行追车，贴前轮捕捉制动俯仰与悬挂回弹，再沿长车头快速滑至前脸，最后以大灯机械开启收尾。  
**旁白**：长车头、大溜背、隐藏式大灯，它不像恶霸，更像穿西装的富家公子。

**H3原声（无旁白、无配乐）**：突出 1966 Charger 收油降挡、化油器 V8 的减速拖曳声、制动时胎面摩擦、前悬挂压缩并单次回弹，随后落到近距离低沉怠速；结尾清楚听见隐藏式大灯电机及限位停止、沉重车门铰链、锁扣啮合、礼宾员脚步与酒店雨棚下的温暖空间反射。

**中文提示词**：10 秒复古 2D 动画，第一代长车头快背车停在高级酒店，礼宾员只做开门动作不说话；侧面滑轨到前脸，大灯翻开。车辆比例稳定、镀铬不闪烁。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the elegant 1966 Charger established in the previous historical sequence, with a long hood, sweeping fastback, hidden headlamps, and restrained chrome.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - period body geometry, hidden lamps, fastback, and chrome remain stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video is polished 2D period cel animation with warm hotel lighting and stable fine linework. [Shot 1] <Subject 1> approaches the modernist hotel with purposeful speed rather than sitting on display. A low 50mm parallel track holds the bronze fastback as the driver downshifts and brakes; the nose compresses, the front tire sidewalls load, and the suspension rebounds once when the wheels stop. Twin exhaust pulses keep the chrome tips trembling at idle. The camera rushes along the long hood to the masked grille as both concealed headlamps rotate open in precise symmetry. Only during the final second does the silent doorman step in and pull the passenger door latch. The doorman's lips remain closed.
Synchronized diegetic audio: Emphasize the 1966 Charger's controlled downshift, carbureted V8 overrun, tire scrub during braking, front-suspension compression and single rebound, then a close deep idle; finish with the hidden-headlamp electric motors and stops, heavy door-hinge movement, latch engagement, valet footsteps, and warm hotel-canopy reflections. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the same turbine-bronze 1966 car continues moving right under the same warm right-side sunlight and stops at the modernist hotel. Continuity out: the doorman opens the passenger door and the camera ends looking through the door frame into the cabin.
overall_soundscape:
Emphasize the 1966 Charger's controlled downshift, carbureted V8 overrun, tire scrub during braking, front-suspension compression and single rebound, then a close deep idle; finish with the hidden-headlamp electric motors and stops, heavy door-hinge movement, latch engagement, valet footsteps, and warm hotel-canopy reflections. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1966>`：1966 Dodge Charger，金属古铜色。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 08｜穿西装的公子｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
古铜色1966 Charger高速接近现代主义酒店后完成一次克制降挡减速，车头点沉、轮胎侧壁受力、车轮停转，双排气仍以怠速脉冲轻颤；隐藏式大灯机械翻开，礼宾员只在最后一秒拉开车门。
 镜头执行：
50mm低位平行追车，贴前轮捕捉制动俯仰与悬挂回弹，再沿长车头快速滑至前脸，最后以大灯机械开启收尾。
 制作要求：
10 秒复古 2D 动画，第一代长车头快背车停在高级酒店，礼宾员只做开门动作不说话；侧面滑轨到前脸，大灯翻开。车辆比例稳定、镀铬不闪烁。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
同一台车、同一金属古铜色、同一右侧光线驶入酒店门前并停下

连续性结束：
礼宾员打开车门，镜头停在门框内的座舱

整体声景：
突出 1966 Charger 收油降挡、化油器 V8 的减速拖曳声、制动时胎面摩擦、前悬挂压缩并单次回弹，随后落到近距离低沉怠速；结尾清楚听见隐藏式大灯电机及限位停止、沉重车门铰链、锁扣啮合、礼宾员脚步与酒店雨棚下的温暖空间反射。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 09｜豪华与力量｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-09` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-09`，建议文件名 `dodge_charger_shot_09_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-09](dodge_charger_2x2_storyboard_prompts.md#board-09)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：礼宾员打开车门，镜头停在门框内的座舱；画面已经具备下一镜的视觉入口——下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。按“100mm微距用动作匹配连续切换油门踏板、连杆、转速表、排挡和座椅接缝，最后沿传动通道快速后拉形成机械因果链”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：皮手套握紧挡杆，镀铬反光形成橙色亮点；画面已经具备下一镜的视觉入口——橙色亮点变成发动机剖面中的第一束点火火焰。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。  
**镜头**：100mm微距用动作匹配连续切换油门踏板、连杆、转速表、排挡和座椅接缝，最后沿传动通道快速后拉形成机械因果链。  
**旁白**：道奇想造的，不只是烧胎机器，更是一台能体面停在酒店门口的豪华轿跑。

**H3原声（无旁白、无配乐）**：以近距离收录初代座舱：皮革座椅与手套挤压声、镀铬开关和中控机械点击、油门踏板铰链、节气门连杆弹响、隔火墙前方增强的化油器进气、模拟转速表机构、挡杆定位槽、变速箱接合，以及经座椅和转向柱传入的低频大排量发动机震动。

**中文提示词**：9 秒复古 2D 内饰动画，镀铬、桶椅、中控、皮手套和挡杆连续特写，结构符合 60 年代，无现代屏幕；最后手握挡杆但不换挡。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the first-generation Charger's period luxury cabin, with bucket seats, broad center console, chrome trim, analog gauges, and no modern display.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - all cabin details remain period-correct and spatially coherent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses detailed 2D cel animation with warm leather colors, crisp chrome highlights, and shallow-focus composition translated into illustration. [Shot 1] The luxury cabin becomes a mechanical cause-and-effect chain. A 100mm macro view catches a polished shoe depressing the throttle; a match cut follows the linkage pulling the carburetor blades open. The analog tachometer needle sweeps upward, chrome trim begins to tremble with V8 pulses, and the leather-gloved hand moves the selector through one clearly defined gate. The camera races rearward along the transmission tunnel as the bucket-seat stitching and console vibrate subtly under load. The hotel exists only as one warm reflection across the chrome, keeping the car's controls and mechanical response on screen for nearly the entire clip. The driver's face is not shown and no lips are visible.
Synchronized diegetic audio: Record the first-generation cabin at close range: leather seat and glove creaks, chrome switch and console clicks, accelerator-hinge movement, throttle-linkage snap, carburetor intake rising ahead of the firewall, analog tachometer mechanism, selector detents, transmission engagement, and low-frequency big-block vibration entering through the seat and steering column. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: begin from the exact open passenger-door frame and push directly into the period cabin. Continuity out: the driver grips the gear selector and one warm orange reflection expands across the chrome until it fills the frame.
overall_soundscape:
Record the first-generation cabin at close range: leather seat and glove creaks, chrome switch and console clicks, accelerator-hinge movement, throttle-linkage snap, carburetor intake rising ahead of the firewall, analog tachometer mechanism, selector detents, transmission engagement, and low-frequency big-block vibration entering through the seat and steering column. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1966>`：1966 Dodge Charger，金属古铜色；同时参考该车型的年代正确座舱图片。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 09｜豪华与力量｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
豪华座舱不再静态扫视：皮鞋踩下油门，机械连杆拉动化油器节气门，转速表指针迅速上扬，皮手套推动排挡经过清晰挡位，传动通道与座椅被V8脉冲轻微震动；酒店只作为镀铬反射一闪而过。
 镜头执行：
100mm微距用动作匹配连续切换油门踏板、连杆、转速表、排挡和座椅接缝，最后沿传动通道快速后拉形成机械因果链。
 制作要求：
9 秒复古 2D 内饰动画，镀铬、桶椅、中控、皮手套和挡杆连续特写，结构符合 60 年代，无现代屏幕；最后手握挡杆但不换挡。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
下一镜直接从同一门框位置推进车内，以座椅镀铬细节开场

连续性结束：
皮手套握紧挡杆，镀铬反光形成橙色亮点

整体声景：
以近距离收录初代座舱：皮革座椅与手套挤压声、镀铬开关和中控机械点击、油门踏板铰链、节气门连杆弹响、隔火墙前方增强的化油器进气、模拟转速表机构、挡杆定位槽、变速箱接合，以及经座椅和转向柱传入的低频大排量发动机震动。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 10｜426 HEMI 醒来｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-10` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-10`，建议文件名 `dodge_charger_shot_10_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-10](dodge_charger_2x2_storyboard_prompts.md#board-10)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：皮手套握紧挡杆，镀铬反光形成橙色亮点；画面已经具备下一镜的视觉入口——橙色亮点变成发动机剖面中的第一束点火火焰。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。按“微观推进气缸，爆燃闪光切换外景，低机位追车”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：后轮白烟被阳光照成横向明亮光带；画面已经具备下一镜的视觉入口——光带在黑暗棚内扫过 1968 车型的可乐瓶腰线。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。  
**镜头**：微观推进气缸，爆燃闪光切换外景，低机位追车。  
**旁白**：当 426 HEMI 被塞进车头，优雅外表下终于传来让后轮冒烟的咆哮。

**H3原声（无旁白、无配乐）**：让 426 HEMI 剖面与启动齿轮、曲轴旋转、双摇臂轴气门机构敲击、八个气缸逐步汇成高密度燃烧压力、双化油器进气和排气歧管脉冲严格同步；随后释放完整的大排量咆哮、后桥扭转受力、轮胎尖叫和驱动轮冒烟。

**中文提示词**：9 秒机械剖面加外景，2D 技术插画显示 V8 活塞有序点火，不出现错误气缸结构；火焰闪白转为后轮白烟，车辆直线冲出。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the elegant 1966 Charger body.
<Subject 2> is a stylized but mechanically coherent cross-section of a 426 HEMI V8 with eight cylinders and synchronized reciprocating components.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the first-generation exterior remains stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - the eight-cylinder mechanical layout remains coherent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video blends 2D technical cutaway illustration with period cel animation. [Shot 1] The camera pushes through <Subject 2>'s intake passage as pistons begin a synchronized cycle and orange combustion flashes travel through eight cylinders in firing order. A final ignition flare becomes white tire smoke in a seamless match transition. Outside on a closed proving ground, <Subject 1> launches from a low rear-quarter angle, rear tires briefly smoking while the body remains controlled. No person speaks on screen.
Synchronized diegetic audio: Synchronize the 426 HEMI cutaway with starter engagement, crankshaft rotation, dual-rocker valvetrain ticks, eight distinct firing events building into dense combustion pressure, twin carburetor induction, exhaust-header pulses, then a full big-block roar, rear-axle wind-up, tire squeal, and smoking driven tires. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the warm orange chrome reflection becomes the first combustion flash inside the 426 HEMI cutaway. Continuity out: the burnout smoke becomes a bright horizontal light band sweeping across a black background.
overall_soundscape:
Synchronize the 426 HEMI cutaway with starter engagement, crankshaft rotation, dual-rocker valvetrain ticks, eight distinct firing events building into dense combustion pressure, twin carburetor induction, exhaust-header pulses, then a full big-block roar, rear-axle wind-up, tire squeal, and smoking driven tires. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1966>`：1966 Dodge Charger，金属古铜色；发动机另参考 426 HEMI V8 机械结构图。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 10｜426 HEMI 醒来｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
发动机剖面手绘动画，活塞点火沿气缸传播；匹配切到初代 Charger 在试车场烧胎冲出。
 镜头执行：
微观推进气缸，爆燃闪光切换外景，低机位追车。
 制作要求：
9 秒机械剖面加外景，2D 技术插画显示 V8 活塞有序点火，不出现错误气缸结构；火焰闪白转为后轮白烟，车辆直线冲出。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
橙色亮点变成发动机剖面中的第一束点火火焰

连续性结束：
后轮白烟被阳光照成横向明亮光带

整体声景：
让 426 HEMI 剖面与启动齿轮、曲轴旋转、双摇臂轴气门机构敲击、八个气缸逐步汇成高密度燃烧压力、双化油器进气和排气歧管脉冲严格同步；随后释放完整的大排量咆哮、后桥扭转受力、轮胎尖叫和驱动轮冒烟。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 11｜1968，真正封神｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-11` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-11`，建议文件名 `dodge_charger_shot_11_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-11](dodge_charger_2x2_storyboard_prompts.md#board-11)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：后轮白烟被阳光照成横向明亮光带；画面已经具备下一镜的视觉入口——光带在黑暗棚内扫过 1968 车型的可乐瓶腰线。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体；年份“1968”短暂出现。按“前低角度缓慢后拉，随后 120 度环绕展示可乐瓶曲线”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体。年份“1968”短暂出现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：环绕镜头停在 1968 黑色车的低角度前脸；画面已经具备下一镜的视觉入口——保持车辆角度与灯光，只让背景从暗棚变成仓库夜景。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体。年份“1968”短暂出现。  
**镜头**：前低角度缓慢后拉，随后 120 度环绕展示可乐瓶曲线。  
**旁白**：但真正封神的是 1968 年第二代：可乐瓶腰线，让整台车像蓄势扑出的猛兽。

**H3原声（无旁白、无配乐）**：让暗棚被 1968 R/T 粗粝的化油器大排量怠速占满，清楚保留单独的气门机构敲击、缓慢旋转的冷却风扇和皮带、车身及排气吊耳震动；一次刻意补油产生尖锐进气吞吐和宽阔排气回声，展台轴承声只作轻微底层。

**中文提示词**：10 秒 2D 英雄展示，1968 第二代黑色肌肉车在暗棚中被侧光逐段照亮，车身不动但镜头环绕，突出前后宽、中段收紧；不可套用现代四门参考图。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a historically inspired 1968 second-generation Charger coupe with a low wide nose, long hood, recessed grille, coke-bottle body, raised front and rear haunches, and a narrowed waist.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the two-door 1968 proportions and coke-bottle contour remain consistent.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video is dramatic 2D cel animation with deep black negative space, controlled grey highlights, and subtle vintage grain. [Shot 1] <Subject 1> rolls slowly from darkness and stops in a low crouched stance. A narrow moving light traces the raised front fender, tight waist, and broad rear haunch in sequence. The camera pulls out with small amplitude at slow speed, then performs a smooth 120-degree arc from the low front to the rear quarter, keeping the body rigid and symmetrical. The on-screen text "1968" appears briefly and cleanly, then fades. No visible mouth appears.
Synchronized diegetic audio: Fill the dark studio with the 1968 R/T's rough carbureted big-block idle, individual valvetrain ticks, slow cooling-fan and belt rotation, body and exhaust hangers trembling, and a deliberate throttle blip that produces a sharp induction gulp and a broad exhaust echo; add only subtle turntable-bearing noise. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the horizontal light band from the prior smoke travels across the gloss-black 1968 Charger and reveals its coke-bottle contour. Continuity out: end on a low front-three-quarter angle with the car idling in darkness, preserving its position for the warehouse scene.
overall_soundscape:
Fill the dark studio with the 1968 R/T's rough carbureted big-block idle, individual valvetrain ticks, slow cooling-fan and belt rotation, body and exhaust hangers trembling, and a deliberate throttle blip that produces a sharp induction gulp and a broad exhaust echo; add only subtle turntable-bearing noise. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1968>`：1968 Dodge Charger R/T，亮黑色。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 11｜1968，真正封神｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
1968 第二代车身从暗处滑出，光带勾勒前后翼子板与收紧腰部，像猛兽压低身体。年份“1968”短暂出现。
 镜头执行：
前低角度缓慢后拉，随后 120 度环绕展示可乐瓶曲线。
 制作要求：
10 秒 2D 英雄展示，1968 第二代黑色肌肉车在暗棚中被侧光逐段照亮，车身不动但镜头环绕，突出前后宽、中段收紧；不可套用现代四门参考图。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
光带在黑暗棚内扫过 1968 车型的可乐瓶腰线

连续性结束：
环绕镜头停在 1968 黑色车的低角度前脸

整体声景：
让暗棚被 1968 R/T 粗粝的化油器大排量怠速占满，清楚保留单独的气门机构敲击、缓慢旋转的冷却风扇和皮带、车身及排气吊耳震动；一次刻意补油产生尖锐进气吞吐和宽阔排气回声，展台轴承声只作轻微底层。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 12｜天生像坏人｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-12` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-12`，建议文件名 `dodge_charger_shot_12_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-12](dodge_charger_2x2_storyboard_prompts.md#board-12)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：环绕镜头停在 1968 黑色车的低角度前脸；画面已经具备下一镜的视觉入口——保持车辆角度与灯光，只让背景从暗棚变成仓库夜景。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。按“85mm长焦从百叶窗缝隙锁定点火，随车高速横移并用湿地反光拉出速度线，最后低位推近制动下沉的黑色前脸”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：侦探视线落到驾驶席，车窗反射遮满画面；画面已经具备下一镜的视觉入口——反射消失后已位于车内，驾驶员双手处于方向盘同一高度。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。  
**镜头**：85mm长焦从百叶窗缝隙锁定点火，随车高速横移并用湿地反光拉出速度线，最后低位推近制动下沉的黑色前脸。  
**旁白**：它低矮、宽大、凶狠，频繁闯进警匪电影；停着不动，也像个危险角色。

**H3原声（无旁白、无配乐）**：先从仓库黑暗中的隐藏式大灯电机及机械限位声开始，再接启动机转动和 1968 大排量 V8 猛然点火；突出湿地胎噪、短促后胎鸣叫、悬挂受力、制动摩擦、在混凝土墙间来回反射的深沉排气脉冲和松动物件震响，不生成人声或警笛。

**中文提示词**：9 秒复古犯罪片风 2D 动画，虚构角色与片场，不复刻具体电影。黑车从阴影出现，镜头隔百叶窗横移，压迫感靠构图和光影实现，无暴力行为。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the black 1968-style Charger coupe established in the preceding era.
<Subject 2> is an original 1970s fictional detective in a plain coat, not based on a real actor or existing film character.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - low, wide, two-door proportions remain stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - the original detective remains a secondary observer.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses 2D cel animation styled like a grainy 1970s crime thriller, without copying any specific movie. [Shot 1] Through narrow blind slats, <Subject 1>'s concealed headlamps open and the black 1968 Charger's V8 fires hard. The body trembles, the rear suspension squats, and the driven tires chirp as the coupe surges from the warehouse into a wet brick alley. An 85mm camera tracks laterally at high speed while amber reflections streak across the coke-bottle flanks. The driver brakes beneath one streetlamp; the nose dives, the front tires load, and the car stops with heat shimmer and exhaust pulses still visible. <Subject 2> appears behind the wall for less than one second, keeping the crime-film context subordinate to the car. The detective's lips remain closed.
Synchronized diegetic audio: Start with hidden-headlamp motors and their mechanical stops in the warehouse darkness, then a starter crank and violent 1968 big-block ignition; foreground wet-tire hiss, a brief rear-tire chirp, suspension loading, brake friction, deep exhaust pulses bouncing between concrete walls, and loose metal fixtures rattling, with no voices or siren. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: retain the gloss-black 1968 car at the same low front-three-quarter angle while the dark studio background becomes an amber-lit warehouse lot. Continuity out: the camera closes on the driver-side window until its reflection completely covers the frame.
overall_soundscape:
Start with hidden-headlamp motors and their mechanical stops in the warehouse darkness, then a starter crank and violent 1968 big-block ignition; foreground wet-tire hiss, a brief rear-tire chirp, suspension loading, brake friction, deep exhaust pulses bouncing between concrete walls, and loose metal fixtures rattling, with no voices or siren. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1968>`：1968 Dodge Charger R/T，亮黑色。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 12｜天生像坏人｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
亮黑色1968 Charger从仓库阴影中猛然点火，车身随V8脉冲震动，后悬下沉、轮胎短促尖叫，车辆冲过湿润砖巷后在路灯下重刹点头；警探观察只占最后不到1秒。
 镜头执行：
85mm长焦从百叶窗缝隙锁定点火，随车高速横移并用湿地反光拉出速度线，最后低位推近制动下沉的黑色前脸。
 制作要求：
9 秒复古犯罪片风 2D 动画，虚构角色与片场，不复刻具体电影。黑车从阴影出现，镜头隔百叶窗横移，压迫感靠构图和光影实现，无暴力行为。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
保持车辆角度与灯光，只让背景从暗棚变成仓库夜景

连续性结束：
侦探视线落到驾驶席，车窗反射遮满画面

整体声景：
先从仓库黑暗中的隐藏式大灯电机及机械限位声开始，再接启动机转动和 1968 大排量 V8 猛然点火；突出湿地胎噪、短促后胎鸣叫、悬挂受力、制动摩擦、在混凝土墙间来回反射的深沉排气脉冲和松动物件震响，不生成人声或警笛。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 13｜没有电子保姆｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-13` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-13`，建议文件名 `dodge_charger_shot_13_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-13](dodge_charger_2x2_storyboard_prompts.md#board-13)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：侦探视线落到驾驶席，车窗反射遮满画面；画面已经具备下一镜的视觉入口——反射消失后已位于车内，驾驶员双手处于方向盘同一高度。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头。按“手部、仪表、脚部三个紧凑特写，最后回到肩后视角”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头；随后视线回到前路。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：驾驶员踩油门，发动机盖抬起，公路弯道进入前窗；画面已经具备下一镜的视觉入口——下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头；随后视线回到前路。  
**镜头**：手部、仪表、脚部三个紧凑特写，最后回到肩后视角。  
**旁白**：没有电子辅助，方向沉、刹车软；可 V8 一响，所有缺点都变成了诱惑。

**H3原声（无旁白、无配乐）**：让无助力操控具有明确触感：转向柱和转向机吃力摩擦、前胎侧滑回传到方向盘、仪表台与饰板细响、长行程制动踏板连杆、制动摩擦、机械挡杆移动、车窗风漏、传动系啸声，以及化油器 V8 随油门加深的音色；不得出现电子提示音或现代驾驶辅助声音。

**中文提示词**：10 秒 2D 驾驶舱动画，60 年代机械内饰，无屏幕。双手吃力转向、模拟仪表振动、刹车踏板长行程，动作真实不夸张，驾驶员不说话。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is an original adult driver wearing a plain 1960s jacket and driving gloves.
<Subject 2> is a period Charger cockpit with a large steering wheel, analog gauges, long-travel brake pedal, and no electronic displays.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - clothing and hand placement remain coherent.
<Subject 2> (appears in [Shot 1]): fully_preserved - period controls and analog layout stay stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses tactile 2D cel animation with restrained camera vibration. [Shot 1] A close-up shows <Subject 1>'s gloved hands pulling the large wheel through a corner with visible effort. The shot cuts at 00:03.000 to vibrating analog needles and the rigid steering column. At 00:05.500, it cuts to the driver's shoe pressing the long-travel brake pedal; the body pitches forward gently. At 00:07.000, an over-shoulder view returns to the road as the driver rolls onto the throttle and the hood lifts slightly. <Subject 1>'s lips remain completely closed.
Synchronized diegetic audio: Make the unassisted controls tactile: steering-column and steering-box effort, tire scrub feeding back through the wheel, dashboard and trim rattles, long brake-pedal linkage travel, brake friction, manual selector movement, wind leakage, driveline whine, and the carbureted V8 deepening under throttle; include no electronic chime or modern driver-assistance sound. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the window reflection clears to reveal the interior from the same side, with the driver hands already at the matching height on the wheel. Continuity out: the driver applies throttle; the hood rises slightly and the upcoming circuit curve is clearly visible through the windshield.
overall_soundscape:
Make the unassisted controls tactile: steering-column and steering-box effort, tire scrub feeding back through the wheel, dashboard and trim rattles, long brake-pedal linkage travel, brake friction, manual selector movement, wind leakage, driveline whine, and the carbureted V8 deepening under throttle; include no electronic chime or modern driver-assistance sound. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1968>`：1968 Dodge Charger R/T，亮黑色；同时参考1968车型的方向盘、模拟仪表和踏板座舱图。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 13｜没有电子保姆｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
驾驶舱视角，原创驾驶员双手用力转动大方向盘，机械仪表颤动；脚踩下刹车踏板，车头明显点头；随后视线回到前路。
 镜头执行：
手部、仪表、脚部三个紧凑特写，最后回到肩后视角。
 制作要求：
10 秒 2D 驾驶舱动画，60 年代机械内饰，无屏幕。双手吃力转向、模拟仪表振动、刹车踏板长行程，动作真实不夸张，驾驶员不说话。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
反射消失后已位于车内，驾驶员双手处于方向盘同一高度

连续性结束：
驾驶员踩油门，发动机盖抬起，公路弯道进入前窗

整体声景：
让无助力操控具有明确触感：转向柱和转向机吃力摩擦、前胎侧滑回传到方向盘、仪表台与饰板细响、长行程制动踏板连杆、制动摩擦、机械挡杆移动、车窗风漏、传动系啸声，以及化油器 V8 随油门加深的音色；不得出现电子提示音或现代驾驶辅助声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 14｜危险而上瘾｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-14` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-14`，建议文件名 `dodge_charger_shot_14_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-14](dodge_charger_2x2_storyboard_prompts.md#board-14)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：驾驶员踩油门，发动机盖抬起，公路弯道进入前窗；画面已经具备下一镜的视觉入口——下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。按“外侧长焦跟拍切车内手部，再切航拍弯道烟迹”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：漂移烟迹形成一条弧形白线，车辆驶出右侧；画面已经具备下一镜的视觉入口——白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。  
**镜头**：外侧长焦跟拍切车内手部，再切航拍弯道烟迹。  
**旁白**：一脚油门，车尾横摆、轮胎尖叫；危险、粗暴，却让人上瘾。

**H3原声（无旁白、无配乐）**：让封闭场地漂移的机械因果清晰可听：持续高负荷的化油器大排量 V8、强烈进气咆哮、后桥扭转、差速器啸声、驱动轮尖叫与橡胶跳动、反打方向时的前胎摩擦、车身侧倾、悬挂压缩回弹，以及恢复抓地时的一次排气炸响。

**中文提示词**：9 秒赛道动画，明确封闭场地、专业驾驶。2D 手绘，车辆以可控漂移通过弯道，轮胎与转向角合理，烟雾连续；不可出现公共道路模仿意味。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the 1968-style Charger coupe with stable black bodywork and period wheels.
<Subject 2> is an original trained driver wearing a plain open-face period helmet.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - body and wheels stay coherent through the slide.
<Subject 2> (appears in [Shot 2]): fully_preserved - the driver remains controlled and nonverbal.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses dynamic 2D cel animation on a clearly closed professional test circuit. [Shot 1] A long-lens tracking shot follows <Subject 1> entering a marked corner; throttle rotates the rear outward and white smoke begins at both rear tires. [Shot 2] At 00:03.500, the shot cuts inside as <Subject 2> makes one measured countersteer correction, eyes fixed ahead and lips closed. [Shot 3] At 00:05.500, a high wide view shows the car completing the curve and straightening, leaving a clean crescent of smoke. Synchronized diegetic audio: Keep the closed-course drift mechanically readable with sustained carbureted big-block load, induction roar, rear-axle wind-up, differential howl, driven-tire squeal and rubber chatter, front-tire scrub at counter-steer, body roll, suspension compression and rebound, and one exhaust crack as grip returns. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: cut to the outside of the exact curve visible through the previous windshield and catch the gloss-black 1968 car entering from the left. Continuity out: the controlled slide leaves a white crescent smoke line after the car exits frame right.
overall_soundscape:
Keep the closed-course drift mechanically readable with sustained carbureted big-block load, induction roar, rear-axle wind-up, differential howl, driven-tire squeal and rubber chatter, front-tire scrub at counter-steer, body roll, suspension compression and rebound, and one exhaust crack as grip returns. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1968>`：1968 Dodge Charger R/T，亮黑色。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 14｜危险而上瘾｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
封闭赛道弯角，第二代 Charger 动力过弯，车尾可控横摆，后轮冒烟；驾驶员稳定修正方向。
 镜头执行：
外侧长焦跟拍切车内手部，再切航拍弯道烟迹。
 制作要求：
9 秒赛道动画，明确封闭场地、专业驾驶。2D 手绘，车辆以可控漂移通过弯道，轮胎与转向角合理，烟雾连续；不可出现公共道路模仿意味。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
下一镜在同一弯道外侧接住车辆入弯，运动方向保持向右

连续性结束：
漂移烟迹形成一条弧形白线，车辆驶出右侧

整体声景：
让封闭场地漂移的机械因果清晰可听：持续高负荷的化油器大排量 V8、强烈进气咆哮、后桥扭转、差速器啸声、驱动轮尖叫与橡胶跳动、反打方向时的前胎摩擦、车身侧倾、悬挂压缩回弹，以及恢复抓地时的一次排气炸响。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 15｜第三代鲨鱼脸｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-15` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-15`，建议文件名 `dodge_charger_shot_15_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-15](dodge_charger_2x2_storyboard_prompts.md#board-15)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：漂移烟迹形成一条弧形白线，车辆驶出右侧；画面已经具备下一镜的视觉入口——白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。按“地面正面长焦，车辆压过镜头上方的视觉错觉，再切外圈跟拍”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：观众席和赛车速度线逐渐冻结成半调网点；画面已经具备下一镜的视觉入口——网点扩展为报纸拼贴，1971 车型仍保持上一镜位置。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。  
**镜头**：地面正面长焦，车辆压过镜头上方的视觉错觉，再切外圈跟拍。  
**旁白**：七十年代，第三代更宽、更圆，鲨鱼般的前脸仍在赛道上保持凶悍。

**H3原声（无旁白、无配乐）**：突出 1971 赛车版 Charger 持续高转的 V8、四速变速箱硬朗接合、传动啸声、椭圆赛道胎面摩擦、倾斜弯道上的悬挂负载、宽车身周围的强风拍击，以及排气压力在护墙上的反射；看台只产生结构震动和脚步跺地，不生成人群声音。

**中文提示词**：9 秒早 70 年代手绘赛车动画，第三代宽圆车身与分层前脸清晰，先正面冲来再椭圆赛道跟拍；不出现现代空气动力部件。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a historically inspired early-1970s third-generation Charger with broader rounded bodywork, divided upper-and-lower front treatment, and period racing wheels.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 2]): fully_preserved - rounded period proportions and divided fascia remain stable.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses energetic 2D vintage racing animation with screen-printed color texture. [Shot 1] A ground-level telephoto camera faces <Subject 1> charging down a closed straight; its broad divided fascia resembles an open shark mouth. The car grows rapidly without changing proportions and sweeps past the lens. [Shot 2] At 00:04.000, the camera cuts to a fast tracking shot on the high line of an oval, grandstands becoming horizontal speed streaks while the car remains sharply drawn. The helmeted driver remains silent.
Synchronized diegetic audio: Foreground the 1971 race Charger's sustained high-rpm V8, hard four-speed gear engagements, driveline whine, oval-track tire scrub, suspension loading over the banking, wind buffeting around the wide body, and exhaust pressure reflecting from the retaining wall; the grandstand contributes structure vibration and foot stomps only, no crowd voices. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the white crescent smoke line becomes the painted boundary of an oval track as the HEMI Orange 1971 Charger enters along the same curve. Continuity out: the orange car and grandstand motion freeze into halftone dots and printed-paper texture.
overall_soundscape:
Foreground the 1971 race Charger's sustained high-rpm V8, hard four-speed gear engagements, driveline whine, oval-track tire scrub, suspension loading over the banking, wind buffeting around the wide body, and exhaust pressure reflecting from the retaining wall; the grandstand contributes structure vibration and foot stomps only, no crowd voices. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_1971>`：1971 Dodge Charger R/T，HEMI Orange 高饱和橙、黑色局部装饰。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 15｜第三代鲨鱼脸｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
第三代 Charger 从前方冲过赛道，分层前脸像鲨鱼嘴；随后进入椭圆赛道外圈，观众席化为速度线。
 镜头执行：
地面正面长焦，车辆压过镜头上方的视觉错觉，再切外圈跟拍。
 制作要求：
9 秒早 70 年代手绘赛车动画，第三代宽圆车身与分层前脸清晰，先正面冲来再椭圆赛道跟拍；不出现现代空气动力部件。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
白色弧线变成椭圆赛道边界线，1971 车型从右侧弧线外出现

连续性结束：
观众席和赛车速度线逐渐冻结成半调网点

整体声景：
突出 1971 赛车版 Charger 持续高转的 V8、四速变速箱硬朗接合、传动啸声、椭圆赛道胎面摩擦、倾斜弯道上的悬挂负载、宽车身周围的强风拍击，以及排气压力在护墙上的反射；看台只产生结构震动和脚步跺地，不生成人群声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 16｜狂欢的阴影｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-16` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-16`，建议文件名 `dodge_charger_shot_16_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-16](dodge_charger_2x2_storyboard_prompts.md#board-16)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：观众席和赛车速度线逐渐冻结成半调网点；画面已经具备下一镜的视觉入口——网点扩展为报纸拼贴，1971 车型仍保持上一镜位置。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。按“轮轴高度贴滚筒追踪，微距切节气门与转速表，再沿排气管回到减速中的后轮；纸张图层只作快速擦镜”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。随后节气门逐步收小、转速表回落、排气流量变弱，滚筒速度下降，机械变化直接表现时代约束。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：油价指针升至红区，圆形表盘占满画面；画面已经具备下一镜的视觉入口——同一个圆形构图变成车内燃油表，指针落向空位。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。随后节气门逐步收小、转速表回落、排气流量变弱，滚筒速度下降，机械变化直接表现时代约束。  
**镜头**：轮轴高度贴滚筒追踪，微距切节气门与转速表，再沿排气管回到减速中的后轮；纸张图层只作快速擦镜。  
**旁白**：可环保法规、保险费用和油价，开始给大马力后驱车套上枷锁。

**H3原声（无旁白、无配乐）**：开场让 1971 V8 在测功机滚筒上承受负载：清楚呈现化油器进气、冷却风扇、轮胎压住滚筒的连续声、滚筒轴承和受压排气脉冲；随着法规与费用图层收紧，明确听见节气门关闭、转速和燃烧压力下降、排气变成更弱更分离的脉冲，纸张、印章和机械计算器只作短促点缀。

**中文提示词**：10 秒 2D 编辑动画，赛道画面冻结并变报纸拼贴，法规、账单、油价用图标而非长文字表现，纸质锁链包围车轮但不真实损坏车辆。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the early-1970s Charger from the prior shot.
<Subject 2> is a symbolic collage of emissions paperwork, insurance-cost graphs, and rising fuel-price gauges, using icons and numbers rather than generated paragraphs.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the vehicle remains intact beneath the symbolic overlay.
<Subject 2> (appears in [Shot 1]): fully_preserved - the three pressures remain visually distinct.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video transitions from 2D racing cel animation into layered paper collage. [Shot 1] <Subject 1>, the orange 1971 Charger, is already under load on a controlled chassis dynamometer. Its driven wheels spin against the rollers, the tire sidewalls deform, and the body sits back under torque. <Subject 2>'s regulation, insurance, and fuel-cost papers sweep across as translucent overlays for less than 1.5 seconds. The visual cause-and-effect remains mechanical: the throttle blades progressively close, the tachometer needle falls, exhaust pulse density weakens, and roller speed decays while the car remains geometrically intact. A wheel-height camera follows the roller contact patch, cuts to the throttle and gauge, then tracks beneath the body toward the slowing exhaust. No visible character speaks.
Synchronized diegetic audio: Begin with the 1971 V8 straining against dyno rollers: carburetor intake, cooling fan, tire-on-drum hum, roller bearings, and exhaust pulses under load; as regulation and cost overlays tighten, audibly close the throttle, let rpm and combustion pressure decay, reduce the exhaust to weaker separated pulses, and add only brief paper, stamp, and mechanical-calculator clicks. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: begin with the frozen halftone racing image from the previous shot and expand it into the regulation, insurance, and fuel-price collage. Continuity out: the circular fuel-price gauge enlarges until its red-zone dial fills the frame.
overall_soundscape:
Begin with the 1971 V8 straining against dyno rollers: carburetor intake, cooling fan, tire-on-drum hum, roller bearings, and exhaust pulses under load; as regulation and cost overlays tighten, audibly close the throttle, let rpm and combustion pressure decay, reduce the exhaust to weaker separated pulses, and add only brief paper, stamp, and mechanical-calculator clicks. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1971>`：1971 Dodge Charger R/T，HEMI Orange；车辆在报纸拼贴中仍保持橙色识别点。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 16｜狂欢的阴影｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
橙色1971 Charger持续在封闭滚筒测功台受载，驱动轮高速旋转、车身后坐；法规、保险与油价纸张只以1秒半透明图层掠过。随后节气门逐步收小、转速表回落、排气流量变弱，滚筒速度下降，机械变化直接表现时代约束。
 镜头执行：
轮轴高度贴滚筒追踪，微距切节气门与转速表，再沿排气管回到减速中的后轮；纸张图层只作快速擦镜。
 制作要求：
10 秒 2D 编辑动画，赛道画面冻结并变报纸拼贴，法规、账单、油价用图标而非长文字表现，纸质锁链包围车轮但不真实损坏车辆。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
网点扩展为报纸拼贴，1971 车型仍保持上一镜位置

连续性结束：
油价指针升至红区，圆形表盘占满画面

整体声景：
开场让 1971 V8 在测功机滚筒上承受负载：清楚呈现化油器进气、冷却风扇、轮胎压住滚筒的连续声、滚筒轴承和受压排气脉冲；随着法规与费用图层收紧，明确听见节气门关闭、转速和燃烧压力下降、排气变成更弱更分离的脉冲，纸张、印章和机械计算器只作短促点缀。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 17｜1974 石油危机｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-17` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-17`，建议文件名 `dodge_charger_shot_17_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-17](dodge_charger_2x2_storyboard_prompts.md#board-17)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：油价指针升至红区，圆形表盘占满画面；画面已经具备下一镜的视觉入口——同一个圆形构图变成车内燃油表，指针落向空位。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。按“高位广角快速俯冲到油枪微距，沿透明燃油路径推进至油表，再贴后轮跟随车辆前移；队伍和人物始终作为背景”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。油枪跳停后车主拔枪，车辆压缩后悬向前跟队。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：排队车主看向前方，镜头沿车队向右移动；画面已经具备下一镜的视觉入口——横移运动不停，车队车身逐渐变为左右分屏的两代 Charger。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。油枪跳停后车主拔枪，车辆压缩后悬向前跟队。  
**镜头**：高位广角快速俯冲到油枪微距，沿透明燃油路径推进至油表，再贴后轮跟随车辆前移；队伍和人物始终作为背景。  
**旁白**：1974 年后，石油危机改变市场；五六升排量，突然从荣耀变成负担。

**H3原声（无旁白、无配乐）**：用远近不同的多台年代化油器发动机怠速、冷却风扇、偶发启动机转动和车辆缓慢前移构成加油站环境；突出油泵电机、机械计量器连续点击、燃油流过软管、油枪锁扣、自动跳枪、油表动作、挡位接合、悬挂吱响，以及车队整体向前挪动一个车位的声音。

**中文提示词**：9 秒历史纪录插画动画，1974 加油站长队，车型和服装符合年代，无现代车。镜头从广角队伍移到模拟油表，人物嘴唇闭合。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the early-1970s Charger waiting in a period fuel queue.
<Subject 2> is an original tired owner in 1970s casual clothing.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - period bodywork remains consistent.
<Subject 2> (appears in [Shot 1]): fully_preserved - the owner remains silent and secondary.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses subdued 2D documentary illustration with faded 1970s colors and newsprint grain. [Shot 1] A high wide view establishes the 1974 fuel line for only one second before the camera dives to <Subject 1>'s filler neck. The nozzle locks in; a stylized transparent cutaway shows fuel pulsing through the hose into the tank while the analog gauge rises from empty. The cooling fan turns and the orange 1971 Charger's V8 rocks at a hot idle. When the nozzle clicks off, <Subject 2> removes it without speaking, the car engages gear, the rear suspension compresses, and the Charger rolls one position forward. The camera finishes beside the rotating rear wheel rather than on a waiting person. <Subject 2>'s lips remain closed.
Synchronized diegetic audio: Build the fuel-station environment from several period carbureted engines idling at different distances, cooling fans, occasional starter cranks, and tires creeping forward; foreground the pump's electric motor, mechanical meter clicks, liquid fuel rushing through the hose, nozzle latch, automatic shutoff snap, fuel-gauge movement, selector engagement, suspension creak, and the queue advancing one car length. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the full-frame circular dial becomes the analog fuel gauge inside the fuel-queue car, with its needle falling toward empty. Continuity out: the camera begins a steady rightward move along the queued cars and does not stop at the cut.
overall_soundscape:
Build the fuel-station environment from several period carbureted engines idling at different distances, cooling fans, occasional starter cranks, and tires creeping forward; foreground the pump's electric motor, mechanical meter clicks, liquid fuel rushing through the hose, nozzle latch, automatic shutoff snap, fuel-gauge movement, selector engagement, suspension creak, and the queue advancing one car length. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1971>`：1971 Dodge Charger R/T，HEMI Orange；油表与座舱使用年代正确的模拟仪表参考。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 17｜1974 石油危机｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
1974加油站长队只用高位广角交代1秒；随即切到油枪插入橙色1971 Charger，燃油在透明剖面管路中流入油箱，机械油表由空位回升，散热风扇和V8热怠速持续运转。油枪跳停后车主拔枪，车辆压缩后悬向前跟队。
 镜头执行：
高位广角快速俯冲到油枪微距，沿透明燃油路径推进至油表，再贴后轮跟随车辆前移；队伍和人物始终作为背景。
 制作要求：
9 秒历史纪录插画动画，1974 加油站长队，车型和服装符合年代，无现代车。镜头从广角队伍移到模拟油表，人物嘴唇闭合。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
同一个圆形构图变成车内燃油表，指针落向空位

连续性结束：
排队车主看向前方，镜头沿车队向右移动

整体声景：
用远近不同的多台年代化油器发动机怠速、冷却风扇、偶发启动机转动和车辆缓慢前移构成加油站环境；突出油泵电机、机械计量器连续点击、燃油流过软管、油枪锁扣、自动跳枪、油表动作、挡位接合、悬挂吱响，以及车队整体向前挪动一个车位的声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 18｜发福的中年人｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-18` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-18`，建议文件名 `dodge_charger_shot_18_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-18](dodge_charger_2x2_storyboard_prompts.md#board-18)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：排队车主看向前方，镜头沿车队向右移动；画面已经具备下一镜的视觉入口——横移运动不停，车队车身逐渐变为左右分屏的两代 Charger。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。按“中央分割线，两个车辆同步起步但速度反差强烈；右侧跟随更慢”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：右侧 1975 车型停在酒店展台般的灯光下；画面已经具备下一镜的视觉入口——酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。  
**镜头**：中央分割线，两个车辆同步起步但速度反差强烈；右侧跟随更慢。  
**旁白**：战马越来越大、越来越软，曾经的街头霸王，像发福后赴宴的中年人。

**H3原声（无旁白、无配乐）**：让左右对比保持独立声道：早期 Charger 一侧拥有敏锐的大排量油门响应、紧实传动接合、后胎短鸣、硬朗悬挂动作和开放排气；后期豪华化车型一侧则是被抑制的排放时代 V8、液力变矩器滑差、迟缓加速、柔软弹簧压缩、车身吱响、沉闷排气和更宽泛的胎噪。

**中文提示词**：9 秒 2D 对比动画，左边早期紧绷肌肉车，右边后期更大更软的豪华车型；同一起步动作形成反差，不把车拟人成真人，不做搞笑脸。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the gloss-black 1968 Dodge Charger R/T fully shown on the left half of <Picture 1>, preserving its two-door coke-bottle body, low stance, concealed lamps, and period wheels.
<Subject 2> is the B5 Blue-style metallic-blue 1975 Dodge Charger SE fully shown on the right half of <Picture 1>, preserving its larger two-door personal-luxury body, formal roof, chrome bumpers, and taller stance.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - compact visual tension remains stable.
<Subject 2> (appears in [Shot 1]): fully_preserved - larger scale and softer motion remain readable without anthropomorphic facial features.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the exact split-screen composition and polished cartoon-animation style of <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, mechanically accurate forms, rich colors, and subtle paper texture. Preserve both distinct vehicles exactly; never morph, merge, swap, or duplicate their components. [Shot 1] On the left, <Subject 1> launches toward screen right with a firm rear squat and one brief tire chirp. On the right, <Subject 2> begins from the matching position but rolls slowly toward the formal hotel entrance; its softer suspension rises and settles twice. Keep the split line fixed, both wheel centers aligned, and both bodies at equal visual scale. Neither car gains a face or human expression. Synchronized diegetic audio: Keep the comparison in two distinct channels: the early Charger side delivers a sharp big-block throttle response, firm driveline take-up, rear-tire chirp, tight suspension movement, and open exhaust; the later luxury-era side answers with a muted emissions-era V8, torque-converter slip, delayed acceleration, soft spring compression, body creak, subdued exhaust, and broad tire noise. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: continue the same rightward camera movement; queued body panels transform cleanly into the split-screen early Charger and B5 Blue 1975 Charger SE. Continuity out: the B5 Blue 1975 car stops under formal display lighting as vertical hotel columns align with the next auto-show structure.
overall_soundscape:
Keep the comparison in two distinct channels: the early Charger side delivers a sharp big-block throttle response, firm driveline take-up, rear-tire chirp, tight suspension movement, and open exhaust; the later luxury-era side answers with a muted emissions-era V8, torque-converter slip, delayed acceleration, soft spring compression, body creak, subdued exhaust, and broad tire noise. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片左半边已经包含亮黑色1968 Charger R/T，右半边已经包含B5 Blue金属蓝1975 Charger SE，两车的造型、颜色、比例和分屏构图均由该图提供。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 18｜发福的中年人｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
同一构图左右对比：左侧年轻战马在红绿灯前蓄势，右侧后期大型软悬挂车型缓慢驶向晚宴，车身起伏明显。
 镜头执行：
中央分割线，两个车辆同步起步但速度反差强烈；右侧跟随更慢。
 制作要求：
9 秒 2D 对比动画，左边早期紧绷肌肉车，右边后期更大更软的豪华车型；同一起步动作形成反差，不把车拟人成真人，不做搞笑脸。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
横移运动不停，车队车身逐渐变为左右分屏的两代 Charger

连续性结束：
右侧 1975 车型停在酒店展台般的灯光下

整体声景：
让左右对比保持独立声道：早期 Charger 一侧拥有敏锐的大排量油门响应、紧实传动接合、后胎短鸣、硬朗悬挂动作和开放排气；后期豪华化车型一侧则是被抑制的排放时代 V8、液力变矩器滑差、迟缓加速、柔软弹簧压缩、车身吱响、沉闷排气和更宽泛的胎噪。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 19｜八十年代的错位｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-19` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-19`，建议文件名 `dodge_charger_shot_19_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-19](dodge_charger_2x2_storyboard_prompts.md#board-19)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：右侧 1975 车型停在酒店展台般的灯光下；画面已经具备下一镜的视觉入口——酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。按“海报快速上卷后俯冲进横置发动机，沿皮带、变速器和CV轴横移到前轮接地点，再拉远显示前驱车身姿态”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。观众错愕反应压缩为最后0.7秒。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：车迷放下相机，最后一次快门闪光把画面照白；画面已经具备下一镜的视觉入口——白光下降成车库门下的一条光缝，车库随即关闭。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。观众错愕反应压缩为最后0.7秒。  
**镜头**：海报快速上卷后俯冲进横置发动机，沿皮带、变速器和CV轴横移到前轮接地点，再拉远显示前驱车身姿态。  
**旁白**：八十年代，道奇甚至把 Charger 之名贴上前驱四缸小车，车迷几乎无法接受。

**H3原声（无旁白、无配乐）**：用小排量直列四缸的启动机和偏尖的点火声揭示八十年代的错位感，随后突出轻质皮带与冷却风扇、前置变速驱动桥齿轮啮合、等速万向节动作、前驱轮压上展台滚筒、单薄排气脉冲、展台电机、相机快门和荧光灯镇流器嗡声；观众完全安静。

**中文提示词**：10 秒 1980 年代车展 2D 动画，经典大车海报揭开后出现紧凑前驱四缸车，观众只用表情反应、不说话；避免嘲讽具体人群。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a small fictionalized 1980s front-wheel-drive four-cylinder hatchback wearing the Charger name concept, with compact proportions and no unstable text rendering.
<Subject 2> is a small group of original longtime car enthusiasts in period clothing.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - compact front-drive proportions remain stable.
<Subject 2> (appears in [Shot 2]): fully_preserved - the group reacts silently without caricature.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses colorful 1980s 2D cel animation with geometric display lights and slight VHS grain. [Shot 1] The classic long-hood banner rolls upward in under 0.8 seconds, revealing <Subject 1>, the blue-and-silver 1983 Shelby Charger accelerating on display rollers. A cutaway layer exposes the transverse four-cylinder, rotating belt drive, transaxle, and both front CV shafts. The camera dives through this power path and exits at the front tire contact patch as the front wheels pull against the rollers while the rear wheels merely follow. The compact hatchback rocks forward under front-drive load. <Subject 2>'s confused audience reaction is limited to the final 0.7 seconds and contains no speech. Every visible person's lips remain closed.
Synchronized diegetic audio: Reveal the 1980s mismatch through a small inline-four starter and buzzy ignition, light belt and cooling-fan whir, front transaxle gear mesh, CV-joint articulation, front driven tires loading the display rollers, thin exhaust pulses, electric turntable motor, camera shutters, and fluorescent ballast hum; the audience remains completely silent. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the formal columns become an electric-blue and magenta 1980s auto-show frame; the classic silhouette is now the banner that rolls away. Continuity out: a final camera flash turns the entire frame clean white.
overall_soundscape:
Reveal the 1980s mismatch through a small inline-four starter and buzzy ignition, light belt and cooling-fan whir, front transaxle gear mesh, CV-joint articulation, front driven tires loading the display rollers, thin exhaust pulses, electric turntable motor, camera shutters, and fluorescent ballast hum; the audience remains completely silent. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1983>`：1983 Dodge Shelby Charger L-body，Santa Fe Blue 风格深蓝、银色车身条纹。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 19｜八十年代的错位｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
经典海报在0.8秒内卷起，立即露出深蓝银条纹1983 Shelby Charger正在滚筒台加速；半透明机舱剖面显示横置四缸、皮带与前半轴，前轮由CV轴驱动高速旋转，后轮仅被滚筒带动。观众错愕反应压缩为最后0.7秒。
 镜头执行：
海报快速上卷后俯冲进横置发动机，沿皮带、变速器和CV轴横移到前轮接地点，再拉远显示前驱车身姿态。
 制作要求：
10 秒 1980 年代车展 2D 动画，经典大车海报揭开后出现紧凑前驱四缸车，观众只用表情反应、不说话；避免嘲讽具体人群。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
酒店立柱变成 1980 年代车展展架，经典车轮廓变为卷起的海报

连续性结束：
车迷放下相机，最后一次快门闪光把画面照白

整体声景：
用小排量直列四缸的启动机和偏尖的点火声揭示八十年代的错位感，随后突出轻质皮带与冷却风扇、前置变速驱动桥齿轮啮合、等速万向节动作、前驱轮压上展台滚筒、单薄排气脉冲、展台电机、相机快门和荧光灯镇流器嗡声；观众完全安静。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 20｜沉默二十年｜8 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-20` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-20`，建议文件名 `dodge_charger_shot_20_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-20](dodge_charger_2x2_storyboard_prompts.md#board-20)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：车迷放下相机，最后一次快门闪光把画面照白；画面已经具备下一镜的视觉入口——白光下降成车库门下的一条光缝，车库随即关闭。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.4s＝第一阶段动作：同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下；日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。按“正面同机位保持车库结构稳定，微距推进旋转飞轮并利用零件运动完成时间流逝；结尾从飞轮孔位匹配下一镜亮起的双车灯”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.2s＝动作高潮：同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下。日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 7.5–8.0s＝共享边界关键帧：黑暗空车位中，一束光从左向右扫过墙面；画面已经具备下一镜的视觉入口——光束扫到画面中央时，两盏 2006 车型前灯同时点亮。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下。日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。  
**镜头**：正面同机位保持车库结构稳定，微距推进旋转飞轮并利用零件运动完成时间流逝；结尾从飞轮孔位匹配下一镜亮起的双车灯。  
**旁白**：性能版本没能挽回灵魂，真正的战马就此沉默了近二十年。

**H3原声（无旁白、无配乐）**：让机械声分阶段消失：棘轮扳手和工具落位、液压举升机下降、变速箱空挡滑行、轴承余转、飞轮逐圈减速、单滴机油落下、车库门链条及金属门板闭合，最后只剩封闭车库的通风气流和尘埃落定。

**中文提示词**：8 秒克制的 2D 时间流逝动画，老车库门关上，日历快速翻页，尘埃堆积，空车位留白；无人物，无多余文字。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is an empty private garage containing a fading chalk-like outline of a classic Charger on the back wall.
summary:
[keyframe completion + reference generation] A 8-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the empty bay and fading outline remain the central motif.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses subdued 2D hand-painted animation with long shadows and fine dust. [Shot 1] In the matched empty garage of <Subject 1>, a classic Charger powertrain rests on a service lift as a compressed mechanical time-lapse begins. Intake hardware, valvetrain, crankshaft, transmission, and propshaft separate in clean layers and retreat into darkness one after another. The flywheel continues spinning after the other assemblies fade; its speed steadily decays until it stops. Calendar pages and settling dust cross the background only briefly. The static camera then pushes into two circular flywheel openings as a thin beam sweeps across them, preparing the matched pair of headlamps in the next shot. Synchronized diegetic audio: Let machinery fall silent in stages: ratchet clicks and tool placement, hydraulic-lift descent, a gearbox coasting in neutral, bearing whir, flywheel rotation slowing pulse by pulse, one oil drip, garage-door chain and metal slats closing, then only the sealed garage's ventilation draft and settling dust. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the white camera flash narrows into the bright horizontal gap beneath a closing garage door. Continuity out: after the garage becomes dark, one beam of light sweeps left to right across the empty bay and reaches center frame.
overall_soundscape:
Let machinery fall silent in stages: ratchet clicks and tool placement, hydraulic-lift descent, a gearbox coasting in neutral, bearing whir, flywheel rotation slowing pulse by pulse, one oil drip, garage-door chain and metal slats closing, then only the sealed garage's ventilation draft and settling dust. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_1968>`：1968 Dodge Charger R/T 亮黑色，仅用于墙上逐渐消失的经典车轮廓。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 20｜沉默二十年｜8 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
同机位车库内，一套经典Charger动力总成在升降架上被快速拆分：进气、气门机构、曲轴、变速器和传动轴依次停止并退入阴影，最后飞轮转速越来越慢直至停下。日历和灰尘只作短促时间层，结尾一道光扫过静止飞轮。
 镜头执行：
正面同机位保持车库结构稳定，微距推进旋转飞轮并利用零件运动完成时间流逝；结尾从飞轮孔位匹配下一镜亮起的双车灯。
 制作要求：
8 秒克制的 2D 时间流逝动画，老车库门关上，日历快速翻页，尘埃堆积，空车位留白；无人物，无多余文字。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
白光下降成车库门下的一条光缝，车库随即关闭

连续性结束：
黑暗空车位中，一束光从左向右扫过墙面

整体声景：
让机械声分阶段消失：棘轮扳手和工具落位、液压举升机下降、变速箱空挡滑行、轴承余转、飞轮逐圈减速、单滴机油落下、车库门链条及金属门板闭合，最后只剩封闭车库的通风气流和尘埃落定。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 21｜2006，V8 复活｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-21` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-21`，建议文件名 `dodge_charger_shot_21_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-21](dodge_charger_2x2_storyboard_prompts.md#board-21)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：黑暗空车位中，一束光从左向右扫过墙面；画面已经具备下一镜的视觉入口——光束扫到画面中央时，两盏 2006 车型前灯同时点亮。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。按“正面静止承接上一镜，点火后缓慢后拉，让车完整出现”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：2006 车型驶到阳光中，摄影机恰好落在完整左侧面；画面已经具备下一镜的视觉入口——下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。  
**镜头**：正面静止承接上一镜，点火后缓慢后拉，让车完整出现。  
**旁白**：直到 2006 年：后驱回归，HEMI V8 回归，熟悉的美式咆哮终于再次醒来。

**H3原声（无旁白、无配乐）**：让 2006 年的复活一听即明：燃油系统预供、启动继电器与齿轮转动、6.1 升 HEMI 点火后进入深沉冷怠速、附件皮带旋转、双排气脉冲在空车库中宽阔回荡、自动挡定位、传动接合、车库门链条，以及后轮滚向日光的声音。

**中文提示词**：10 秒二维复活动画，空车库黑暗中车灯点亮，2006 四门肌肉轿车启动驶出，车身机械振动轻微真实，不与现代参考图完全相同。年份“2006”短暂出现。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a historically inspired 2006 four-door Charger with rear-drive proportions, a long hood, high beltline, and period-correct wheels; it is distinct from the later wide-body car in <Picture 1>.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the 2006 four-door geometry stays stable and era-appropriate.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses polished 2D cel animation with strong shadow-to-light contrast. [Shot 1] The empty garage from the prior visual is black until two headlamps ignite. <Subject 1> becomes visible as the camera pulls out slowly: four doors, long hood, and rear-drive stance are clear. The engine catches, sending one subtle mechanical shiver through the hood and mirrors. The clean text "2006" appears briefly. The garage door rises and <Subject 1> drives toward warm daylight, never changing shape. No on-screen speaker appears.
Synchronized diegetic audio: Make the 2006 return unmistakable: fuel-system prime, starter-solenoid clack and pinion crank, the 6.1-liter HEMI catching into a deep cold idle, accessory-belt whir, broad twin-exhaust pulses reverberating through the empty garage, automatic-selector detent, driveline take-up, garage-door chain, and rear tires rolling into daylight. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: when the sweeping beam reaches center frame, it becomes the two headlamps of the TorRed 2006 Charger switching on in the same dark garage. Continuity out: the red car drives into daylight and the camera settles into a complete left-side profile.
overall_soundscape:
Make the 2006 return unmistakable: fuel-system prime, starter-solenoid clack and pinion crank, the 6.1-liter HEMI catching into a deep cold idle, accessory-belt whir, broad twin-exhaust pulses reverberating through the empty garage, automatic-selector detent, driveline take-up, garage-door chain, and rear tires rolling into daylight. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_2006>`：2006 Dodge Charger SRT8，TorRed 风格鲜红、深色五辐轮毂。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 21｜2006，V8 复活｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
上一镜空车位中，两盏车灯点亮；2006 四门 Charger 从黑暗启动，HEMI 发动机振动通过引擎盖传到车身，驶出车库。
 镜头执行：
正面静止承接上一镜，点火后缓慢后拉，让车完整出现。
 制作要求：
10 秒二维复活动画，空车库黑暗中车灯点亮，2006 四门肌肉轿车启动驶出，车身机械振动轻微真实，不与现代参考图完全相同。年份“2006”短暂出现。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
光束扫到画面中央时，两盏 2006 车型前灯同时点亮

连续性结束：
2006 车型驶到阳光中，摄影机恰好落在完整左侧面

整体声景：
让 2006 年的复活一听即明：燃油系统预供、启动继电器与齿轮转动、6.1 升 HEMI 点火后进入深沉冷怠速、附件皮带旋转、双排气脉冲在空车库中宽阔回荡、自动挡定位、传动接合、车库门链条，以及后轮滚向日光的声音。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 22｜四门争议｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-22` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-22`，建议文件名 `dodge_charger_shot_22_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-22](dodge_charger_2x2_storyboard_prompts.md#board-22)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：2006 车型驶到阳光中，摄影机恰好落在完整左侧面；画面已经具备下一镜的视觉入口——下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。按“纯侧面快速追随门锁节奏，微距穿过锁舌和B柱后落到传动轴与后轮，最终低位跟拍车辆向右起步”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。1968双门剪影只在背景保持1秒对照后被尾烟擦除。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：后门轮廓高亮，镜头推近后门把手；画面已经具备下一镜的视觉入口——同一个把手被父亲拉开，背景自然变成郊区住宅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。1968双门剪影只在背景保持1秒对照后被尾烟擦除。  
**镜头**：纯侧面快速追随门锁节奏，微距穿过锁舌和B柱后落到传动轴与后轮，最终低位跟拍车辆向右起步。  
**旁白**：争议也随之而来——它从双门轿跑，变成了四门轿车。

**H3原声（无旁白、无配乐）**：以四次彼此分明的车门锁扣声作为开场节奏，每次都保留锁舌进入锁扣的细节；随后接启动机、6.1 升 HEMI 点火、液力变矩器加载、传动轴与差速器旋转、后悬挂下沉、驱动轮咬地，以及四门车离开双门剪影时密集有力的排气脉冲。

**中文提示词**：9 秒 2D 设计分析动画，2006 四门侧面稳定，四门轮廓逐一高亮，背后双门剪影对比；不生成争吵人群或文字评论。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the vivid TorRed-style 2006 Dodge Charger SRT8 in the foreground of <Picture 1>, shown in exact side profile with four clearly separated doors and stable handles.
<Subject 2> is the translucent gloss-black 1968 Dodge Charger R/T two-door side silhouette already positioned behind <Subject 1> in <Picture 1> for proportion comparison.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - four-door layout and body proportions remain exact.
<Subject 2> (appears in [Shot 1]): weak_reference - only the classic two-door silhouette is retained.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the polished 2D cartoon design-comparison composition in <Picture 1>. Preserve the TorRed four-door car and the translucent gloss-black two-door silhouette as two independent layers; do not morph them or exchange doors, rooflines, wheels, or body panels. [Shot 1] In exact side profile, <Subject 1>'s four doors close in a rapid piston-like sequence. Brief cutaway inserts show each latch tongue entering its striker without changing the body seams. When the fourth latch locks, the HEMI fires, the propshaft rotates, the rear suspension squats, and the TorRed four-door car launches toward screen right. <Subject 2>, the black 1968 two-door silhouette, remains behind for only one second as a comparison layer before the moving red car's exhaust haze wipes it away. The camera follows the latch rhythm, dives beneath the sill to the driveline, and exits beside the driven rear wheel. No human is visible.
Synchronized diegetic audio: Use four separate door-latch clacks as the opening rhythm, each with latch tongue and striker detail; follow with starter engagement, 6.1-liter HEMI ignition, torque-converter load, propshaft and differential rotation, rear-suspension squat, driven-tire bite, and a dense exhaust pulse as the four-door car leaves the comparison silhouette. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: preserve the TorRed 2006 car at the same size and exact left-side profile while the real background simplifies into a dark design studio. Continuity out: the camera pushes toward the illuminated rear-door handle until it fills the central composition.
overall_soundscape:
Use four separate door-latch clacks as the opening rhythm, each with latch tongue and striker detail; follow with starter engagement, 6.1-liter HEMI ignition, torque-converter load, propshaft and differential rotation, rear-suspension squat, driven-tire bite, and a dense exhaust pulse as the four-door car leaves the comparison silhouette. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片中已经包含TorRed红色2006四门Charger完整侧面，以及后方亮黑色1968双门Charger半透明侧面剪影。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 22｜四门争议｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
TorRed红色2006四门Charger的四个车门以活塞般节奏依次合拢，门锁剖面同步咬合；最后一扇门扣紧时HEMI点火，传动轴转动、后悬下沉，四门车向右强劲起步。1968双门剪影只在背景保持1秒对照后被尾烟擦除。
 镜头执行：
纯侧面快速追随门锁节奏，微距穿过锁舌和B柱后落到传动轴与后轮，最终低位跟拍车辆向右起步。
 制作要求：
9 秒 2D 设计分析动画，2006 四门侧面稳定，四门轮廓逐一高亮，背后双门剪影对比；不生成争吵人群或文字评论。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
下一镜保持同一左侧正投影与车身尺寸，背景抽象成设计棚

连续性结束：
后门轮廓高亮，镜头推近后门把手

整体声景：
以四次彼此分明的车门锁扣声作为开场节奏，每次都保留锁舌进入锁扣的细节；随后接启动机、6.1 升 HEMI 点火、液力变矩器加载、传动轴与差速器旋转、后悬挂下沉、驱动轮咬地，以及四门车离开双门剪影时密集有力的排气脉冲。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 23｜热血与生活｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-23` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-23`，建议文件名 `dodge_charger_shot_23_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-23](dodge_charger_2x2_storyboard_prompts.md#board-23)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：后门轮廓高亮，镜头推近后门把手；画面已经具备下一镜的视觉入口——同一个把手被父亲拉开，背景自然变成郊区住宅。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。按“卡扣微距通过金属锁止声匹配到排挡与传动轴，随后20mm贴后轮并行跟拍，再从悬挂上抬到稳定车厢”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。外部轮胎、悬挂压缩与换挡动作占主要篇幅，车内孩子与父亲只显示稳定坐姿和掠过窗景。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：家庭车辆平稳行驶，侧窗反射掠过一块蓝天；画面已经具备下一镜的视觉入口——蓝色反射变成高速公路后视镜天空，警车从镜中出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。外部轮胎、悬挂压缩与换挡动作占主要篇幅，车内孩子与父亲只显示稳定坐姿和掠过窗景。  
**镜头**：卡扣微距通过金属锁止声匹配到排挡与传动轴，随后20mm贴后轮并行跟拍，再从悬挂上抬到稳定车厢。  
**旁白**：可四扇门、后排和儿童座椅，让成家的车迷终于能把热血与生活装进同一台车。

**H3原声（无旁白、无配乐）**：家庭场景不生成人声，同时突出儿童座椅插扣和安全带棘轮、后门铰链及锁扣、点火与 6.1 升 HEMI 怠速、挡杆定位、平顺的液力变矩器接合、舒缓悬挂压缩、稳定胎噪、被座舱抑制的低频发动机震动、空调气流和道路风声。

**中文提示词**：10 秒温暖 2D 动画，原创父亲正确固定儿童座椅并关门，孩子已安全扣好；车辆平稳行驶，不烧胎不超速。2006 四门造型一致，人物不说话。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the 2006 four-door Charger established earlier.
<Subject 2> is an original young father in casual clothing.
<Subject 3> is a securely installed child safety seat with a properly restrained child.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - body, doors, and cabin remain stable.
<Subject 2> (appears in [Shot 1], [Shot 2]): fully_preserved - the father performs safe, ordinary actions and stays silent.
<Subject 3> (appears in [Shot 1], [Shot 3]): fully_preserved - the seat and restraint remain correctly positioned.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses warm 2D cel animation in a quiet suburban morning. [Shot 1] The family setup is compressed into the first 1.5 seconds: <Subject 2> locks <Subject 3> into place, tugs the harness once, and closes the rear door. A match cut links the buckle click to the gear selector engaging. The remainder is automotive motion: <Subject 1>'s driveline loads, the rear suspension compresses smoothly, and the TorRed 2006 Charger accelerates along a closed scenic road. A 20mm wheel-level camera tracks the rotating rear tire, rises through the working suspension, and reveals a stable cabin with the father focused ahead and the child watching scenery pass. No burnout or unsafe speed occurs. All visible lips remain closed.
Synchronized diegetic audio: Keep the family scene free of voices while foregrounding the child-seat buckle and harness ratchet, rear-door hinge and latch, ignition and 6.1-liter HEMI idle, selector detent, smooth torque-converter take-up, compliant suspension compression, steady tire hum, subdued cabin bass vibration, ventilation airflow, and passing-road wind. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: a father hand grasps the exact illuminated rear-door handle from the previous shot and opens the TorRed car rear door in a suburban driveway. Continuity out: while the family car cruises right, a blue-sky reflection sweeps across the side window and fills the frame.
overall_soundscape:
Keep the family scene free of voices while foregrounding the child-seat buckle and harness ratchet, rear-door hinge and latch, ignition and 6.1-liter HEMI idle, selector detent, smooth torque-converter take-up, compliant suspension compression, steady tire hum, subdued cabin bass vibration, ventilation airflow, and passing-road wind. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_2006>`：2006 Dodge Charger SRT8，TorRed 风格鲜红；同时参考后排与儿童座椅空间结构。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 23｜热血与生活｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
儿童座椅卡扣与后门关闭压缩在前1.5秒；随后红色2006 Charger挂挡起步，传动与后悬受力，车身在封闭风景道路平顺加速。外部轮胎、悬挂压缩与换挡动作占主要篇幅，车内孩子与父亲只显示稳定坐姿和掠过窗景。
 镜头执行：
卡扣微距通过金属锁止声匹配到排挡与传动轴，随后20mm贴后轮并行跟拍，再从悬挂上抬到稳定车厢。
 制作要求：
10 秒温暖 2D 动画，原创父亲正确固定儿童座椅并关门，孩子已安全扣好；车辆平稳行驶，不烧胎不超速。2006 四门造型一致，人物不说话。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
同一个把手被父亲拉开，背景自然变成郊区住宅

连续性结束：
家庭车辆平稳行驶，侧窗反射掠过一块蓝天

整体声景：
家庭场景不生成人声，同时突出儿童座椅插扣和安全带棘轮、后门铰链及锁扣、点火与 6.1 升 HEMI 怠速、挡杆定位、平顺的液力变矩器接合、舒缓悬挂压缩、稳定胎噪、被座舱抑制的低频发动机震动、空调气流和道路风声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 24｜后视镜里的警车｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-24` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-24`，建议文件名 `dodge_charger_shot_24_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-24](dodge_charger_2x2_storyboard_prompts.md#board-24)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：家庭车辆平稳行驶，侧窗反射掠过一块蓝天；画面已经具备下一镜的视觉入口——蓝色反射变成高速公路后视镜天空，警车从镜中出现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。按“85mm后视镜压缩视角迅速匹配切到油门连杆、节气门、制动卡钳和速度表，最后回到镜中警车占满画面”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。人物情绪取消，全部用脚、机构和仪表的因果动作表现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：速度表针下降，红色指针停在安全速度；画面已经具备下一镜的视觉入口——红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。人物情绪取消，全部用脚、机构和仪表的因果动作表现。  
**镜头**：85mm后视镜压缩视角迅速匹配切到油门连杆、节气门、制动卡钳和速度表，最后回到镜中警车占满画面。  
**旁白**：它也成了经典警车：黑色车身贴近后视镜，很多人会本能地松开油门。

**H3原声（无旁白、无配乐）**：先保持稳定的高速胎噪与风声，再随着前车驾驶员收油清楚降低：节气门关闭、进排气压力回落、制动踏板铰链动作、液压传到卡钳、刹车片摩擦仍在旋转的制动盘，车速逐步下降；后方警用 Charger 保留克制的 V8 与胎噪，绝不出现警笛、无线电或人声。

**中文提示词**：9 秒 2D 公路动画，现代黑色警车造型参考 `<Picture 1>`，只靠近不追逐；驾驶员安全松油门，速度表下降，警灯未必开启。人物保持安静。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the modern four-door sedan from <Picture 1> adapted into a restrained black highway-patrol vehicle while preserving body geometry, wheels, and lamps.
<Subject 2> is an unseen ordinary driver's shoe and lower leg.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): partially_preserved - reference geometry remains while patrol livery and equipment are added.
<Subject 2> (appears in [Shot 2]): fully_preserved - the foot safely lifts from the accelerator.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses clean 2D cel animation with bright interstate light and restrained motion. [Shot 1] <Subject 1> grows steadily larger in the rear-view mirror. The sequence immediately turns mechanical: <Subject 2>'s foot lifts from the accelerator, a matched cut shows the throttle blade closing, then light brake-pedal travel sends hydraulic pressure to a caliper squeezing a still-rotating rotor. The analog speedometer needle drops as road speed bleeds away. An 85mm compressed mirror view returns for the final beat with the police Charger filling more of the glass but maintaining a legal lane and no active pursuit. No face or emotional reaction interrupts the control-to-mechanism cause-and-effect chain. No face or speaking mouth is shown.
Synchronized diegetic audio: Begin with steady highway tire and wind noise, then clearly reduce them as the lead driver's foot lifts: throttle blade closes, intake and exhaust pressure fall, brake-pedal hinge moves, hydraulic pressure reaches the calipers, pads scrub the rotating rotors, and road speed decays; retain the police Charger's restrained V8 and tire spray behind, with no siren, radio, or voice. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the blue window reflection becomes blue sky inside a highway rear-view mirror; the black patrol version of the F8 Green wide-body car approaches behind. Continuity out: the red speedometer needle lowers and holds at a safe speed, centered against a dark dial.
overall_soundscape:
Begin with steady highway tire and wind noise, then clearly reduce them as the lead driver's foot lifts: throttle blade closes, intake and exhaust pressure fall, brake-pedal hinge moves, hydraulic pressure reaches the calipers, pads scrub the rotating rotors, and road speed decays; retain the police Charger's restrained V8 and tire spray behind, with no siren, radio, or voice. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深绿；在此基础上增加黑色高速巡警涂装。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 24｜后视镜里的警车｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
后视镜内警用深绿2021 Charger持续逼近；驾驶员抬离油门时，节气门蝶阀同步关闭，随后制动踏板轻压、液压卡钳夹紧旋转刹车盘，速度表指针快速回落。人物情绪取消，全部用脚、机构和仪表的因果动作表现。
 镜头执行：
85mm后视镜压缩视角迅速匹配切到油门连杆、节气门、制动卡钳和速度表，最后回到镜中警车占满画面。
 制作要求：
9 秒 2D 公路动画，现代黑色警车造型参考 `<Picture 1>`，只靠近不追逐；驾驶员安全松油门，速度表下降，警灯未必开启。人物保持安静，音轨不生成人声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
蓝色反射变成高速公路后视镜天空，警车从镜中出现

连续性结束：
速度表针下降，红色指针停在安全速度

整体声景：
先保持稳定的高速胎噪与风声，再随着前车驾驶员收油清楚降低：节气门关闭、进排气压力回落、制动踏板铰链动作、液压传到卡钳、刹车片摩擦仍在旋转的制动盘，车速逐步下降；后方警用 Charger 保留克制的 V8 与胎噪，绝不出现警笛、无线电或人声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 25｜夜色宽体｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-25` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-25`，建议文件名 `dodge_charger_shot_25_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-25](dodge_charger_2x2_storyboard_prompts.md#board-25)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：速度表针下降，红色指针停在安全速度；画面已经具备下一镜的视觉入口——红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。按“20mm超低机位从前轮开始贴地并行追车，红卡钳保持固定而轮毂旋转；镜头沿车侧加速环绕到车尾，跟随尾灯和双排气冲下坡道”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：环绕至车尾，贯穿尾灯完全点亮，车辆准备起步；画面已经具备下一镜的视觉入口——尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。  
**镜头**：20mm超低机位从前轮开始贴地并行追车，红卡钳保持固定而轮毂旋转；镜头沿车侧加速环绕到车尾，跟随尾灯和双排气冲下坡道。  
**旁白**：最后一代把宽体、低趴、大轮毂和贯穿尾灯全部拉满，像一头伏在夜里的野兽。

**H3原声（无旁白、无配乐）**：突出 2021 Hellcat 的燃油预供、启动机、6.2 升机械增压 HEMI 点火、密集低怠速、增压器齿轮与皮带运转、推动混凝土结构震动的排气脉冲、挡位接合、轮胎压过坡道、悬挂受力、逐渐增强的进气，以及被停车楼混响塑形的深沉排气上扬。

**中文提示词**：10 秒高质量 2D 手绘展示，严格参考灰色现代四门三视图，宽体、轮毂、红卡钳、尾灯全部一致；停车楼慢速 180 度环绕，车静止，灯光扫过，禁止车身变形。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the deep metallic-green modern four-door wide-body muscle sedan from <Picture 1>, preserving exact stance, fender width, hood vents, wheels, red calipers, four-door seams, spoiler, and rear lamp geometry.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - all reference geometry, grey paint, wheels, brakes, and lamp signature remain unchanged.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video closely matches <Picture 1>'s polished 2D hand-drawn cel style, with clean dark outlines, controlled grey shading, and stable mechanical geometry. [Shot 1] <Subject 1> fires its supercharged V8 in the shadowed parking structure, sending a controlled tremor through the hood and mirrors. The deep-green wide-body car engages gear and begins rolling. A 20mm ultra-low camera tracks beside the rotating front wheel while the red caliper remains fixed and mechanically coherent; sequential ceiling lights race across the arch, four-door flank, and rear haunch. The rear suspension then squats, the full-width tail lamp illuminates, and the car accelerates toward screen right down the ramp. The camera completes its arc while moving with the car rather than orbiting a stationary display object. No person is visible.
Synchronized diegetic audio: Foreground the 2021 Hellcat's fuel prime, starter crank, 6.2-liter supercharged HEMI ignition, dense low idle, supercharger gear and belt whir, exhaust pulses shaking the concrete structure, selector engagement, tire tread on the ramp, suspension loading, rising induction, and a deep exhaust surge shaped by parking-garage echoes. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the centered red speedometer needle becomes a short red ceiling-light reflection inside a cyan-lit parking structure, then sweeps onto the F8 Green car. Continuity out: the rear lamp illuminates completely and its red horizontal light wipes across the frame.
overall_soundscape:
Foreground the 2021 Hellcat's fuel prime, starter crank, 6.2-liter supercharged HEMI ignition, dense low idle, supercharger gear and belt whir, exhaust pulses shaking the concrete structure, selector engagement, tire tread on the ramp, suspension loading, rising induction, and a deep exhaust surge shaped by parking-garage echoes. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深金属绿、红卡钳。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 25｜夜色宽体｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
深绿色2021宽体Charger在停车楼阴影中点火，增压V8让引擎盖与后视镜轻颤；车辆挂挡缓慢滚动，顶部灯带沿旋转前轮、红卡钳、宽体轮拱和车侧高速扫过，随后后悬下沉、贯穿尾灯亮起，车辆沿坡道向右加速离开。
 镜头执行：
20mm超低机位从前轮开始贴地并行追车，红卡钳保持固定而轮毂旋转；镜头沿车侧加速环绕到车尾，跟随尾灯和双排气冲下坡道。
 制作要求：
10 秒高质量 2D 手绘展示，严格参考灰色现代四门三视图，宽体、轮毂、红卡钳、尾灯全部一致；停车楼慢速 180 度环绕，车静止，灯光扫过，禁止车身变形。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
红色指针变为停车楼顶部灯带的一小段红光，扫向现代宽体车

连续性结束：
环绕至车尾，贯穿尾灯完全点亮，车辆准备起步

整体声景：
突出 2021 Hellcat 的燃油预供、启动机、6.2 升机械增压 HEMI 点火、密集低怠速、增压器齿轮与皮带运转、推动混凝土结构震动的排气脉冲、挡位接合、轮胎压过坡道、悬挂受力、逐渐增强的进气，以及被停车楼混响塑形的深沉排气上扬。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 26｜地狱猫释放｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-26` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-26`，建议文件名 `dodge_charger_shot_26_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-26](dodge_charger_2x2_storyboard_prompts.md#board-26)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：环绕至车尾，贯穿尾灯完全点亮，车辆准备起步；画面已经具备下一镜的视觉入口——尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。按“侧面高速跟拍，切驾驶员胸前加速压迫感，再切终点远景”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：车辆冲过终点，速度图形的白色刻度拉成竖直线；画面已经具备下一镜的视觉入口——竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。  
**镜头**：侧面高速跟拍，切驾驶员胸前加速压迫感，再切终点远景。  
**旁白**：地狱猫更把功率推到七百匹以上；两吨多的四门轿车，三秒多就能破百。

**H3原声（无旁白、无配乐）**：让封闭测试道弹射呈现压倒性的机械层次：6.2 升机械增压 HEMI 燃烧、增压器尖啸、进气咆哮、排气压力、液力变矩器和传动轴加载、差速器扭转、后胎跳动与短促尖叫、悬挂下沉、两次强硬自动升挡、急剧增强的风噪，以及终点计时门硬件声。

**中文提示词**：10 秒封闭测试场动画，现代灰色宽体车严格参考图片，专业测试员系安全带、直线弹射，车辆不飞起、不蛇形。图形界面简洁无乱码；引擎与机械增压声突出。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the deep metallic-green modern wide-body sedan from <Picture 1>, preserving exact exterior geometry and four-door construction.
<Subject 2> is an original professional test driver wearing a helmet and secured harness.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - reference shape and components remain coherent under acceleration.
<Subject 2> (appears in [Shot 2]): fully_preserved - safety equipment and body position remain correct.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses dynamic 2D automotive cel animation on a clearly marked closed test strip. [Shot 1] <Subject 1> launches in perfect side profile; the rear squats, the front rises slightly, and a thin smoke ribbon remains at the start line. The camera tracks right at fast speed while the body stays rigid and wheels remain circular. [Shot 2] At 00:04.000, a cockpit close-up shows <Subject 2> pressed into the seat with both hands steady and lips closed. [Shot 3] At 00:06.000, a long telephoto view shows the car rapidly shrinking toward the timing gantry. Abstract gauge ticks rise without unreadable text. Synchronized diegetic audio: Make the closed-strip launch overwhelmingly mechanical: 6.2-liter supercharged HEMI combustion, supercharger scream, intake roar, exhaust pressure, torque-converter and driveshaft load, differential wind-up, rear-tire chatter and brief squeal, suspension squat, two hard automatic upshifts, rapidly increasing wind rush, and timing-gate hardware at the finish. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the horizontal red tail-lamp wipe reveals the same F8 Green car staged on a closed test-strip start line. Continuity out: after the car crosses the finish, white timing ticks stretch vertically and remain as a bright straight line.
overall_soundscape:
Make the closed-strip launch overwhelmingly mechanical: 6.2-liter supercharged HEMI combustion, supercharger scream, intake roar, exhaust pressure, torque-converter and driveshaft load, differential wind-up, rear-tire chatter and brief squeal, suspension squat, two hard automatic upshifts, rapidly increasing wind rush, and timing-gate hardware at the finish. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深金属绿、红卡钳。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 26｜地狱猫释放｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
封闭直线测试道，参考车从静止弹射；数字式速度图形只以抽象刻度表现，车辆在烟雾后迅速拉远，车身保持完整。
 镜头执行：
侧面高速跟拍，切驾驶员胸前加速压迫感，再切终点远景。
 制作要求：
10 秒封闭测试场动画，现代灰色宽体车严格参考图片，专业测试员系安全带、直线弹射，车辆不飞起、不蛇形。图形界面简洁无乱码；引擎与机械增压声突出。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
尾灯红光横向擦镜，露出封闭直线测试道起跑线上的同一台车

连续性结束：
车辆冲过终点，速度图形的白色刻度拉成竖直线

整体声景：
让封闭测试道弹射呈现压倒性的机械层次：6.2 升机械增压 HEMI 燃烧、增压器尖啸、进气咆哮、排气压力、液力变矩器和传动轴加载、差速器扭转、后胎跳动与短促尖叫、悬挂下沉、两次强硬自动升挡、急剧增强的风噪，以及终点计时门硬件声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 27｜逆着时代咆哮｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-27` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-27`，建议文件名 `dodge_charger_shot_27_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-27](dodge_charger_2x2_storyboard_prompts.md#board-27)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：车辆冲过终点，速度图形的白色刻度拉成竖直线；画面已经具备下一镜的视觉入口——竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。按“左右同步从能量源微距推进到转子、轴与滚筒接地点，最终右侧排气火焰擦过分割线转为下一镜蓝色电弧”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。工程师与效率图标压缩为背景。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：测功机排气产生一束受控橙色火焰并充满画面；画面已经具备下一镜的视觉入口——橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。工程师与效率图标压缩为背景。  
**镜头**：左右同步从能量源微距推进到转子、轴与滚筒接地点，最终右侧排气火焰擦过分割线转为下一镜蓝色电弧。  
**旁白**：别人研究省油和安静，道奇却在研究怎样让发动机更响、轮胎寿命更短。

**H3原声（无旁白、无配乐）**：让实验室对比干净且高度分离：电驱一侧包含接触器切换、逆变器脉冲、转子啸声、减速齿轮啮合、测功机滚筒和电池冷却风扇；Hellcat 一侧包含增压器转子尖啸、皮带张紧、6.2 升 V8 点火脉冲、轮胎压住滚筒的负载声、测功机轴承、冷却气流和一次受控排气炸响。

**中文提示词**：9 秒幽默但克制的 2D 分屏动画，左侧安静新能源实验室，右侧安全测功机房测试 V8，工程师戴护具，无危险靠近；最后排气火焰只做视觉转场。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 98> is the complete scene-and-composition reference established by <Picture 1>, including the correctly depicted vehicle or vehicles, environment, people, props, lighting direction, color design, camera viewpoint, and spatial layout.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a clean fictional efficiency laboratory using abstract battery and airflow icons.
<Subject 2> is a safe engine dynamometer cell with a supercharged V8, guarded machinery, and original engineers wearing hearing protection.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 98> (appears throughout [Shot 1] and any internal cuts): fully_preserved - the referenced location, vehicle identity, character placement, props, lighting direction, color relationships, and spatial layout remain consistent throughout the complete video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the quiet laboratory remains orderly and abstract.
<Subject 2> (appears in [Shot 1]): fully_preserved - guards, distance, and hearing protection remain in place.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
Use <Picture 1> as the complete scene and composition reference, not merely as a loose style guide. Preserve its correctly depicted vehicle, environment, people, props, lighting direction, color design, camera viewpoint, and spatial relationships; animate only the actions and camera developments explicitly described below. The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses precise 2D editorial cel animation in a symmetrical split screen. [Shot 1] Both halves begin inside moving hardware rather than on technicians. On the left, inverter pulses travel through blue bus bars into a fast-spinning electric rotor that drives a dyno drum. On the right, <Subject 2>'s supercharger rotors mesh, the belt pulls tight, the crankshaft accelerates, and the V8 loads its own drum. The two cameras push forward in perfect synchronization from energy source to rotating shaft to roller contact. Engineers and efficiency icons remain small background verification layers. The V8 produces one controlled orange exhaust flame that crosses the divider as a graphic wipe and becomes the blue electrical arc of the next shot. Engineers' lips remain closed.
Synchronized diegetic audio: Keep the laboratory comparison dry and highly separated: the electric side contributes contactor switching, inverter pulse, rotor whine, reduction-gear mesh, dyno-drum hum, and battery-cooling fans; the Hellcat side contributes supercharger rotor howl, belt tension, 6.2-liter V8 firing pulses, tire-on-roller load, dyno bearings, cooling airflow, and one controlled exhaust crack. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the vertical white timing line becomes the edge of the dynamometer cell safety glass while the engine is already under controlled load. Continuity out: one contained orange exhaust flame expands as a graphic wipe until orange fills the frame.
overall_soundscape:
Keep the laboratory comparison dry and highly separated: the electric side contributes contactor switching, inverter pulse, rotor whine, reduction-gear mesh, dyno-drum hum, and battery-cooling fans; the Hellcat side contributes supercharger rotor howl, belt tension, 6.2-liter V8 firing pulses, tire-on-roller load, dyno bearings, cooling airflow, and one controlled exhaust crack. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>。`<CarRef_2021>`：2021 Dodge Charger SRT Hellcat Redeye Widebody，F8 Green 深金属绿；另参考其机械增压 V8 测功机布局。 该图片同时负责正确车型、完整场景构图、人物道具、光线方向、年代色彩和统一二维卡通画风。

摘要：
镜头 27｜逆着时代咆哮｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
左右实验室都以机械运动为主：左侧电驱台架中逆变器脉冲、电机转子高速旋转并推动滚筒；右侧机械增压V8的双转子咬合、皮带拉紧、曲轴和测功机滚筒同步升速，排气短促喷火。工程师与效率图标压缩为背景。
 镜头执行：
左右同步从能量源微距推进到转子、轴与滚筒接地点，最终右侧排气火焰擦过分割线转为下一镜蓝色电弧。
 制作要求：
9 秒幽默但克制的 2D 分屏动画，左侧安静新能源实验室，右侧安全测功机房测试 V8，工程师戴护具，无危险靠近；最后排气火焰只做视觉转场。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
竖直线变成测功机房的隔音玻璃边框，V8 正在受控测试

连续性结束：
测功机排气产生一束受控橙色火焰并充满画面

整体声景：
让实验室对比干净且高度分离：电驱一侧包含接触器切换、逆变器脉冲、转子啸声、减速齿轮啮合、测功机滚筒和电池冷却风扇；Hellcat 一侧包含增压器转子尖啸、皮带张紧、6.2 升 V8 点火脉冲、轮胎压住滚筒的负载声、测功机轴承、冷却气流和一次受控排气炸响。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 28｜2024，电动化到来｜10 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-28` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-28`，建议文件名 `dodge_charger_shot_28_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-28](dodge_charger_2x2_storyboard_prompts.md#board-28)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：测功机排气产生一束受控橙色火焰并充满画面；画面已经具备下一镜的视觉入口——橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 3.0s＝第一阶段动作：橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。按“从蓝色电弧微距穿过逆变器、电机与半轴，匹配到20mm后轮接地点，再高速并行跟拍明橙车冲出，最后绕至贯穿尾灯”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 6.5s＝动作高潮：橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。模拟声浪只以车外硬件波纹短暂出现。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 9.5–10.0s＝共享边界关键帧：电动车尾灯点亮，透明电池图层从中线向左右展开；画面已经具备下一镜的视觉入口——展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。模拟声浪只以车外硬件波纹短暂出现。  
**镜头**：从蓝色电弧微距穿过逆变器、电机与半轴，匹配到20mm后轮接地点，再高速并行跟拍明橙车冲出，最后绕至贯穿尾灯。  
**旁白**：2024 年，电动战马登场：轮廓和声浪模拟仍在，发动机却离开了舞台。

**H3原声（无旁白、无配乐）**：用高压接触器吸合、冷却泵启动、逆变器切换、定子通电、平滑上扬的电机、减速齿轮与半轴负载、即时轮胎咬地、悬挂压缩、道路气流和电池冷却风明确识别 2024 Daytona 的电驱身份；车辆外部声学硬件可以发出克制的模拟脉冲，但绝不能出现活塞发动机、排气或音乐层。

**中文提示词**：10 秒 2D 未来汽车动画，现代电动四门肌肉车保留参考图的宽体气质但不出现排气烟；蓝色电弧转场，电池包和声波仅以透明技术图层短暂显示，年份“2024”清晰。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。

**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is a 2024 electric Charger interpretation that partially transfers <Picture 1>'s grey wide stance, muscular fenders, and continuous rear-light character while using a distinct electric-era front and underfloor battery.
<Subject 2> is a transparent technical overlay showing a flat battery pack and outward sound-wave rings, without fake engine pistons or exhaust smoke.
summary:
[keyframe completion + reference generation] A 10-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): attribute_transfer - wide stance and muscular visual character from <Picture 1> guide a distinct 2024 electric body.
<Subject 2> (appears in [Shot 1]): fully_preserved - battery and sound-wave concepts remain readable and mechanically separate.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses the same polished cartoon-animation style as <Picture 1>: hand-drawn 2D automotive illustration, stable dark contour lines, clean cel shading, simplified but mechanically accurate forms, rich era-specific colors, controlled cel-shaded contrast, and subtle paper texture. Preserve this exact visual language; do not switch to photorealism, live action, painterly rendering, anime character styling, or glossy 3D CGI. The target video uses sleek 2D cel animation with cool blue-grey lighting while retaining hand-drawn outlines. [Shot 1] The prior orange flame converts into a blue arc that closes <Subject 2>'s contactors. The camera travels through a transparent electric power chain: inverter pulses energize the stator, the motor rotor accelerates, and the half-shafts send instant torque toward the driven wheels. A match cut exits at <Subject 1>'s rear tire contact patch as the bright-orange 2024 Charger Daytona loads its suspension and launches from the mist toward screen right. A 20mm camera tracks beside the rotating wheel, then sweeps to the continuous tail lamp. Brief external acoustic-wave graphics appear near the sound hardware without inventing pistons, exhaust, or engine vibration. Synchronized diegetic audio: Identify the 2024 Daytona as electric through a high-current contactor clack, coolant-pump start, inverter switching, stator energizing, smooth motor rise, reduction-gear and half-shaft load, immediate tire bite, suspension compression, road rush, and battery-cooling airflow; the vehicle's external acoustic hardware may emit restrained synthesized pulses, but there is no piston engine, exhaust, or musical layer. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the orange flame cools into a blue electrical arc that travels over the floor and outlines the Peel Out orange 2024 Charger Daytona. Continuity out: the illuminated red rear lamp extends horizontally as the transparent battery layer opens from the center toward both sides.
overall_soundscape:
Identify the 2024 Daytona as electric through a high-current contactor clack, coolant-pump start, inverter switching, stator energizing, smooth motor rise, reduction-gear and half-shaft load, immediate tire bite, suspension compression, road rush, and battery-cooling airflow; the vehicle's external acoustic hardware may emit restrained synthesized pulses, but there is no piston engine, exhaust, or musical layer. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜使用的车型与颜色参考为：
`<CarRef_2024EV>`：2024 Dodge Charger Daytona Scat Pack 双门电动版，Peel Out 风格明橙、黑色车顶。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 28｜2024，电动化到来｜10 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
橙色火焰转成蓝色电弧后直接进入2024 Charger Daytona电驱链：接触器闭合、逆变器脉冲、电机转子升速、半轴把瞬时扭矩送到后轮；明橙双门车后悬下沉、轮胎抓地，从薄雾中向右强劲冲出。模拟声浪只以车外硬件波纹短暂出现。
 镜头执行：
从蓝色电弧微距穿过逆变器、电机与半轴，匹配到20mm后轮接地点，再高速并行跟拍明橙车冲出，最后绕至贯穿尾灯。
 制作要求：
10 秒 2D 未来汽车动画，现代电动四门肌肉车保留参考图的宽体气质但不出现排气烟；蓝色电弧转场，电池包和声波仅以透明技术图层短暂显示，年份“2024”清晰。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
橙色火焰冷却成蓝色电弧，沿地面勾勒 2024 电动车

连续性结束：
电动车尾灯点亮，透明电池图层从中线向左右展开

整体声景：
用高压接触器吸合、冷却泵启动、逆变器切换、定子通电、平滑上扬的电机、减速齿轮与半轴负载、即时轮胎咬地、悬挂压缩、道路气流和电池冷却风明确识别 2024 Daytona 的电驱身份；车辆外部声学硬件可以发出克制的模拟脉冲，但绝不能出现活塞发动机、排气或音乐层。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 29｜少了机械呼吸｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-29` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-29`，建议文件名 `dodge_charger_shot_29_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-29](dodge_charger_2x2_storyboard_prompts.md#board-29)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：电动车尾灯点亮，透明电池图层从中线向左右展开；画面已经具备下一镜的视觉入口——展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。按“对称100mm微距沿左侧燃烧链和右侧电流链同步推进，以曲轴与电机转子的旋转轴做匹配构图，最后极慢拉远看两种机械性格”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。结尾燃油侧停火，飞轮渐停，电机仍转。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝共享边界关键帧：左侧老 V8 渐暗，只留下右侧电动车尾灯红线；画面已经具备下一镜的视觉入口——红线横向延伸成黄昏公路中心的尾灯轨迹，历代剪影从中浮现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。



**画面**：左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。结尾燃油侧停火，飞轮渐停，电机仍转。  
**镜头**：对称100mm微距沿左侧燃烧链和右侧电流链同步推进，以曲轴与电机转子的旋转轴做匹配构图，最后极慢拉远看两种机械性格。  
**旁白**：没有震动、回火和汽油味，它依旧很快，却少了那种会呼吸的机械脾气。

**H3原声（无旁白、无配乐）**：以明确左右声道运行对照：经典燃油一侧呈现化油器进气、气门机构敲击、曲轴脉冲、机盖震动、排气节拍、一次轻微收油回火、熄火和飞轮滑行；电动车一侧呈现接触器、逆变器音、电机转子平滑啸声、减速齿轮、半轴嗡声、能量回收减速和冷却风，不添加模拟发动机声。

**中文提示词**：9 秒 2D 感官对照，左侧老车机械振动与排气回火，右侧电动车安静启动；禁止展示吸闻汽油等危险行为。镜头极慢推进，情绪克制。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the warm-toned left half of <Picture 1>, containing the gloss-black 1968 Dodge Charger R/T hood edge, analog gauge, and metal exhaust tip as one coherent classic-V8 detail set.
<Subject 2> is the cool-toned right half of <Picture 1>, containing the Peel Out-style orange 2024 Dodge Charger Daytona body edge, digital instrument display, continuous rear lamp, and exhaust-free rear structure as one coherent EV detail set.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - mechanical vibration and exhaust behavior remain subtle and coherent.
<Subject 2> (appears in [Shot 1]): fully_preserved - the electric car remains stable and emits no exhaust.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the symmetrical split-frame macro composition and polished 2D cartoon style of <Picture 1>. Preserve the vertical center line and keep all classic-V8 details on the left and all EV details on the right; never exchange or merge parts. [Shot 1] The split screen becomes a synchronized power-flow comparison. On the left, <Subject 1>'s pistons, crankshaft, valvetrain, analog needle, hood vibration, and exhaust pulses operate in one visible firing chain. On the right, <Subject 2>'s inverter sends blue current into the motor stator; the rotor accelerates instantly and the half-shaft delivers torque toward the wheel. Twin 100mm macro cameras move along each energy path at the same speed, aligning crankshaft and rotor axes across the center line. In the final second the combustion side shuts down and its flywheel coasts toward rest while the electric rotor remains in smooth motion. No person appears.
Synchronized diegetic audio: Run the comparison in hard left-right stereo: the classic side exposes carburetor intake, valvetrain ticks, crankshaft pulses, hood tremor, exhaust beats, one small overrun backfire, ignition shutdown, and flywheel coast-down; the EV side exposes contactor, inverter tone, smooth rotor whine, reduction gear, half-shaft hum, regenerative deceleration, and cooling-fan airflow without synthetic engine noise. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the battery layer central split becomes a symmetrical comparison frame, with the classic V8 on the left and the Peel Out orange EV on the right. Continuity out: the classic side fades to darkness while the EV rear lamp remains as one thin red horizontal line.
overall_soundscape:
Run the comparison in hard left-right stereo: the classic side exposes carburetor intake, valvetrain ticks, crankshaft pulses, hood tremor, exhaust beats, one small overrun backfire, ignition shutdown, and flywheel coast-down; the EV side exposes contactor, inverter tone, smooth rotor whine, reduction gear, half-shaft hum, regenerative deceleration, and cooling-fan airflow without synthetic engine noise. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片左侧已经包含亮黑色1968 Charger的机械微距组合，右侧已经包含Peel Out明橙2024 Charger Daytona的电气微距组合。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 29｜少了机械呼吸｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
左右微距从感官对比升级为动力因果：左侧1968 V8活塞、曲轴、气门与排气脉冲同步运转，引擎盖和模拟指针随点火震动；右侧2024电动车逆变器送出蓝色电流，电机转子瞬时加速，半轴把扭矩送到车轮。结尾燃油侧停火，飞轮渐停，电机仍转。
 镜头执行：
对称100mm微距沿左侧燃烧链和右侧电流链同步推进，以曲轴与电机转子的旋转轴做匹配构图，最后极慢拉远看两种机械性格。
 制作要求：
9 秒 2D 感官对照，左侧老车机械振动与排气回火，右侧电动车安静启动；禁止展示吸闻汽油等危险行为。镜头极慢推进，情绪克制。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
展开的中线直接成为左右对称分屏，左侧老 V8、右侧电动车

连续性结束：
左侧老 V8 渐暗，只留下右侧电动车尾灯红线

整体声景：
以明确左右声道运行对照：经典燃油一侧呈现化油器进气、气门机构敲击、曲轴脉冲、机盖震动、排气节拍、一次轻微收油回火、熄火和飞轮滑行；电动车一侧呈现接触器、逆变器音、电机转子平滑啸声、减速齿轮、半轴嗡声、能量回收减速和冷却风，不添加模拟发动机声。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
### 镜头 30｜轰鸣时代的影子｜9 秒

**车型参考图**：本镜只使用一张 `<Picture 1>`：`BOARD-30` 的 4K、16:9、2×2 四格故事板；该图同时锁定车型、画风、首帧、动作阶段、高潮与尾帧。
**生图提示词**：`BOARD-30`，建议文件名 `dodge_charger_shot_30_board_2x2.png`；见 [dodge_charger_2x2_storyboard_prompts.md｜BOARD-30](dodge_charger_2x2_storyboard_prompts.md#board-30)。生成后作为本镜唯一的 `<Picture 1>`。
**四格时间锚点**：A 左上 0.0s＝共享边界关键帧：左侧老 V8 渐暗，只留下右侧电动车尾灯红线；画面已经具备下一镜的视觉入口——红线横向延伸成黄昏公路中心的尾灯轨迹，历代剪影从中浮现。主体在画面中的位置、运动方向、镜头轴线、光线方向和主色块必须固定。；B 右上约 2.7s＝第一阶段动作：黄昏沙漠公路，历代 Charger 半透明剪影依次汇入现代深金属绿色战马；现代车向远方驶去，尾灯在尘雾中变成一道红线，天空留出片名位置。按“高位远景缓慢拉远，最后定格在辽阔公路，不生成文字”开始运动，动作方向承接A，车辆身份、车色、环境布局、天气和主光方向不得改变。；C 左下约 5.9s＝动作高潮：黄昏沙漠公路，历代 Charger 半透明剪影依次汇入现代深金属绿色战马；现代车向远方驶去，尾灯在尘雾中变成一道红线，天空留出片名位置。此时把轮胎受力、悬挂压缩、传动响应、进排气、电流、烟尘或光线变化中与本镜有关的机械因果表现到最强，仍保持与A、B完全相同的车辆和空间。；D 右下 8.5–9.0s＝全片准确尾帧：黄昏公路向地平线延伸，最后一台 Charger 已驶远，历代彩色半透明轮廓融入金红与沙漠紫天空，只留下渐弱的红色尾灯轨迹和开阔道路；构图稳定，可停留至少0.5秒。



**画面**：黄昏沙漠公路，历代 Charger 半透明剪影依次汇入现代深金属绿色战马；现代车向远方驶去，尾灯在尘雾中变成一道红线，天空留出片名位置。  
**镜头**：高位远景缓慢拉远，最后定格在辽阔公路，不生成文字。  
**旁白**：时代终会向前，而战马，会一直是那个轰鸣、白烟与自由年代最鲜明的影子。

**H3原声（无旁白、无配乐）**：让唯一实体的现代 Charger 承担结尾全部物理声景：轻油门下深沉的 HEMI 排气脉冲、轮胎滚动、轻微传动啸声、悬挂越过路面接缝、旷野侧风和尘尾中的细碎砂石；历代半透明剪影只作视觉象征，不产生任何超自然声音，发动机与道路声随车辆远去自然衰减。

**中文提示词**：9 秒收束镜头，2D 手绘黄昏公路，历代车型剪影按年代叠化汇入参考图定义的现代深金属绿色四门车，车辆向远方驶去，尾灯拉出红色残影但不变形；天空留白供后期标题，末尾保留半秒清晰环境声。 H3不生成旁白、对白、歌声或其他人声，不添加任何配乐。


**English H3 prompt**
```text
subject_definitions:
<Picture 1> is a single 4K 16:9 four-panel 2-by-2 storyboard planning reference for [Shot 1]. Its upper-left panel defines the exact opening frame, its upper-right panel defines the first action stage, its lower-left panel defines the mechanical-action climax, and its lower-right panel defines the exact final frame.
<Subject 99> is the polished hand-drawn 2D cartoon automotive visual language derived from <Picture 1>, including stable dark contour lines, clean cel shading, mechanically accurate simplified forms, rich era-specific colors, controlled contrast, and subtle paper texture.
<Subject 1> is the fully opaque deep metallic F8 Green-style 2021 Dodge Charger SRT Hellcat Redeye Widebody four-door car centered on the sunset highway in <Picture 1>, preserving its exact body proportions, wheels, red calipers, spoiler, and rear-light shape.
<Subject 2> is the complete set of seven colored translucent historical Charger silhouettes already positioned along the same lane in <Picture 1>: turbine-bronze 1966, gloss-black 1968, HEMI Orange 1971, B5 Blue 1975, Santa Fe Blue 1983 with silver striping, TorRed 2006, and Peel Out orange 2024.
summary:
[keyframe completion + reference generation] A 9-second full-screen automotive-history clip uses <Picture 1>'s four temporal anchors to render the vehicle action defined for [Shot 1]. The generated soundtrack contains only prominent scene-accurate diegetic environmental and mechanical sound, with no human voice and no music.
retention_analysis:
<Picture 1> (four-panel storyboard for [Shot 1]): fully_preserved - panel A defines the opening, panel B the first action stage, panel C the climax, and panel D the ending; the panels are used as temporal anchors and are never shown together in the target video.
<Subject 99> (appears throughout [Shot 1]): fully_preserved - the referenced cartoon linework, cel shading, mechanical clarity, color control, and paper texture remain consistent throughout the complete shot.
<Subject 1> (appears in [Shot 1]): fully_preserved - the modern reference car remains geometrically stable and becomes the final solid vehicle.
<Subject 2> (appears in [Shot 1]): weak_reference - each historical era is retained as a readable translucent silhouette.
detailed_description:
Treat the four panels of <Picture 1> as sequential temporal anchors only. Never show the storyboard grid, panel borders, labels, split screen, or comic layout in the target video. Render the target video full-screen. Begin exactly from the upper-left panel at 0%. Reach the upper-right panel at about 30% of duration, the lower-left panel at about 65%, and end exactly on the lower-right panel during the final 0.5 seconds. Interpolate continuous physical motion and camera development between the panels without resetting the vehicle, environment, lighting, weather, screen direction, or camera axis. Do not invent an extra opening or ending beyond the four anchors. Preserve the exact rendering language already visible in <Picture 1>, including its current degree of semi-realistic 2D illustration detail, outlines, surface treatment, rain or material reflections, and cinematic lighting. Do not deliberately flatten, simplify, photorealize, or otherwise restyle it.
The target video uses exactly the lyrical hand-drawn 2D cartoon sunset composition established by <Picture 1>: stable dark contours, clean cel shading, mechanically accurate vehicle forms, rich gold-purple sky, colored translucent memories, and subtle paper grain. Preserve <Subject 1> as the only solid car and <Subject 2> as seven separate translucent silhouettes; never turn the silhouettes opaque, merge their components into the modern car, or change door counts. [Shot 1] A high wide view begins with the thin red tail-lamp line from the prior shot extending into the highway light trail already visible in <Picture 1>. The colored silhouettes of <Subject 2> brighten gently one after another from newest to oldest while remaining fixed to their referenced positions, then fade toward 15% opacity as <Subject 1> begins driving smoothly toward the horizon. The camera pulls out with large amplitude at slow speed; <Subject 1>'s wheels and four-door body remain stable while its red rear lamps become a thin distant line through gold dust. The upper sky remains empty for a title added in post-production; no generated text appears.
Synchronized diegetic audio: Let the solid modern Charger carry the final physical soundtrack with a deep HEMI exhaust pulse at light throttle, rotating-tire hum, subtle driveline whine, suspension movement over pavement joints, wind crossing the open desert road, and fine gravel in the dust wake; the historical silhouettes remain visually symbolic and produce no supernatural sound as the engine and road layers recede naturally into distance. Keep the named engine, drivetrain, chassis, control, and environmental sources prominent, close, and temporally synchronized to the visible A-to-B-to-C-to-D mechanical actions rather than treating them as faint background ambience. Generate no narration, dialogue, speech, singing, chanting, intelligible crowd sound, or other human vocalization; all visible mouths remain closed. The soundtrack contains only sounds physically produced within the depicted scene.
Continuity in: the thin red line from the prior EV tail lamp extends into a distant tail-light trail on a gold-and-purple sunset highway, from which the colored lineage silhouettes emerge. Continuity out: this is the final shot; the last vehicle recedes toward the horizon, the vehicle's engine and road sound recede naturally until only road wind and tire noise remain before fade-out.
overall_soundscape:
Let the solid modern Charger carry the final physical soundtrack with a deep HEMI exhaust pulse at light throttle, rotating-tire hum, subtle driveline whine, suspension movement over pavement joints, wind crossing the open desert road, and fine gravel in the dust wake; the historical silhouettes remain visually symbolic and produce no supernatural sound as the engine and road layers recede naturally into distance. Keep every source diegetic, spatially placed, dynamically foregrounded, and synchronized to the visible mechanism. No human voice, narration, dialogue, singing, crowd vocalization, radio, score, or musical rhythm is audible.
non_diegetic_music:
N/A
```


**中文完整对照翻译（仅供审核，不提交 H3）**

```text
四格参考规则：<Picture 1> 是本镜唯一一张4K、16:9、2×2四格故事板。左上为准确首帧，右上为约30%时的第一阶段动作，左下为约65%时的机械动作高潮，右下为最后0.5秒保持的准确尾帧。视频必须全屏播放一个连续镜头，严禁显示四格网格、边框、字母、漫画分屏或把四格同时放进成片；在四个节点之间连续插值，不得重置车型、车色、环境、光线、天气、运动方向或镜头轴线。完整保留<Picture 1>已经形成的绘制与渲染方式，包括当前半写实二维插画的细节程度、轮廓、材质、雨水或环境反光和电影感灯光；不得刻意压平、简化、照片化或改成另一种画风。

主体定义：本镜只使用一张 <Picture 1>；图片中已经完成黄昏公路构图，F8 Green深绿现代四门车为唯一实体车，其他七代车型以不同代表色的半透明记忆轮廓存在。
 同时使用 <Picture 1> 的二维手绘卡通线条、赛璐璐阴影、机械结构准确性、丰富年代色彩与纸张纹理。

摘要：
镜头 30｜轰鸣时代的影子｜9 秒
。以参考车型作为主要视觉对象，在统一卡通动画语言中完成本镜叙事，并与前后镜头连续衔接。

保留分析：完整保持对应车型的年代、车门数量、车身比例、灯组、轮毂、固定代表色和关键机械特征；只允许加入本镜明确要求的警车装备、技术图层、赛道配置或环境反射。画风保持二维手绘卡通，不得转为照片写实、真人实拍、油画、动漫人物风或光滑3D CGI。

详细描述：
黄昏沙漠公路，历代 Charger 半透明剪影依次汇入现代深金属绿色战马；现代车向远方驶去，尾灯在尘雾中变成一道红线，天空留出片名位置。
 镜头执行：
高位远景缓慢拉远，最后定格在辽阔公路，不生成文字。
 制作要求：
9 秒收束镜头，2D 手绘黄昏公路，历代车型剪影按年代叠化汇入参考图定义的现代深金属绿色四门车，车辆向远方驶去，尾灯拉出红色残影但不变形；天空留白供后期标题，末尾保留半秒清晰的环境声。
音频生成规则：H3 不生成旁白、对白、歌声、呼喊、可辨识人群声或其他人声；所有可见人物保持安静并闭合嘴唇。
连续性进入：
红线横向延伸成黄昏公路中心的尾灯轨迹，历代剪影从中浮现

连续性结束：
本镜为最终镜头，车辆驶向地平线，发动机与传动声逐渐远去，最后以道路风声和胎噪淡出。

整体声景：
让唯一实体的现代 Charger 承担结尾全部物理声景：轻油门下深沉的 HEMI 排气脉冲、轮胎滚动、轻微传动啸声、悬挂越过路面接缝、旷野侧风和尘尾中的细碎砂石；历代半透明剪影只作视觉象征，不产生任何超自然声音，发动机与道路声随车辆远去自然衰减。上述声源必须靠前、清晰、具有空间位置，并与A→B→C→D的可见机械动作逐点同步，不能只是微弱背景底噪；不生成人声、广播、旋律或配乐。

非叙事配乐：无。
```
## 六、配音与剪辑执行建议

1. 根据“分镜总览”和每镜“旁白”字段另行录制 30 条后期旁白，每条单独导出，文件名建议为 `VO_01.wav` 至 `VO_30.wav`；这些音频不上传给 H3。
2. 配音不可机械地卡满全镜：每条开头留 0.2–0.4 秒，结尾留 0.5–1 秒，让发动机、轮胎、车门或环境声完成信息收尾。
3. 若实际参考声音语速低于 3.8 字/秒，优先把镜头 08、13、16、21、23、25、26、28 延长到 10 秒；不要用粗暴加速音频解决。
4. 画面生成时，镜头 01、02、03、24、25、26、30 必须绑定 `<Picture 1>`；镜头 04、28、29 可作为弱参考绑定；历史镜头不要绑定现代车图，以免年代造型串代。
5. H3 每次只生成一镜，避免把 30 镜一次性输入。成片中的年份、车型名、功率数字和中文字幕统一后期制作，避免生成文字漂移。
6. H3 原声音轨以发动机、进排气、传动、轮胎、悬挂、车门、风雨和街道环境声为主体，不生成人声或音乐。后期混音时再叠加旁白，并仅在旁白出现处将环境与机械声自动化降低约 3–6 dB；关键点火、增压器、换挡和轮胎动作仍保留短促而清晰的自然强调。
7. 全片最终混音建议在镜头 30 的旁白结束后保留 0.5 秒道路风声，再淡出至黑。
