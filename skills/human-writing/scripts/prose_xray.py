#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prose_xray.py — 非打分式文本透视与自适应口癖雷达（Non-Numeric Prose X-Ray & Adaptive Tic Radar）

设计哲学：
1. 绝不输出任何综合评分（如 78/100）或硬性达标阈值，杜绝 AI 为凑分而机械剁短句或暴力删词的 Reward Hacking。
2. 不依赖“永远追不完的静态黑名单”来对抗模型口癖，而是提供两套通用、可复用的自适应透视：
   - 单篇透视（默认模式）：
     · 宏观骨架、段落字数波形与【段首句一览】（一眼识别“每段先下结论”的 PPT 总分卡片）；
     · 结构化【报幕/戏精口癖】提醒（不按黑名单判死刑，而是揪出段首极短空心宣告/姿态句，交由审稿人做“删句后信息是否归零”测试）；
     · 篇内自适应【非主题复读雷达】（纯统计检测跨 ≥3 段重复出现的高频短语或套喻，无需预设词表）；
     · 句长呼吸波形、欧化弱动词、“的”字链与聊天机器人残留定位。
   - 跨篇自适应模型口癖挖掘（`--tics <文件或目录...>`）：
     · 将任意模型（DeepSeek / Claude / GPT / Qwen 等）写的 3 篇以上不同主题草稿，与内置的 247 篇 pre-2025 真实人类中文语料基线（human_baseline_ngrams.json）做跨主题频次对比；
     · 自动浮现该模型跨不同话题反复粘上的隐蔽口癖短语与段首姿势——零黑名单、对任何未来模型可复用。
"""

import argparse
import collections
import json
import re
import statistics
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_BASELINE_PATH = SCRIPT_DIR / "human_baseline_ngrams.json"

# 塑料套话与高频 AI 安全词（仅作热点提示，非一刀切禁令）
PLASTIC_WORDS = [
    "赋能", "抓手", "闭环", "生态", "格局", "矩阵", "底座", "壁垒", "织锦",
    "心智", "破圈", "组合拳", "飞轮", "痛点", "颠覆性", "革命性",
    "彰显", "凸显", "折射", "见证了", "标志着", "致力于", "旨在", "深耕",
    "至关重要", "不可或缺", "深远影响", "全方位", "多维度", "无缝", "里程碑",
]

# 句首/句中显性连接词拐杖与路标元话语
CONNECTOR_CRUTCHES = [
    "此外", "另外", "与此同时", "值得注意的是", "需要指出的是", "不难发现",
    "总而言之", "综上所述", "简而言之", "换言之", "基于此", "由此可见",
    "诚然", "不可否认", "显而易见", "毋庸置疑",
]

# 聊天机器人外壳与元话语残留
CHATBOT_RESIDUE = [
    r"当然可以[！!，,]?",
    r"好问题[！!]?",
    r"希望(以上内容|这)对(您|你)有(所)?(帮助|启发)",
    r"如果您?(需要|想)让我",
    r"[（(][^）)]*约\s*\d+\s*字[^）)]*[）)]",
    r"可按需删减",
]

# 恶性欧化、弱动词名词化与高频二元/宣传套路
NOMINALIZATION_PATTERNS = [
    (r"对[^，。；！？]{2,20}进行(了)?[^，。；！？]{2,12}", "“对……进行……”弱动词名词化嫌疑"),
    (r"实现(了)?(对)?[^，。；！？]{2,18}的(提升|优化|改善|降低|突破|增长|跨越)", "“实现了……的提升/优化”名词化嫌疑"),
    (r"完成(了)?对[^，。；！？]{2,18}的[^，。；！？]{2,8}", "“完成了对……的……”臃肿结构"),
    (r"作为[^，。；！？]{2,18}的(体现|证明|象征|缩影|代表)", "“作为……的体现/证明”系动词回避与夸大意义"),
    (r"(从而|进而)(彰显|凸显|体现|展示|反映)了", "句尾分词式虚假深度尾巴（“从而彰显/体现了……”）"),
    (r"不仅[^，。；！？]{2,25}[，,]更(是)?[^，。；！？]{2,25}", "“不仅……更（是）……”递进排比高频套路"),
    (r"(想解决的|这)?不是[^，。；！？]{2,22}[，,]而是[^，。；！？]{2,25}", "“不是 X，而是 Y”二元对立拔高套路"),
    (r"(毛病|问题|病根|原因|症结|核心|关键)不(在于|在)[^，。；！？]{2,20}[，,](也)?不(在于|在)[^，。；！？]{2,20}", "“毛病不在 A，也不在 B”平装版二元排除架子"),
    (r"你是否(也)?(曾|还在)?为[^，。；！？]{2,25}(苦恼|烦恼|焦虑|头疼)", "电视购物式反问开场套路"),
    (r"少(喝|点)一杯(咖啡|奶茶)", "“少喝一杯咖啡”陈腐促销烂梗"),
    (r"对[^，。；]{1,8}[，,]?(这)?意味着[^。！？]{4,35}[；;。]\s*对[^，。；]{1,8}[，,]?(这)?意味着", "“对A意味着……对B意味着……”角色排比宣传腔"),
]

# 中药铺平行抽屉信号
DRAWER_PATTERNS = [
    r"(?:一是|二是|三是|四是|五是)",
    r"(?:其一|其二|其三|其四)",
    r"(?:首先|其次|再次|最后)[，,]",
    r"从[^，。；：]{1,8}(?:层面|角度|维度|来看|看)[，,]",
]

# 报幕/表演指令/说书人架子的【结构特征】（按语用功能而非穷举词表）
# 共同特征：站在内容外面宣布"我要开始说/我不藏着/把两件事并排看/此时还没有答案"，删掉后实证信息损失往往为零
STAGE_DIRECTION_PATTERNS = [
    (r"(?:有)?[两三几](?:件|个)?(?:事|点|处|条)[^。！？]{0,10}(?:提前|先|说清楚|不打算|不藏|摊开|摆上桌|说明)", "报幕/表演坦诚"),
    (r"(?:需要|得|必须)?先(?:说明|说清楚|交代|提一句|把[^，。]{1,8}说在前面)", "报幕预告"),
    (r"(?:不打算|不想|没必要)(?:藏着|隐瞒|绕弯子|回避)", "表演坦诚姿态"),
    (r"把(?:这)?[两三]?[^，。]{1,10}(?:并排|放在一起|摆在一起|摊开)看", "评论员/说书人架子"),
    (r"(?:此时|这时候|到这一步)还(?:没有|没)(?:答案|结论|真相)", "侦探播客悬念报幕"),
    (r"^(?:问题|毛病|症结|原因|差别|区别|关键|核心|排查|分摊|修复)(?:也|就)?(?:出在|落在|先从|得改|不难|不复杂)", "段首空心主题宣告/立靶句"),
]

# 篇内复读检测中忽略的常见高频中文虚词/结构片段
COMMON_FUNCTION_FRAGMENTS = {
    "我们", "他们", "自己", "一个", "这个", "那个", "这些", "那些", "不是", "没有",
    "可以", "如果", "因为", "所以", "但是", "还是", "就是", "已经", "开始", "之后",
    "之前", "时候", "地方", "东西", "问题", "办法", "一样", "一直", "一起", "一下",
    "一点", "一些", "不会", "不能", "不要", "不用", "不仅", "不过", "只是", "只有",
    "虽然", "然而", "而且", "或者", "以及", "对于", "关于", "通过", "进行", "需要",
    "应该", "可能", "其实", "最后", "然后", "接着", "这样", "那样", "怎么", "什么",
    "为什么", "的是", "的人", "的事", "的时候", "就可以", "是不是", "有没有",
    "并不是", "也不是", "也不会", "都没有", "并没有", "而不是", "而是", "的话",
    "来说", "来看", "其中", "同时", "因此", "于是", "甚至", "依然", "仍然", "目前",
}

SENT_SPLIT_RE = re.compile(r"[^。！？!?；;\n]+[。！？!?；;]?")
CLAUSE_SPLIT_RE = re.compile(r"[，,；;：:]+")
NEG_CLAUSE_RE = re.compile(
    r"(?:没有|没|并非|并不是|并不|既不|也不|还不|又不|不需要|不用|不做|不依赖|不含|不涉及|无须|无需|并无|也无|未|"
    r"不(?!过|少|仅|但|错|知|管|论|怕|妨|然|同|足|到|够|久|断|停|禁|得不))"
)


def detect_consecutive_negations(sents: list[str]) -> list[tuple[str, int]]:
    """
    检测同一句中连续 2 个及以上含否定词（不/没有/没/无需/未/并无等）的分句，
    提醒审稿人检查是否属多余的“先列它不是/没有什么”否定并列。
    """
    hits: list[tuple[str, int]] = []
    for sent in sents:
        clauses = [c.strip() for c in CLAUSE_SPLIT_RE.split(sent) if char_len(c) >= 2]
        if len(clauses) < 2:
            continue
        run: list[str] = []
        for c in clauses:
            if NEG_CLAUSE_RE.search(c):
                run.append(c)
            else:
                if len(run) >= 2:
                    hits.append(("，".join(run), len(run)))
                run = []
        if len(run) >= 2:
            hits.append(("，".join(run), len(run)))
    return hits


def load_human_baseline(path: Path = DEFAULT_BASELINE_PATH) -> dict | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def strip_markdown_noise(text: str) -> str:
    text = re.sub(r"^---.*?---", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    return text


def split_paragraphs(text: str) -> list[str]:
    text = strip_markdown_noise(text)
    lines = [ln.strip() for ln in text.splitlines()]
    paras = []
    buf = []
    for ln in lines:
        if not ln:
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        # 仅跳过纯标题短行（防止单行内标题粘连正文时误跳整段）
        if ln.startswith("#") and len(ln) <= 60 and "。" not in ln:
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        if ln.startswith("#") and "。" in ln:
            ln = re.sub(r"^#{1,6}\s*\S+\s+", "", ln)
        buf.append(ln)
    if buf:
        paras.append(" ".join(buf))
    return paras


def split_sentences(para: str) -> list[str]:
    raw = SENT_SPLIT_RE.findall(para)
    sents = [s.strip() for s in raw if len(re.sub(r"\s+", "", s)) >= 2]
    return sents


def char_len(s: str) -> int:
    return len(re.sub(r"[\s\W_]+", "", s, flags=re.UNICODE))


def zh_len(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def detect_stage_direction_openers(paras: list[str]) -> list[tuple[int, str, str]]:
    """结构化识别段首的报幕句、表演坦诚句、评论员起手句或极短空心立靶句。"""
    hits = []
    for idx, p in enumerate(paras, 1):
        sents = split_sentences(p)
        if not sents:
            continue
        head = sents[0].strip()
        head_clean = re.sub(r"[。！？!?；;：:]+$", "", head)
        matched_reason = None
        for pat, reason in STAGE_DIRECTION_PATTERNS:
            if re.search(pat, head_clean):
                matched_reason = reason
                break
        # 结构兜底：有后续句子的段落，如果第一句极短（4~14汉字）、不含数字与引号且以冒号收尾，
        # 或包含高度抽象元词（"件事/两点/方面/步骤/原因/问题/结论"）而无具体事实
        if not matched_reason and len(sents) >= 2:
            zl = zh_len(head_clean)
            has_digit = bool(re.search(r"\d", head_clean))
            has_quote = bool(re.search(r"[“”\"「」`]", head_clean))
            if 4 <= zl <= 14 and not has_digit and not has_quote:
                if head.endswith(("：", ":")) or re.search(
                    r"(?:件事|两点|三点|两处|方式|方法|原因|问题|毛病|症结|区别|答案|结论|边界|前提)",
                    head_clean,
                ):
                    matched_reason = "极短空心引导/立靶句"
        if matched_reason:
            hits.append((idx, head[:48], matched_reason))
    return hits


def detect_intra_draft_echoes(paras: list[str], baseline: dict | None) -> list[tuple[str, int, int]]:
    """
    篇内自适应复读检测（无黑名单）：
    寻找在同一篇稿件里跨 ≥3 个不同段落重复出现的 2~4 字中文片段。
    借助人类基线频次过滤掉普通高频词，保留可能是“这篇粘上的口癖/套喻”或核心主题词，
    交由审稿人一眼分辨（是必要术语就留，是无意识复读的套喻如连用五次“这笔账/落在”就换掉）。
    """
    if len(paras) < 3:
        return []
    para_sets: list[set[str]] = []
    total_counts: collections.Counter = collections.Counter()
    for p in paras:
        pset = set()
        for chunk in re.findall(r"[\u4e00-\u9fff]+", p):
            for n in (2, 3, 4):
                for i in range(len(chunk) - n + 1):
                    g = chunk[i : i + n]
                    total_counts[g] += 1
                    pset.add(g)
        para_sets.append(pset)

    doc_freq: collections.Counter = collections.Counter()
    for pset in para_sets:
        for g in pset:
            doc_freq[g] += 1

    hu_ngrams = baseline["ngrams"] if baseline else {}
    hu_total = baseline["total_zh_chars"] if baseline else 1_000_000
    draft_chars = max(sum(zh_len(p) for p in paras), 1)

    candidates = []
    for g, pf in doc_freq.items():
        if pf < 3 or g in COMMON_FUNCTION_FRAGMENTS:
            continue
        # 过滤以纯助词开头或结尾的碎片（如"的账""了一""在的"）
        if g[0] in "的了是在和与把被让给向从到就也都又还很更最不没" and len(g) == 2:
            continue
        if g[-1] in "的了着过在和与也都很" and len(g) == 2:
            continue
        hu_c = hu_ngrams.get(g, 0)
        # 在真实人类语料里非常高频的通用词（每十万字 > 80 次）不报
        if hu_c / hu_total * 100_000 > 80:
            continue
        draft_rate = total_counts[g] / draft_chars * 100_000
        hu_rate = (hu_c + 1.0) / hu_total * 100_000
        ratio = draft_rate / hu_rate
        if ratio >= 8.0 or total_counts[g] >= 4:
            candidates.append((pf, total_counts[g], len(g), ratio, g))

    # 优先展示跨段最多、较长且不被更长片段包含的词
    candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3]), reverse=True)
    kept = []
    kept_words: list[str] = []
    for pf, cnt, _ln, _ratio, g in candidates:
        if any(g in w or w in g for w in kept_words):
            continue
        kept.append((g, pf, cnt))
        kept_words.append(g)
        if len(kept) >= 8:
            break
    return kept


def analyze_text(text: str) -> str:
    baseline = load_human_baseline()
    report = []
    report.append("=" * 68)
    report.append("【文本结构与自适应口癖 X 光透视单（非量化打分 · 仅供审稿参考）】")
    report.append("=" * 68)
    report.append(
        "⚠️ 审稿铁律：本透视单不打总分。请【切勿】只对下方标出的词句做局部替换补丁！\n"
        "   动刀前必须先人工核验：全文是不是“每段先下结论”的 PPT 卡片？是否顺着事情本身往前走？"
    )
    report.append("-" * 68)

    # 1. 宏观骨架与中药铺信号扫描
    report.append("\n[一、宏观篇章、段首句与报幕口癖扫描]")
    paras = split_paragraphs(text)
    if not paras:
        return "未检测到有效正文段落。"

    para_lens = [char_len(p) for p in paras]
    report.append(f"- 正文段落数：{len(paras)} 段 | 各段净字数序列：{para_lens}")
    if len(para_lens) >= 3:
        mean_p = statistics.mean(para_lens)
        stdev_p = statistics.pstdev(para_lens)
        cv_p = stdev_p / mean_p if mean_p > 0 else 0
        if cv_p < 0.18:
            report.append(
                "  💡 提示：各段落篇幅高度均等（像尺子量出的豆腐块）。真实人类文章通常长短落差很大，请检查是否给常识和核心卡点分了同等篇幅。"
            )

    drawer_hits = []
    for pat in DRAWER_PATTERNS:
        matches = re.findall(pat, text)
        if len(matches) >= 3:
            sample = matches[:5]
            if isinstance(sample[0], tuple):
                sample = [m[0] for m in sample]
            drawer_hits.append(" / ".join(sample))
    if drawer_hits:
        report.append(
            f"  💡 提示：检测到平行列举骨架（{'; '.join(drawer_hits)}）。\n"
            "     请执行【段落互换测试】：这些要点是环环相扣的推进链，还是静态平铺的“中药铺抽屉”？"
        )

    # 均质说明书标签体检测（常见于 AI 辅助生成的实验报告/技术复盘：反复出现 **设计要点**: / **优势**: / **权衡因素**: 等）
    label_card_pat = re.compile(
        r"^(?:\d+\.\s*|[-*]\s*)?(?:\*\*)?(?:设计要点|关键设计|设计权衡|权衡因素|优势|优点|特点|实现特点|关键验证点|测试内容|解决方案|启示|检查目的|核心挑战|易错点补充|参数选择理由)(?:\*\*)?\s*[：:]"
    )
    label_card_hits = []
    for i, p in enumerate(paras, 1):
        m = label_card_pat.match(p.strip())
        if m:
            label_card_hits.append((i, m.group(0).strip()))
    if len(label_card_hits) >= 4:
        sample_labels = "、".join(f"第{i}段「{lbl}」" for i, lbl in label_card_hits[:5])
        report.append(
            f"  💡 提示：检测到均质“说明书标签卡片体”（共 {len(label_card_hits)} 处，如 {sample_labels}）。\n"
            "     真实课程实验与技术复盘往往按排查顺序与因果取舍自然展开，不会在每段代码下机械贴同一套标签。"
        )

    # 段首句一览：不打分，只把每段第一句排成一列，让审稿人自己读
    if len(paras) >= 2:
        report.append("\n[段首句一览（只读这一列，像不像一份提纲？）]")
        for i, p in enumerate(paras, 1):
            sents = split_sentences(p)
            head = sents[0] if sents else p
            report.append(f"  {i}. {head[:52]}{'…' if len(head) > 52 else ''}")
        report.append(
            "  💡 如果这一列连起来像 PPT 每页的标题（每段先宣布主题或下结论，后文只是支撑），全文就是总分卡片。\n"
            "     试着从事情最先发生的动作、具体物件或上一段留下的尾巴起步，把判断放到证据后面。"
        )

    # 结构化报幕/表演指令口癖提醒（非黑名单：用“信息归零删句测试”检验）
    stage_hits = detect_stage_direction_openers(paras)
    if stage_hits:
        report.append("\n[报幕/表演姿态句嫌疑（请逐句做“删掉这句后信息是否归零”测试）]")
        for pno, snippet, reason in stage_hits:
            report.append(f"  · 第 {pno} 段首：「{snippet}」 （{reason}）")
        report.append(
            "  💡 检验法：拿掉上面那句（或前半句），直接把后面的事实说出来——如果一点真实信息都没丢，\n"
            "     那句就是 AI 在“报幕”或“表演坦诚/说书”，直接删掉往往更像真人开口说话。"
        )

    # 篇内自适应复读雷达（无黑名单）
    echoes = detect_intra_draft_echoes(paras, baseline)
    if echoes:
        items = "、".join(f"「{w}」(跨{pf}段/共{cnt}次)" for w, pf, cnt in echoes)
        report.append(f"\n[篇内跨段复读雷达（自适应统计，非禁词表）]")
        report.append(f"  · 跨多段重复片段：{items}")
        report.append(
            "  💡 请人工分辨：其中哪些是本文离不开的核心主题词（留着），哪些是模型在这一篇里无意识粘上的\n"
            "     口癖、万金油动词或反复反刍的套喻（如连用五次“这笔账”“落在”“说清楚”），后者应化开。"
        )

    # 首尾高危检查
    first_para = paras[0]
    if re.search(r"(近年来|随着.{2,15}的(发展|演进|普及|到来)|在.{2,15}背景下)", first_para[:60]):
        report.append(
            f"  💡 首段开篇提示：首句疑似宏大背景“清嗓子”（“{first_para[:38]}……”），试着砍掉前两句直接进真问题。"
        )
    last_para = paras[-1]
    if re.search(r"(总而言之|综上所述|唯有如此|只有.{2,20}才能|以期为.{2,20}提供|共创|最后一公里|不肯熄|奠定了坚实的基础|打下了坚实的基础|深刻体会到|受益匪浅|收获很大|双刃剑|不是银弹|真正的效率提升来自人机协作|替我完成思考|掌握了一套.{0,6}方法论)", last_para[-160:]):
        report.append(
            f"  💡 结尾收束提示：末段疑似总结复述、口号拔高或糖水升华（“……{last_para[-45:]}”），测试直接删去末句是否更有力。"
        )

    # 2. 句长呼吸波形（Burstiness）
    report.append("\n[二、句法节奏与突发度（Burstiness）波形]")
    all_sent_lens = []
    for idx, p in enumerate(paras, 1):
        sents = split_sentences(p)
        s_lens = [char_len(s) for s in sents]
        all_sent_lens.extend(s_lens)
        report.append(f"- 第 {idx} 段句长序列（净字数）：{s_lens}")

    if len(all_sent_lens) >= 4:
        stdev_s = statistics.pstdev(all_sent_lens)
        short_cnt = sum(1 for x in all_sent_lens if x <= 12)
        very_long_cnt = sum(1 for x in all_sent_lens if x >= 55)
        if stdev_s < 10.5:
            report.append(
                "  💡 节奏预警：全文句长起伏较小，节拍偏均质。可在关键处用自然短句换气，但别硬造短宣告句。"
            )
        if short_cnt == 0 and max(all_sent_lens) > 35:
            report.append(
                "  💡 换气预警：全文没有 ≤12 字的短句供读者换气，检查是否存在连续憋气长句。"
            )
        if short_cnt / len(all_sent_lens) > 0.55:
            report.append(
                "  💡 矫枉过正预警：短碎句占比过高，小心掉入“断句电报体”，检查因果推进是否被切碎。"
            )
        if very_long_cnt > 0:
            report.append(
                f"  💡 工作记忆提示：共有 {very_long_cnt} 个句子净字数 ≥55 字；区分“连环的字套娃”（该拆）与“动词连推蓄势长句”（别盲拆）。"
            )

    # 3. 欧化句法、“的”字链与连接词/塑料词扫描
    report.append("\n[三、欧化句法、连接词拐杖与塑料词热点定位]")
    all_sents = [s for p in paras for s in split_sentences(p)]

    de_heavy = [s for s in all_sents if s.count("的") >= 4 and char_len(s) >= 30]
    if de_heavy:
        report.append(f"- 连环“的”字密集句（共 {len(de_heavy)} 处，示例）：")
        for s in de_heavy[:3]:
            report.append(f"    · {s[:65]}{'…' if len(s) > 65 else ''} （含 {s.count('的')} 个“的”）")

    nom_hits = []
    for pat, label in NOMINALIZATION_PATTERNS:
        for m in re.finditer(pat, text):
            nom_hits.append(f"「{m.group(0)}」 → {label}")
    for snippet, count in detect_consecutive_negations(all_sents):
        nom_hits.append(
            f"「{snippet}」 → 连续 {count} 处否定并列嫌疑（检查是否先说“没有/不做 X，也不 Y”，改为直接陈述它是什么/做了什么）"
        )
    if nom_hits:
        report.append(f"- 弱动词/名词化/高频套路热点（共 {len(nom_hits)} 处）：")
        for h in nom_hits[:8]:
            report.append(f"    · {h}")

    triads = re.findall(r"[\u4e00-\u9fff]{2,10}、[\u4e00-\u9fff]{2,10}(?:以及|及|与|和|或)[\u4e00-\u9fff]{2,12}", text)
    if len(triads) >= 3:
        report.append(
            f"- 三段式并列高频出现（共 {len(triads)} 处，如：{' / '.join(triads[:4])}）：\n"
            "  💡 检查是否落入“逢列举必凑三项”的强迫症，两项说清就别凑第三项。"
        )

    found_connectors = [w for w in CONNECTOR_CRUTCHES if w in text]
    if found_connectors:
        counts = ", ".join(f"{w}×{text.count(w)}" for w in found_connectors)
        report.append(
            f"- 显性连接词/路标元话语命中：{counts}\n"
            "  （逐一做遮盖测试：删掉它，靠“上句尾巴咬下句头”自然衔接）"
        )

    found_plastic = [w for w in PLASTIC_WORDS if w in text]
    if found_plastic:
        counts = ", ".join(f"{w}×{text.count(w)}" for w in found_plastic)
        report.append(
            f"- 中频安全塑料词命中：{counts}\n"
            "  （除非属于专业术语或引文，否则换成具体动作与可核查细节）"
        )

    residue_hits = []
    for pat in CHATBOT_RESIDUE:
        for m in re.finditer(pat, text):
            residue_hits.append(m.group(0))
    if residue_hits:
        report.append(f"- ⚠️ 聊天助手元话语残留（必须清除）：{residue_hits}")

    if not (de_heavy or nom_hits or found_connectors or found_plastic or residue_hits):
        report.append("- ✓ 表层词水干净，但别放松——真正隐蔽的 AI 味常藏在【段首句一览】和【报幕口癖】里。")

    report.append("\n" + "=" * 68)
    report.append("下一步：先看段首句像不像提纲、有没有删掉不丢信息的报幕句，再决定整体怎么顺着事情重写。")
    report.append("=" * 68)
    return "\n".join(report)


def collect_tic_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            for ext in ("*.md", "*.txt"):
                files.extend(sorted(p.rglob(ext)))
    # 过滤掉评委审稿单与 X 光日志，只保留成稿（若目录下存在 final.md，优先收 final.md）
    finals = [f for f in files if f.name == "final.md"]
    if finals:
        return [f for f in finals if "M0_Baseline" not in f.parts]
    return [f for f in files if f.name not in ("judge_critique.md", "full_trace.md", "v1_draft.md")]


def analyze_cross_draft_tics(
    paths: list[str],
    baseline_path: Path = DEFAULT_BASELINE_PATH,
    min_topics_override: int | None = None,
) -> str:
    """
    自适应跨篇模型口癖雷达（零黑名单）：
    在多篇不同主题的 AI 草稿中，自动发现“跨主题高频复用、但在真实人类语料里极少出现”的短语、段首姿势与句式骨架。
    同时适配 4–5 篇小型探针校准批次与几十篇大型评测批次。
    """
    baseline = load_human_baseline(baseline_path)
    if not baseline:
        return f"未找到人类基线文件：{baseline_path}"

    files = collect_tic_files(paths)
    if len(files) < 2:
        return f"跨篇口癖检测至少需要 2 篇（建议 4–5 篇不同主题）稿件，当前仅找到 {len(files)} 篇。"

    # 按“主题组”归并（若目录结构为 .../task_id/M*/final.md，则同一 task 记作 1 个主题，避免同一题的 4 个模式互相刷频）
    groups: dict[str, list[tuple[str, str]]] = collections.defaultdict(list)
    for f in files:
        if f.name == "final.md" and len(f.parts) >= 3:
            group_key = f.parts[-3]
        else:
            group_key = f.stem
        txt = f.read_text(encoding="utf-8", errors="replace")
        groups[group_key].append((str(f), txt))

    n_groups = len(groups)
    # 小型探针校准批次（每个主题仅 1 篇、总篇数 <= 8）自动放宽到跨 2 主题即可捕获，但提高过表达倍率门槛防噪
    small_batch = len(files) <= 8
    if min_topics_override is not None:
        min_groups = max(2, min_topics_override)
    else:
        min_groups = 2 if small_batch or n_groups < 4 else 3
    min_count = 2 if small_batch else max(min_groups, 3)

    ai_counts: collections.Counter = collections.Counter()
    ai_groups: dict[str, set[str]] = collections.defaultdict(set)
    ai_examples: dict[str, dict[str, str]] = collections.defaultdict(dict)
    ai_chars = 0
    stage_opener_samples: list[tuple[str, str, str]] = []
    para_openers_by_group: dict[str, list[str]] = {}
    structural_counts: collections.Counter = collections.Counter()
    em_dash_total = 0

    for gkey, docs in groups.items():
        for fname, txt in docs:
            clean_txt = strip_markdown_noise(txt)
            em_dash_total += clean_txt.count("——")
            for pat, label in NOMINALIZATION_PATTERNS:
                c = len(re.findall(pat, clean_txt))
                if c:
                    structural_counts[label] += c
            triad_c = len(
                re.findall(
                    r"[\u4e00-\u9fff]{2,10}、[\u4e00-\u9fff]{2,10}(?:以及|及|与|和|或)[\u4e00-\u9fff]{2,12}",
                    clean_txt,
                )
            )
            if triad_c:
                structural_counts["三段式并列（A、B与C）"] += triad_c

            paras = split_paragraphs(txt)
            if gkey not in para_openers_by_group:
                heads = []
                for p in paras:
                    ss = split_sentences(p)
                    if ss:
                        heads.append(ss[0][:42] + ("…" if len(ss[0]) > 42 else ""))
                para_openers_by_group[gkey] = heads

            for _pno, snip, reason in detect_stage_direction_openers(paras):
                stage_opener_samples.append((gkey, snip, reason))
            seen_in_doc = set()
            for p in paras:
                for s in split_sentences(p):
                    for chunk in re.findall(r"[\u4e00-\u9fff]+", s):
                        ai_chars += len(chunk)
                        for n in (2, 3, 4, 5):
                            for i in range(len(chunk) - n + 1):
                                ng = chunk[i : i + n]
                                ai_counts[ng] += 1
                                if ng not in seen_in_doc:
                                    seen_in_doc.add(ng)
                                    if gkey not in ai_examples[ng] and len(ai_examples[ng]) < 2:
                                        ai_examples[ng][gkey] = s[:40]
            for ng in seen_in_doc:
                ai_groups[ng].add(gkey)

    hu_ngrams = baseline["ngrams"]
    hu_total = baseline["total_zh_chars"]

    scored = []
    for ng, gset in ai_groups.items():
        if len(gset) < min_groups or ai_counts[ng] < min_count:
            continue
        if ng in COMMON_FUNCTION_FRAGMENTS:
            continue
        if len(ng) == 2 and (ng[0] in "的了是在和与把被让给向从到就也都又还很更最不没" or ng[-1] in "的了着过在和与也都"):
            continue
        ai_rate = ai_counts[ng] / max(ai_chars, 1) * 100_000
        hu_c = hu_ngrams.get(ng, 0)
        hu_rate = (hu_c + 1.0) / hu_total * 100_000
        ratio = ai_rate / hu_rate
        min_ratio = 10.0 if len(gset) == 2 else 6.0
        if ratio >= min_ratio:
            scored.append((ratio, len(gset), ai_counts[ng], hu_c, ng))

    scored.sort(key=lambda x: (x[1], x[0], x[2]), reverse=True)

    # 去重子串（保留信息更完整的长片段）
    picked = []
    picked_strs: list[str] = []
    for ratio, ngroups, ac, hc, ng in scored:
        if any(ng in s or s in ng for s in picked_strs):
            continue
        picked.append((ratio, ngroups, ac, hc, ng))
        picked_strs.append(ng)
        if len(picked) >= 25:
            break

    out = []
    out.append("=" * 72)
    out.append("【自适应跨篇模型口癖雷达（零黑名单 · 对比 247 篇真实人类中文语料）】")
    out.append("=" * 72)
    out.append(f"分析样本：{len(files)} 份稿件，归并为 {n_groups} 个不同主题（总汉字数约 {ai_chars}）")
    out.append(f"人类基线：{baseline['source']}（{baseline['doc_count']} 篇，约 {hu_total} 汉字）")
    out.append(
        "⚠️ 使用方式：不要把下面列出的词直接做成死黑名单！\n"
        "   先看例句，剔除正常业务/题材词，只提炼真正的【说话姿态、段首习惯与高频句式口癖】，\n"
        "   写入 tics-cache/<model-slug>.md。"
    )
    out.append("-" * 72)

    out.append(f"\n[一、跨 ≥{min_groups} 个不同主题显著过高频的隐蔽口癖候选]")
    if not picked:
        out.append("  ✓ 未检出跨多主题显著异常复用的隐蔽短语。")
    else:
        for ratio, ngroups, ac, hc, ng in picked:
            ex = " / ".join(f"[{k}]“{v}”" for k, v in ai_examples[ng].items())
            out.append(f"  · 「{ng}」  跨 {ngroups}/{n_groups} 主题 · 出现 {ac} 次（人类基线 {hc} 次）")
            out.append(f"      例句：{ex}")

    out.append("\n[二、跨稿件反复出现的段首报幕 / 表演姿态句]")
    if not stage_opener_samples:
        out.append("  ✓ 未检出明显的段首报幕或表演姿态句。")
    else:
        seen_snips = set()
        shown = 0
        for gkey, snip, reason in stage_opener_samples:
            if snip in seen_snips:
                continue
            seen_snips.add(snip)
            out.append(f"  · [{gkey}] 「{snip}」 （{reason}）")
            shown += 1
            if shown >= 20:
                break

    out.append("\n[三、跨篇句式姿态与段首骨架摘要]")
    if structural_counts:
        for label, cnt in structural_counts.most_common(8):
            out.append(f"  · {label}：共 {cnt} 处")
    else:
        out.append("  · 未见明显欧化弱动词或二元对立套路聚集。")
    if em_dash_total >= max(3, len(files)):
        out.append(f"  · 破折号（——）总计 {em_dash_total} 处（检查是否习惯用破折号做二次解释/强行拔高）")
    if small_batch:
        out.append("  · 各探针段首句一览（检查哪些题材仍像 PPT 提纲）：")
        for gkey, heads in para_openers_by_group.items():
            out.append(f"      [{gkey}] " + " | ".join(heads[:6]))

    out.append("\n" + "=" * 72)
    return "\n".join(out)


USER_CACHE_DIR = Path.home() / ".cache" / "human-writing" / "tics-cache"


def normalize_model_slug(model_name: str) -> str:
    """将模型名规范化为缓存文件名（去掉路由前缀如 wb/、openai/，全小写，特殊字符转连字符）。"""
    name = model_name.strip()
    if "/" in name:
        name = name.rsplit("/", 1)[-1]
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", name).strip("-").lower()
    return slug or "unknown-model"


def check_model_cache(model_name: str) -> str:
    slug = normalize_model_slug(model_name)
    cache_file = USER_CACHE_DIR / f"{slug}.md"
    existing = sorted(p.name for p in USER_CACHE_DIR.glob("*.md")) if USER_CACHE_DIR.exists() else []
    lines = [
        f"model_slug: {slug}",
        f"cache_dir: {USER_CACHE_DIR}",
        f"cache_file: {cache_file}",
        f"exists: {'yes' if cache_file.exists() else 'no'}",
        f"existing_caches: {', '.join(existing) if existing else '(none)'}",
    ]
    return "\n".join(lines)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="非打分式文本结构透视镜、跨篇自适应口癖雷达与用户级口癖缓存查询"
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="单篇模式：传入待检文件路径（留空则读 stdin）；--tics 模式：传入多个文件或目录路径",
    )
    parser.add_argument(
        "--tics",
        action="store_true",
        help="跨篇自适应模型口癖挖掘模式：对比内置真实人类语料基线，自动浮现任意模型跨主题复用的隐蔽口癖",
    )
    parser.add_argument(
        "--min-topics",
        type=int,
        default=None,
        help="可选：手动指定 --tics 至少跨几个不同主题才上榜（默认小型探针批次为 2，大批量为 3）",
    )
    parser.add_argument(
        "--cache-check",
        metavar="MODEL_NAME",
        default=None,
        help="查询用户级口癖缓存目录（~/.cache/human-writing/tics-cache/）是否存在对应模型档案",
    )
    args = parser.parse_args()

    if args.cache_check:
        print(check_model_cache(args.cache_check))
        return

    if args.tics:
        if not args.paths:
            print("错误：--tics 模式需要传入至少一个目录或多个稿件路径。", file=sys.stderr)
            sys.exit(1)
        print(analyze_cross_draft_tics(args.paths, min_topics_override=args.min_topics))
        return

    if args.paths:
        content = Path(args.paths[0]).read_text(encoding="utf-8")
    else:
        content = sys.stdin.read()

    print(analyze_text(content))


if __name__ == "__main__":
    main()
