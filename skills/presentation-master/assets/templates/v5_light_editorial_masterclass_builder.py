import json
import os
import subprocess
from pathlib import Path

BASE = Path(os.environ.get("PRESENTATION_BASE_DIR", "."))
ASSETS = BASE / "03_visual_assets" / "final_edition"
OUT_DIR = BASE / "04_presentations" / "final_masterpiece_edition"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PPTX = OUT_DIR / "How_to_Give_a_Great_Presentation_Final_Light.pptx"

BG = "#F8F7F3"
INK = "#0F172A"
MUTED = "#64748B"
CORAL = "#E85D3F"
BLUE = "#1D4ED8"
GREEN = "#059669"
RULE = "#E5E2DC"

CMDS = []

def oc(*args, allow_fail: bool = False):
    res = subprocess.run(["officecli", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0 and not allow_fail:
        raise RuntimeError(f"officecli failed: {' '.join(args)}\n{res.stderr}\n{res.stdout}")
    return res.stdout

def add_text(slide_idx: int, text: str, x: float, y: float, w: float, h: float,
             size: int = 22, bold: bool = False, color: str = INK,
             align: str = "left", valign: str = "top", font: str = "Microsoft YaHei UI"):
    props = {
        "text": text,
        "x": f"{x}cm", "y": f"{y}cm", "width": f"{w}cm", "height": f"{h}cm",
        "font": font, "size": str(size), "color": color,
        "align": align, "valign": valign,
        "fill": "none", "line": "none",
    }
    if bold:
        props["bold"] = "true"
    CMDS.append({"command": "add", "parent": f"/slide[{slide_idx}]", "type": "shape", "props": props})

def add_line(slide_idx: int, x: float, y: float, w: float, color: str = RULE, thick_pt: float = 1.0):
    CMDS.append({
        "command": "add", "parent": f"/slide[{slide_idx}]", "type": "shape",
        "props": {
            "preset": "rect", "x": f"{x}cm", "y": f"{y}cm",
            "width": f"{w}cm", "height": f"{thick_pt/28.35:.3f}cm",
            "fill": color, "line": "none"
        }
    })

def add_pic(slide_idx: int, img_name: str, x: float, y: float, w: float, h: float):
    img_path = ASSETS / img_name
    if not img_path.exists():
        raise FileNotFoundError(f"Missing visual plate: {img_path}")
    CMDS.append({
        "command": "add", "parent": f"/slide[{slide_idx}]", "type": "picture",
        "props": {
            "path": str(img_path), "x": f"{x}cm", "y": f"{y}cm",
            "width": f"{w}cm", "height": f"{h}cm"
        }
    })

def add_notes(slide_idx: int, notes_text: str):
    CMDS.append({
        "command": "add", "parent": f"/slide[{slide_idx}]", "type": "notes",
        "props": {"text": notes_text}
    })

SLIDES_DATA = [
    # (idx, kicker, kicker_color, headline, img_name, footer, speaker_notes)
    (2, "OPENING · 逃不掉的宿命", CORAL,
     "我们总逃不过要做 Presentation —— 无论是比赛路演、组会分享，还是思政课汇报",
     "s02_scenes_labeled.png",
     "场景跨越双创答辩、实验室学术报告与公共课堂，但搞砸它们的原因却惊人一致",
     "大家想一想，从大一进校门到读研工作，有一件事我们永远躲不掉——做 Presentation。不管你是站在“互联网+”和挑战杯的比赛台上被评委追问，还是每周组会硬着头皮给导师汇报论文，又或者是在思政课上讲《我的专业我的国》。既然躲不掉，为什么绝大多数汇报听起来都像一场互相折磨？"),

    (3, "REALITY CHECK · 台下真实众生相", CORAL,
     "你在台上讲得口干舌燥，但只要往台下扫一眼，真实画面往往是这样的……",
     "s03_distracted_audience.png",
     "真相很扎心：观众不是不尊重你，而是你的屏幕在第一秒就把他们劝退了",
     "只要你敢抬头看一眼台下，画面往往非常真实：第一排有人脸被手机屏幕照得发蓝；第二排已经仰头睡着了；第三排脑子里正在游金鱼；旁边有人在偷偷嚼薯片；就算那个唯一盯着你看的同学，眼神里其实也在转着圈圈 Loading……先别怪观众不给面子，问题出在我们高估了人类的硬件配置。"),

    (4, "CORE THESIS · 重新认识你的听众", CORAL,
     "承认吧：从认知带宽来看，人类其实是个注意力极度涣散的「硅基小模型」",
     "s04_small_model_spec.png",
     "用大模型打个比方：你以为台下坐着 1M 上下文的满血超算，其实坐着一群随时过热掉线的 0.5B 小模型",
     "如果用今天大家最熟悉的 AI 模型来打比方：很多同学做 PPT 时，默认台下坐着的是拥有百万字上下文、每秒吞吐十万 Token 的满血大模型。错！人类大脑在听报告时，本质上就是一个注意力极度涣散的“小参数模型”：第一，它的显存极小，工作记忆上限只有 4 加减 1 块；第二，它散热极差，一看到密密麻麻的长文和大表格就立刻过热降频；第三，窗外飞过一只蝴蝶、手机震一下，它的注意力权重就彻底跑偏了。"),

    (5, "DESIGN PHILOSOPHY · 顺应硬件做输入", GREEN,
     "别拿消防水枪往小茶杯里灌水：好 Presentation 的本质是「精准滴灌」",
     "s05_firehose_vs_teapot.png",
     "既然接收端只是个小茶杯，喂进去多少不取决于你喷得有多猛，而取决于每次只滴最纯粹的一滴",
     "一旦你接受了“台下坐着一群注意力涣散的小模型”，做 PPT 的底层逻辑瞬间就通了。90% 失败的演示，都是在拿消防水枪往一个小茶杯里猛灌——把半年做的所有实验、所有背景全喷上去，结果茶杯冲翻，一滴都没留住。真正顶级的演示是右边这把小茶壶：顺应人脑硬件，一页只滴一滴最核心的洞察。怎么滴？接下来我们拆解四把最锋利的手术刀。"),

    (6, "COGNITIVE SCIENCE ① · 单线程瓶颈", BLUE,
     "人脑只有一个语言处理器：观众一旦开始默读屏幕，你的声音就被自动静音了",
     "s06_dual_channel.png",
     "MIT Patrick Winston《How to Speak》经典实验：文字墙会让视觉默读（350字/分）与听觉（150字/分）迎头撞车",
     "先看小模型的第一个硬件死穴：人脑只有一个语言处理器。MIT 传奇教授 Patrick Winston 讲了一辈子演讲课，他指出：人眼默读的速度是每分钟 350 字，而你说话每分钟只有 150 字。当你在屏幕上塞满字，观众本能开始默读，两条语言流挤在独木桥上迎头撞车！MIT 课后甚至有学生匿名吐槽：“真希望你刚才别说话，打扰我看字了。”反过来，把屏幕换成一眼秒懂的结构图，耳朵听故事、眼睛看画面，双核并行，记忆力直接翻倍。"),

    (7, "COGNITIVE SCIENCE ② · 知识的诅咒", BLUE,
     "你在水下泡了整整 6 个月，但台下观众只有水上的 10 分钟",
     "s07_iceberg.png",
     "冰山法则：屏幕只放水面之上的 10% 视觉锚点，千万别为了“证明我很努力”把水下 90% 的废案搬上屏",
     "第二个死穴叫“知识的诅咒”。为了今天这 10 分钟，你可能在实验室水下泡了 6 个月，踩了 80 个坑。于是很多同学总舍不得删 PPT，总想把所有推导和支线全塞进去证明自己很努力。但观众昨天刚睡醒，对你的缩写词一无所知！记住冰山法则：屏幕上只放水面之上最闪亮的 10%，剩下 90% 的底气留在你嘴上和问答环节里。把观众当成零背景、但很聪明的白纸。"),

    (8, "ANTI-EXAMPLE #01 · 传统组会噩梦标本", CORAL,
     "反面典型 ①：把论文和 Word 搬上投影仪，3 秒之内必让全场大脑死机",
     "s08_nightmare_specimen.png",
     "蓝底大横幅 + 6 个彩色方框 + 5×6 原始大表 + 12pt 四级项目符号 = 灾难级信息过载",
     "我们先看第一个反面标本。是不是每周组会都无比眼熟？头顶一条深蓝大横幅挂着 Logo，左边六个五颜六色的框框，底下四段小字，右边直接把论文里 5 乘 6 的大表截图贴上来。这种页面切出来的瞬间，台下所有小模型会在 3 秒钟之内集体死机。"),

    (9, "FORENSIC AUDIT · 当我们用 AI 一键生成 PPT", CORAL,
     "更可怕的新灾难：实测 3 份 AI 一键生成的 PPT，43 页里检出 141 处排版车祸",
     "s09_ai_141_audit.png",
     "实测样本覆盖两份《3D 高斯泼溅》学术组会与一份《我的专业我的国》思政展示（officecli 逐页审计）",
     "你可能会说：那我自己不会排版，让 AI 帮我做总行了吧？为了验证这件事，我们拿主流 AI 工具真实生成了三份 PPT——两份计算机顶会 3D 高斯泼溅，一份软件工程思政汇报。结果用自动化排版体检工具一扫，整整 43 页里爆出了 141 处格式事故！为什么让人一眼就能看出“这是 AI 糊弄的”？我们把真凭实据放大给你看。"),

    (10, "ANTI-EXAMPLES #02 & #03 · 圆角框成瘾与物理撞车", CORAL,
     "一眼 AI 指纹 ①：万物皆套圆角灰框 + 底栏胶囊条，文字直接刺穿边框、公式叠罗汉",
     "s10_ai_cards_collisions.png",
     "左：样本 A 第 12 页文字直接冲出右框（0.14 F...） ｜ 右：样本 B 第 6 页两行数学公式物理叠压",
     "看这两张如假包换的原图截图。左边这张，AI 不懂得用留白分组，每页都像强迫症一样套满浅灰圆角框，最底下还要硬贴一条深蓝色“判断：”胶囊条；更离谱的是右边红框处，文字直接刺破了卡片边界冲出画布！再看右边这张豆包生成的第 6 页：上面那行英文直接骑在了协方差公式头顶上，连句号都孤零零掉到了页脚里。"),

    (11, "ANTI-EXAMPLE #04 · 自相矛盾的说明书表格", CORAL,
     "一眼 AI 指纹 ②：左边摆 7 列密集大表，右边竟然配一栏「怎样读这张表」",
     "s11_ai_table_manual.png",
     "样本 A 第 5 页实拍：如果一张图在台上需要附带“阅读说明书”，它从一开始就不该上屏幕",
     "全场的喜剧巅峰在样本 A 的第 5 页。大家看红框圈出来的地方：左边放了一张 7 列 21 个数字的密集性能表，右边居然专门开了一个灰框，标题叫《怎样读这张表》！这简直是黑色幽默——连做 PPT 的工具自己都心虚，知道观众 10 秒内绝对看不懂这张表。记住一句话：凡是需要配说明书的图表，一律不准上投影仪！"),

    (12, "ANTI-EXAMPLES #05 & #06 · 低级穿帮三连击", CORAL,
     "一眼 AI 指纹 ③：封面留着「（待填写）」，尾页印着 AI 水印，配图硬拉扁 587%",
     "s12_ai_slop_hallmarks.png",
     "样本 B 封面/尾页 & 样本 C 第 4 页实测：零审片直接交稿，专业信任度在第一秒就会归零",
     "再看这组一秒露馅的低级穿帮：左边封面荧光球亮瞎眼，底下赫然写着“汇报人：（待填写）”；右边最后一页“谢谢聆听”右下角直接留着“豆包 AI 生成”五个大字；而在第三份思政 PPT 里，有一张正方形配图被强行横向拉长了 587%！哪怕你研究做得再牛，这种半成品一投上大屏，评委对你的信任度瞬间归零。"),

    (13, "BEFORE / AFTER #07 · 结构大扫除", GREEN,
     "结构手术：砍掉占 30% 篇幅的「目录、章节过渡页与谢谢」，换成张力火花线",
     "s13_waste_vs_sparkline.png",
     "微软研究院 Simon Peyton Jones & Nancy Duarte 铁律：第 1 秒直进痛点，交替冲突与破局，终局停在贡献页",
     "骂完反面教材，我们动手改造！第一刀先砍结构。你们知道前面那份 19 页的 AI PPT 里有多少页是纯废话吗？第 2 页目录、4 张写着大号数字 01 到 04 的章节页、外加最后一页谢谢聆听——整整 6 页，吃掉了三分之一篇幅！微软研究院的 Simon Peyton Jones 说过：10 分钟演讲放目录页纯属剧透加催眠。砍掉它们！学 Nancy Duarte 的火花线：第一秒直接抛痛点，在“残酷现状”和“破局可能”之间上下拉扯，最后稳稳停在核心贡献上。"),

    (14, "BEFORE / AFTER #08 · 标题革命", BLUE,
     "标题手术：废除「三、实验结果分析」，改成亮底牌的「一句话结论断言」",
     "s14_topic_vs_assertion.png",
     "宾夕法尼亚州立大学 Michael Alley「断言-证据（Assertion-Evidence）」体系：走神 10 秒抬头 1 秒接上",
     "第二刀砍标题。看左边：“三、实验结果与性能分析”——这叫主题词，不叫信息。刚才那个走神看蝴蝶的小模型一旦回过神抬头，看到这七个字加上五行小字，他根本接不上你在讲啥。再看右边宾州州立大学经典的“断言-证据法”：把标题直接写成底牌——《新算法将端侧推理延迟直接砍掉 58%》，下面只放两根柱子证明它。哪怕观众刚刷完十秒微信抬起头，1 秒钟就能重新连上线！"),

    (15, "BEFORE / AFTER #09 · 单页密度控制", BLUE,
     "密度手术：Simple = sim（一）+ plex（折），一页永远只折一下、只讲一件事",
     "s15_complex_vs_simplex.png",
     "Y Combinator 合伙人 Kevin Hale 路演设计法则：页数不花钱，出现“另外请看右下角”就立刻拆成两页",
     "第三刀砍密度。YC 负责调教创业路演的 Kevin Hale 给过一个极妙的词源拆解：什么叫 Complex？多股绳子拧成死结；什么叫 Simple？Sim 是一，Plex 是折纸——像右边这张白纸一样，只干脆利落地折一下。怎么检查你的页面是不是拧成死结了？只要你在试讲时嘴里冒出“另外，大家顺便看一下右下角……”停！立刻把右下角拆到下一页去。PPT 加一页又不收钱！"),

    (16, "BEFORE / AFTER #10 · 架构框图去迷宫化", BLUE,
     "框图手术：方框不是设计感，是关押思想的迷宫 —— 拆掉外框，只留 3 步核心因果",
     "s16_box_maze_vs_flow.png",
     "希克定律（Hick's Law）：视觉容器越多决策越慢；靠字号、间距与唯一强调色就能建立高级秩序",
     "第四刀专砍工科生最爱画的“框图迷宫”。很多人觉得不画十几个方框加满双向箭头，就显不出系统复杂。看左边这 11 个框，心理学上的希克定律告诉我们，元素和边框越多，人眼寻找入口的时间呈指数级上升。再看右边：把所有无意义的外框全部拆掉！浓缩成 01 输入、02 核心提纯、03 端侧输出三步，全图只把最核心的第 02 步标成珊瑚红。没有一个方框，高级感反而拉满。"),

    (17, "BEFORE / AFTER #11 · 图表 1→4 脱胎换骨手术", GREEN,
     "图表手术：图是用来「看」不是用来「读」的 —— 四步把原始报表变成顶刊高光图",
     "s17_chart_4step_surgery.png",
     "拿真实思政样本 C 第 4 页开刀：① 原始 92190 密网格 → ② 砍边框网格 → ③ 换“9.2 万亿”人话 → ④ 灰化配角锁主角",
     "接下来这页建议大家拍照收藏。Jean-luc Doumont 说过：现场演示的图是用来一眼看懂的，不是像查字典一样去读的。我们直接拿前面思政 AI 样本第 4 页那张丑图做四步外科手术：第一步，左上角原图满屏网格线，柱子顶上写着反人类的 92190 亿元；第二步，右上角一刀砍掉外框、网格线和底部刻度；第三步，左下角把 92190 翻译成人类一秒能懂的“9.2 万亿”；第四步，右下角把三个配角全部退成浅灰，只给主角留一抹珊瑚红！0.5 秒结论直接跳进眼睛里。"),

    (18, "BATTLEGROUND 1 · 学术组会与顶会 Oral（正反对比 ①）", GREEN,
     "学术实战 ①：别一上来就拿协方差公式糊脸，先给「彩雾投影」直觉画面",
     "s18_acad_3dgs_intuition_ba.png",
     "对比真实样本 B 第 6 页 vs 本项目 V2 重构版第 3 页：先建立三维物理直觉，数学符号才有了挂载点",
     "掌握了通用刀法，我们进入三大真实战场看全案对比！第一个战场：学术组会与顶会 Oral。左边是 AI 做的 3D 高斯泼溅，讲计算机图形学居然全篇没放一张渲染画面，上来就推四元数和协方差半正定，台下同门两分钟就睡倒一片。看右边我们重构的 SIGGRAPH Oral 风格：先用三步直觉图告诉大家——就是把稀疏的点变成一团团半透明的彩色椭球云雾，直接拍扁到屏幕上，彻底省掉了发射射线的麻烦！直觉通了，再讲公式谁都能懂。"),

    (19, "BATTLEGROUND 1 · 学术组会与顶会 Oral（正反对比 ②）", GREEN,
     "学术实战 ②：用「对数倍速条 + 帕累托散点」替代 7 列大表，1 秒拍出 2,200 倍差距",
     "s19_acad_3dgs_results_ba.png",
     "对比真实样本 A 第 5 页 vs 本项目 V2 重构版第 7 页：把冷冰冰的表格变成极具视觉统治力的证据",
     "到了学术汇报最关键的实验结果页。左边塞了 7 列大表外加说明书，观众看半天也算不出 134 除以 0.06 是多少倍。看右边重构版：左边三根横条，基线短得像根针，我们的蓝色长条直接拉满并标出“快 2,233 倍”；右边一张画质对速度的帕累托散点图，蓝圈稳稳霸占右上角“又快又清晰”的无人区。整场不用念一个表格数字，评审一眼就被征服。"),

    (20, "BATTLEGROUND 2 · 比赛与创业路演（正反对比 ①）", GREEN,
     "比赛实战 ①：删掉学院 Logo 墙与背景套话，学雷军用「1 个痛点大数字」钉死全场",
     "s20_pitch_pain_anchor_ba.png",
     "对比常见学生双创初稿 vs 国金路演重构版（V4）：字越少事越大，前 30 秒必须立住生死刚需",
     "第二个战场：挑战杯、“互联网+”和创业路演。很多学生团队一上来就像左边这样：顶上排六个学校学院大 Logo，底下三段话“随着我国老龄化进程加快……”，再配两张模糊的百度百科截图。投资人评委一天听四十个项目，看到这种学生作业气直接低头玩笔。怎么改？学雷军发布会的大字锚点法！看右边：黑底大字只砸一个数字——54.4 万！中国每年心源性猝死人数，87% 倒在医院外，黄金抢救窗只有 4 分钟。字越少，事越大，生死刚需 10 秒立住！"),

    (21, "BATTLEGROUND 2 · 比赛与创业路演（正反对比 ②）", GREEN,
     "比赛实战 ②：撕掉 20 张模糊奖状拼贴墙与自嗨打勾表，用 2×2 象限图亮出真壁垒",
     "s21_pitch_moat_traction_ba.png",
     "国金评委三方视角（投资人 + 学者 + 高管）：承认竞品长处，把详细批件与 BOM 表藏进 Slide 11+ 答辩弹药库",
     "路演第二个重灾区在左边：上半页贴了二十张缩得像邮票一样谁也看不清的软著和奖状，下半页搞一张“我们全是勾、行业巨头全是叉”的自嗨对比表——这种表评委最反感，一眼假！看右边国金级打法：大方承认医院 Holter 准但慢、智能手表快但漏报，用一张 2 乘 2 象限图亮出我们在右上角“1.8 毫秒加 98.4% 灵敏度”的独家交集；底下只写最硬的 1.2 万例临床和 420 万订单。至于那二十张证书和成本明细表放哪？全藏进第 11 页以后的备份页里，等评委提问时一秒调出来绝杀！"),

    (22, "BATTLEGROUND 3 · 思政课与公共汇报（正反对比 ①）", GREEN,
     "思政实战 ①：告别「四宫格小红标 + 空喊口号」，学柴静用一个真实工程切口点火",
     "s22_civic_story_ba.png",
     "对比真实样本 C 第 7 页 vs 本项目 V3 电影网页版：用细节逼出共鸣，而不是用红底横幅要求感动",
     "第三个战场最考验功力：思政课或《我的专业我的国》汇报。几乎 99% 的模板都长左边这样：三个米色方框配小红盾牌图标，底下横一条红底大标语。台下同学全是同龄人，一眼就知道你在套模板喊口号。怎么讲才能让全场安静下来听进去？学柴静《穹顶之下》的微观引信！看右边我们用温润宣纸风重构的第 2 页：不喊口号，先讲 2011 年春运，当几亿中国人回家的车票卡在一行数据库并发锁上！中国软件工程师是怎么重写分布式架构，把冰冷的并发吞吐量写进亿万普通人的团圆路上的。用具体的人和具体的 Bug 开场，温度自然就出来了。"),

    (23, "BATTLEGROUND 3 · 思政课与公共汇报（正反对比 ②）", GREEN,
     "思政实战 ②：不摆数字喜报汤 —— 讲天问「零容错底线」、直面短板，落回今晚代码",
     "s23_civic_ethics_ba.png",
     "对比真实样本 C 第 6 页 vs 本项目 V3 终章：敢讲卡脖子短板与试错曲折，最后落回学生今晚的一行 git commit",
     "再看思政汇报的收尾对比。左边把 11.9 亿、1600 万摆成五个超市价签，只报喜不报忧，听完毫无波澜。右边我们讲了两件真事：一件是天问一号降落火星“恐怖 7 分钟”里没有运维能按重启键，软件容错率是绝对的零；另一件是大方直面我们在工业软件和底层 EDA 上的真实短板。最后落回台下每个同学自己：“我的专业我的国，不需要等毕业进国家实验室，就落在你今晚不抄袭代码、认真写好边界测试的那次 git commit 里。”真诚，永远比口号更有穿透力。"),

    (24, "DELIVERY CRAFT ① · 怎么对“小模型”开口讲硬核内容", BLUE,
     "演讲不是把整头牛硬塞给观众，而是端上一口滋滋冒香的「牛肉广告」",
     "s24_beef_ad.png",
     "Simon Peyton Jones「牛肉广告论」× 罗永浩/雷军生活类比公式：陌生技术 = 日常熟知体验 + 画面感",
     "视觉全部改漂亮了，最后四页聊聊怎么开口说话。很多做技术的同学总怕讲浅了显得不专业，恨不得像左边这位老兄一样，把整套厚厚的论文和齿轮硬塞进观众盘子里，把人吓到后仰。Simon Peyton Jones 说得极透彻：你的论文才是那块扎实的大牛肉，而你的 10 分钟演讲只是那条让人流口水的“牛肉广告”！你的任务是像右边这位大厨一样，端上一小口最香的直觉和例子——学罗永浩和雷军打生活类比，让观众听得两眼发光、散会后主动去搜你的论文看。"),

    (25, "DELIVERY CRAFT ② · 身体语言与视线控制", BLUE,
     "把发抖的激光笔扔进口袋：别把后背留给观众，把视觉焦点直接焊进画面里",
     "s25_stage_presence.png",
     "MIT Winston & ETH Püschel 共同忠告：凡是需要拿激光红点画圈才能找着的重点，说明你的图对比度不及格",
     "上台第二个高频翻车动作：拿激光笔。只要你一摁激光笔，两件坏事立刻发生：第一，你手一紧张，那个小红点在屏幕上抖得像只疯蚊子；第二，为了找准位置，你一定会像左边这样转过身把后背留给观众，切断所有眼神连接！看看右边：既然我们在做图时已经把唯一的主角标成了醒目的珊瑚红，你根本不需要激光笔！双手自然打开，把 90% 的眼神稳稳留在台下观众的眼睛上——你才是主角，屏幕只是你的背景乐。"),

    (26, "DELIVERY CRAFT ③ · 节奏与留白呼吸", BLUE,
     "每切出一页新画面，先真闭嘴停顿 2.0 秒 —— 给台下小模型留出「显存加载区」",
     "s26_two_sec_buffer.png",
     "业余选手怕冷场拼命用“然后、那个”填满每秒钟；顶尖讲者用 2 秒安静把全场注意力吸回自己身上",
     "再分享一个零成本、但一用就像老手的控场神技：两秒沉默。绝大多数人一按翻页键，0.0 秒就开始机关枪一样念词。可刚才说了，台下是一群单线程小模型——新图弹出来的头两秒，他的眼睛一定在扫屏幕，这时候你说的头两句话他根本听不见！试试高手做法：按下翻页键，真闭嘴停顿整整两秒……喝口水，看着全场把图扫完、目光重新回到你脸上，再轻轻抛出第一句结论。那句话会像钉子一样砸进每个人心里。"),

    (27, "PRE-FLIGHT CHECKLIST · 交稿前 10 秒排雷", GREEN,
     "每次交稿前花 10 秒过这五道关，彻底消灭 99% 的「PPT 味」与「AI 廉价感」",
     "s27_five_point_preflight.png",
     "拆框线 → 砍废页 → 灭大表 → 3 秒外行测试 → 导出全套 PNG 逐页肉眼过检（零溢出 · 零变形 · 零水印）",
     "把今天所有技巧浓缩成上台前 10 秒的五步安检门：第一，拆光所有圆角灰框、胶囊底栏和标题下划线；第二，砍掉目录、章节过渡页和谢谢聆听；第三，把所有大表格关进附录备份页，主屏换成单焦点高亮图；第四，捂住正文看标题是不是一句完整人话结论，留白够不够四成；第五，也是最重要的一步——导出全套图片一页页肉眼扫一遍，确保零撞字、零变形、零待填写水印！"),

    (28, "CLOSING ANCHOR · 终局定格（拒绝 Thank You 废屏）", GREEN,
     "别让「Thank You」霸占最后 15 分钟大屏 —— 把三条铁律钉在屏幕上迎接提问",
     "s28_closing_three_laws.png",
     "Q&A 互动时间：现在就可以把你手头最头疼的一页 PPT 拿出来，我们现场一起动刀！",
     "到了最后一页，大家看屏幕顶上——我把“Thank You”和“敬请批评指正”直接划掉了。因为接下来的问答环节往往长达十到十五分钟，那是全场盯着屏幕最久的时候，干嘛浪费在两个毫无营养的单词上？我把今天最核心的三条铁律钉在大屏上陪大家讨论：第一，敬畏小模型带宽，一页一事减到 10%；第二，拆框灭表杀模板，断言做标题、单色锁主角；第三，先喂牛肉广告再上理论，扔掉激光笔，停顿两秒。我的分享就到这里，现在非常欢迎大家提问！"),
]

def main():
    CMDS.clear()

    # Slide 1: Cover (Full-bleed 16:9 editorial hero illustration + crisp left typography)
    CMDS.append({"command": "add", "parent": "/", "type": "slide", "props": {"background": BG}})
    add_pic(1, "s01_cover_hero_16x9.jpg", 0.0, 0.0, 33.867, 19.05)
    add_line(1, 2.6, 2.5, 2.6, color=CORAL, thick_pt=3.5)
    add_text(1, "PRESENTATION MASTERCLASS · 终极亮色全案版", 2.6, 2.85, 16.0, 0.8, size=11, bold=True, color=CORAL)
    add_text(1, "如何做一个好的\nPresentation", 2.6, 4.1, 16.2, 5.2, size=44, bold=True, color=INK)
    add_text(1, "把想法装进「注意力涣散小模型」的极简表达指南", 2.6, 9.6, 15.8, 1.8, size=19, bold=True, color=BLUE)
    add_text(1, "涵盖 20 组真实 AI 翻车鉴伪\n学术 · 双创比赛 · 思政课全场景正反对比",
             2.6, 11.7, 13.6, 2.2, size=14, color=MUTED)
    add_text(1, "零无意义方框 · 零现场大表格 · 一页只讲一件事  |  01 / 28", 2.6, 17.5, 16.0, 0.8, size=10, color=MUTED)
    add_notes(1, "各位好！今天我们聊一个每个人从小到大都在做、却几乎没人系统教过的话题——如何做一个真正好的 Presentation。我不打算教大家怎么画花哨的渐变图形，恰恰相反，今天我们会用最幽默的视角和整整 20 组真实正反面案例，把幻灯片里那股廉价的“PPT 味”和“一眼 AI 味”彻底杀干净。")

    # Slides 2..28
    for idx, kicker, kcol, headline, img_name, footer, notes in SLIDES_DATA:
        CMDS.append({"command": "add", "parent": "/", "type": "slide", "props": {"background": BG}})
        add_text(idx, kicker, 2.4, 0.48, 24.5, 0.85, size=11, bold=True, color=kcol)
        add_text(idx, f"{idx:02d} / 28", 28.4, 0.48, 3.0, 0.85, size=11, bold=True, color=MUTED, align="right")
        add_text(idx, headline, 2.4, 1.15, 29.0, 2.55, size=21, bold=True, color=INK)
        add_line(idx, 2.4, 3.80, 29.0, color=RULE, thick_pt=1.0)
        add_pic(idx, img_name, 2.7, 3.98, 28.4, 14.2)
        add_text(idx, footer, 2.4, 18.18, 29.0, 0.82, size=10, color=MUTED)
        add_notes(idx, notes)

    # Reliable clean-slate build: close -> rm -> create -> batch -> close
    oc("close", str(OUT_PPTX), allow_fail=True)
    if OUT_PPTX.exists():
        OUT_PPTX.unlink()
    oc("create", str(OUT_PPTX))
    batch_json = OUT_DIR / "_batch_final_light.json"
    batch_json.write_text(json.dumps(CMDS, ensure_ascii=False, indent=2), encoding="utf-8")
    try:
        oc("batch", str(OUT_PPTX), "--input", str(batch_json))
    finally:
        oc("close", str(OUT_PPTX), allow_fail=True)
        if batch_json.exists():
            batch_json.unlink()
    print("Successfully built & flushed:", OUT_PPTX)

if __name__ == "__main__":
    main()
