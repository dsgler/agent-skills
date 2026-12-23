#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
deck_xray.py — 非打分式 PPT 结构与反 AI 味 X 光透视单（Non-Numeric Deck X-Ray Mirror）

设计哲学（继承自 human-writing/scripts/prose_xray.py）：
1. 绝不输出任何综合评分（如 82/100）、评级或 PASS/FAIL，永远在解析成功时以 0 退出，
   杜绝 AI 为了凑指标而机械删图或微调像素的 Reward Hacking。
2. 机械几何校验（qa_pptx.py / validate_pptx.py）只管“有没有溢出/撞字”，
   本脚本负责把“零报错但依然一坨狗屎”的深层结构病灶摊在桌上：
   - [一] 标题骨架与叙事推进一览（一眼看出是故事弧还是中药铺抽屉目录）
   - [二] 视觉留白、图文密度与尾页拥挤度（真实 PNG 像素留白 + 剔除小图标后的纯文字页）
   - [三] 卡片框、标签胶囊、边角微文字与防御性元话语雷达
   - [四] 版式指纹与图表/表格重复雷达（防套路疲劳）
   - [五] 配色克制与强调色雷达（防乱用颜色）
   - [六] 简体中文排版与标点雷达（防缺失 <a:ea> / lang="zh-CN" 回退日文字形，防「」直角引号）
   - [七] 前后对比页视觉差异雷达（揪出无删除线、无色差的“无情陈列”）

用法：
    python3 scripts/deck_xray.py <deck.pptx> [--png-dir <dir>] [--png-glob <pattern>] [--json]
"""

import argparse
import collections
import colorsys
import json
import re
import sys
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
EMU_PER_INCH = 914400.0

WASTE_TITLE_PATTERNS = [
    r"^目录$", r"^CONTENTS$", r"^Outline$", r"^Agenda$",
    r"谢谢聆听", r"感谢聆听", r"^THANK\s*YOU", r"敬请批评指正",
]

DEFENSIVE_META_PATTERNS = [
    r"不新增[^，。；）\n]{0,16}事实",
    r"零新增[^，。；）\n]{0,12}",
    r"原素材没有",
    r"规则来源[：:]",
    r"（待填写）",
    r"〔[^〕]{1,8}〕",
    r"仅供参考",
]

DIFF_PAIR_KEYWORDS = [
    ("改前", "改后"),
    ("删前", "删后"),
    ("病态", "佳作"),
    ("机器默认", "人类"),
    ("Before", "After"),
    ("原版", "改版"),
]


def emu_to_in(val) -> float:
    return (val or 0) / EMU_PER_INCH


def hex_to_hsv(hex_str: str):
    h = hex_str.lstrip("#")
    if len(h) != 6:
        return (0.0, 0.0, 0.0)
    r, g, b = int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0
    return colorsys.rgb_to_hsv(r, g, b)


def is_accent_color(hex_str: str) -> bool:
    _, s, v = hex_to_hsv(hex_str)
    if s < 0.18 or v < 0.18 or (s < 0.35 and v < 0.78):
        return False
    if v > 0.90 and s < 0.12:
        return False
    return True


def count_zh(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def net_char_len(text: str) -> int:
    return len(re.sub(r"\s+", "", text))


def find_pngs(pptx_path: Path, png_dir: Path | None, png_glob: str) -> list[Path]:
    candidates = []
    if png_dir and png_dir.exists():
        candidates = list(png_dir.glob(f"{pptx_path.stem}_slide_*.png")) or list(png_dir.glob(png_glob))
    else:
        stem = pptx_path.stem
        for d in [
            pptx_path.parent / "slides_png",
            pptx_path.parent.parent / "intermediate",
            pptx_path.parent,
        ]:
            if d.exists():
                found = list(d.glob(f"{stem}_slide_*.png"))
                if not found:
                    found = list(d.glob("slide_*.png"))
                if found:
                    candidates = found
                    break

    def sort_key(p: Path):
        m = re.search(r"(\d+)\.png$", p.name)
        return (int(m.group(1)) if m else 9999, p.name)

    return sorted(candidates, key=sort_key)


def measure_png_whitespace(png_paths: list[Path]) -> list[float] | None:
    if not png_paths:
        return None
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return None

    ratios = []
    for p in png_paths:
        try:
            img = Image.open(p).convert("RGB")
            arr = np.asarray(img, dtype=np.int16)
            h, w, _ = arr.shape
            k = min(10, h // 4, w // 4)
            corners = np.concatenate([
                arr[:k, :k].reshape(-1, 3),
                arr[:k, w - k:].reshape(-1, 3),
                arr[h - k:, :k].reshape(-1, 3),
                arr[h - k:, w - k:].reshape(-1, 3),
            ], axis=0)
            bg = np.median(corners, axis=0)
            diff = np.max(np.abs(arr - bg), axis=2)
            ws = float(np.mean(diff <= 12) * 100.0)
            ratios.append(round(ws, 1))
        except Exception:
            ratios.append(-1.0)
    return ratios



NON_PORTABLE_OR_JP_FONTS = (
    "noto sans cjk", "noto serif cjk", "ms pgothic", "ｍｓ ｐゴシック",
    "ms gothic", "ms mincho", "yu gothic", "yu mincho", "hiragino kaku",
    "meiryo", "simsun", "宋体",
)

def inspect_theme_cjk_fallbacks(pptx_path: Path) -> list[str]:
    """Check ppt/theme/theme*.xml for unpatched empty <a:ea> or 宋体 / ＭＳ Ｐゴシック fallbacks."""
    import zipfile
    issues = []
    with zipfile.ZipFile(pptx_path, "r") as z:
        for name in sorted(z.namelist()):
            if name.startswith("ppt/theme/theme") and name.endswith(".xml"):
                xml_s = z.read(name).decode("utf-8", errors="ignore")
                if 'typeface="ＭＳ Ｐゴシック"' in xml_s or 'typeface="MS PGothic"' in xml_s:
                    issues.append(f"{name}: 仍含日文回退字体 ＭＳ Ｐゴシック")
                if 'script="Hans" typeface="宋体"' in xml_s:
                    issues.append(f"{name}: Hans 默认字体仍为老宋体")
                if '<a:ea typeface=""/>' in xml_s:
                    issues.append(f"{name}: 存在空 <a:ea typeface=""/>")
    return issues


def hex_luminance(hx: str) -> float:
    hx = hx.lstrip("#")
    r, g, b = int(hx[0:2], 16) / 255.0, int(hx[2:4], 16) / 255.0, int(hx[4:6], 16) / 255.0
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def detect_slide_polarity(prs: Presentation, png_paths: list[Path]) -> list[tuple[str, float]]:
    """Return list of (polarity_code, luminance) per slide: 'L' (light), 'T' (mid/tinted), 'D' (dark)."""
    from collections import Counter
    results = []
    try:
        from PIL import Image as _PILImage
        use_png = len(png_paths) == len(prs.slides)
    except Exception:
        _PILImage = None
        use_png = False
    if use_png:
        for p in png_paths:
            im = _PILImage.open(p).convert("RGB").resize((240, 135))
            w, h = im.size
            border = []
            for x in range(w):
                border.append(im.getpixel((x, 2)))
                border.append(im.getpixel((x, h - 3)))
            for y in range(h):
                border.append(im.getpixel((2, y)))
                border.append(im.getpixel((w - 3, y)))
            q_border = [((r // 16) * 16, (g // 16) * 16, (b // 16) * 16) for r, g, b in border]
            bg = Counter(q_border).most_common(1)[0][0]
            lum = (0.2126 * bg[0] + 0.7152 * bg[1] + 0.0722 * bg[2]) / 255.0
            code = "L" if lum >= 0.72 else ("D" if lum <= 0.30 else "T")
            results.append((code, round(lum, 3)))
        return results

    # Fallback: read <p:bg> solidFill from PPTX XML (default white = 1.0)
    for slide in prs.slides:
        lum = 1.0
        bg_el = slide._element.find(f".//{{{P_NS}}}bg")
        if bg_el is not None:
            srgb = bg_el.find(f".//{{{A_NS}}}srgbClr")
            if srgb is not None and srgb.get("val"):
                lum = hex_luminance(srgb.get("val"))
        code = "L" if lum >= 0.72 else ("D" if lum <= 0.30 else "T")
        results.append((code, round(lum, 3)))
    return results

def extract_slide_data(prs: Presentation) -> list[dict]:
    slide_w = emu_to_in(prs.slide_width)
    slide_h = emu_to_in(prs.slide_height)
    slides_info = []

    for idx, slide in enumerate(prs.slides, 1):
        text_boxes = []
        round_rects = 0
        bottom_pills = 0
        tiny_badges = 0
        micro_text_runs = 0
        kicker_hits = []
        corner_chrome_hits = []
        defensive_hits = []
        real_visuals = 0
        tiny_icons = 0
        monolith_pics = []
        pic_aspects = []
        charts = []
        tables = 0
        accent_colors = set()
        scheme_colors = set()

        total_zh_runs = 0
        missing_ea_runs = 0
        missing_zh_lang_runs = 0
        non_portable_fonts = set()
        jp_quotes = []
        ascii_zh_quotes = []
        strikethrough_runs = 0
        all_text_parts = []
        body_centers_x = []
        panel_fills = []
        panel_text_colors = []

        for shape in slide.shapes:
            left = emu_to_in(shape.left)
            top = emu_to_in(shape.top)
            w = emu_to_in(shape.width)
            h = emu_to_in(shape.height)
            area = w * h
            el = shape._element

            # Colors on shape
            for val in el.xpath('.//*[local-name()="srgbClr"]/@val'):
                hv = "#" + str(val).upper()
                if is_accent_color(hv):
                    accent_colors.add(hv)
            for val in el.xpath('.//*[local-name()="schemeClr"]/@val'):
                scheme_colors.add(str(val))

            # Geometry inspection
            prsts = el.xpath('.//*[local-name()="prstGeom"]/@prst')
            if "roundRect" in prsts:
                round_rects += 1
                if w >= 0.70 * slide_w and h <= 0.85 and top >= 0.75 * slide_h:
                    bottom_pills += 1
                if (h <= 0.45 and w <= 2.5) or (area <= 0.60):
                    tiny_badges += 1
            if "ellipse" in prsts and w <= 0.60 and h <= 0.60:
                tiny_badges += 1

            # Media
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                if w <= 0.55 and h <= 0.55:
                    tiny_icons += 1
                else:
                    real_visuals += 1
                    area_ratio = (w * h) / max(slide_w * slide_h, 0.01)
                    aspect = w / max(h, 0.01)
                    pic_aspects.append(round(aspect, 2))
                    if area_ratio >= 0.45 and aspect >= 1.5:
                        monolith_pics.append((round(w, 1), round(h, 1), round(area_ratio * 100)))
            if shape.has_chart:
                charts.append(str(shape.chart.chart_type).split()[0])
            if shape.has_table:
                tables += 1

            # Major body shapes for layout clustering
            if top >= 1.15 and area >= 0.75 and w < 0.82 * slide_w:
                body_centers_x.append(round(left + w / 2.0, 1))
                sp_fills = el.xpath('./*[local-name()="spPr"]/*[local-name()="solidFill"]/*[local-name()="srgbClr"]/@val')
                if sp_fills:
                    panel_fills.append((left, "#" + str(sp_fills[0]).upper()))

            # Text frame inspection
            if shape.has_text_frame:
                full_txt = shape.text_frame.text.strip()
                if not full_txt:
                    continue
                all_text_parts.append(full_txt)
                max_pt = 0.0
                shape_colors = set()

                for para in shape.text_frame.paragraphs:
                    pPr = para._p.find(f"{{{A_NS}}}pPr")
                    defRPr = pPr.find(f"{{{A_NS}}}defRPr") if pPr is not None else None
                    def_ea = defRPr.find(f"{{{A_NS}}}ea") if defRPr is not None else None

                    for run in para.runs:
                        rtxt = run.text
                        if not rtxt or not rtxt.strip():
                            continue
                        rPr = run._r.find(f"{{{A_NS}}}rPr")
                        sz = int(rPr.get("sz")) if (rPr is not None and rPr.get("sz")) else None
                        pt = (sz / 100.0) if sz else (run.font.size.pt if run.font.size else 14.0)
                        if pt > max_pt:
                            max_pt = pt
                        if sz is not None and sz < 1200:
                            micro_text_runs += 1
                            if top < 0.65 and rPr.get("spc") is not None:
                                kicker_hits.append(rtxt.strip()[:24])

                        if rPr is not None:
                            if rPr.get("strike") in ("sngStrike", "dblStrike"):
                                strikethrough_runs += 1
                            for val in rPr.xpath('.//*[local-name()="srgbClr"]/@val'):
                                shape_colors.add("#" + str(val).upper())

                        if count_zh(rtxt) > 0:
                            total_zh_runs += 1
                            ea_el = rPr.find(f"{{{A_NS}}}ea") if rPr is not None else None
                            has_ea = (ea_el is not None and ea_el.get("typeface")) or (
                                def_ea is not None and def_ea.get("typeface")
                            )
                            if not has_ea:
                                missing_ea_runs += 1
                            lang = rPr.get("lang") if rPr is not None else None
                            if lang not in ("zh-CN", "zh-SG"):
                                missing_zh_lang_runs += 1

                        for m in re.finditer(r"[「」『』]", rtxt):
                            start = max(0, m.start() - 4)
                            end = min(len(rtxt), m.end() + 5)
                            jp_quotes.append(rtxt[start:end].strip())
                        if re.search(r'"[\u4e00-\u9fff]+', rtxt):
                            ascii_zh_quotes.append(rtxt.strip()[:24])

                if top >= 1.15 and area >= 0.75 and w < 0.82 * slide_w:
                    panel_text_colors.append((left, shape_colors))

                if top >= 0.88 * slide_h and re.match(r"^\s*\d+\s*(/\s*\d+)?\s*$", full_txt):
                    corner_chrome_hits.append(full_txt)

                for pat in DEFENSIVE_META_PATTERNS:
                    m = re.search(pat, full_txt)
                    if m:
                        defensive_hits.append(m.group(0))

                text_boxes.append({
                    "text": full_txt,
                    "top": top,
                    "left": left,
                    "w": w,
                    "h": h,
                    "max_pt": max_pt,
                })

        # Pick primary headline
        headline = ""
        secondary_line = ""
        title_candidates = [
            tb for tb in text_boxes
            if not (tb["top"] < 0.60 and tb["max_pt"] <= 11.5)
        ]
        if title_candidates:
            title_candidates.sort(key=lambda b: (-b["max_pt"], b["top"]))
            headline = title_candidates[0]["text"].replace("\n", " ").strip()
            if net_char_len(headline) <= 4 and len(title_candidates) > 1:
                secondary_line = title_candidates[1]["text"].replace("\n", " ").strip()[:36]

        # Infer layout fingerprint
        if charts:
            media_tag = f"CHART({charts[0]})"
        elif tables:
            media_tag = "TABLE"
        elif real_visuals > 0:
            if monolith_pics:
                media_tag = "PIC_MONOLITH"
            elif real_visuals > 1:
                media_tag = f"SPLIT_PIC({real_visuals})"
            elif pic_aspects and pic_aspects[0] < 1.15:
                media_tag = "ART_ILLUST"
            else:
                media_tag = "HYBRID_PIC"
        elif tiny_icons > 0:
            media_tag = "ICON_ONLY"
        else:
            media_tag = "TEXT_ONLY"

        # Cluster x-centers within 0.8 in
        clusters = []
        for cx in sorted(body_centers_x):
            if not clusters or abs(cx - clusters[-1][-1]) > 0.8:
                clusters.append([cx])
            else:
                clusters[-1].append(cx)
        ncols = max(1, min(len(clusters), 4))
        grid_tag = f"{ncols}COL"
        geom_parts = []
        if round_rects:
            geom_parts.append(f"rr:{round_rects}")
        if tiny_badges:
            geom_parts.append(f"bdg:{tiny_badges}")
        fingerprint = "|".join([media_tag, grid_tag] + geom_parts)

        joined_text = "\n".join(all_text_parts)
        total_chars = net_char_len(joined_text)

        # Diff / comparison detection
        is_comparison = False
        for a, b in DIFF_PAIR_KEYWORDS:
            if a in joined_text and b in joined_text:
                is_comparison = True
                break
        if not is_comparison and ncols == 2 and round_rects >= 2:
            is_comparison = True

        same_panel_fill = False
        if len(panel_fills) >= 2:
            pf_sorted = sorted(panel_fills, key=lambda x: x[0])
            if pf_sorted[0][1] == pf_sorted[-1][1]:
                same_panel_fill = True

        same_panel_colors = False
        if len(panel_text_colors) >= 2:
            pt_sorted = sorted(panel_text_colors, key=lambda x: x[0])
            if pt_sorted[0][1] and pt_sorted[0][1] == pt_sorted[-1][1]:
                same_panel_colors = True

        waste_hit = any(re.search(p, headline, re.I) for p in WASTE_TITLE_PATTERNS)

        slides_info.append({
            "idx": idx,
            "headline": headline,
            "secondary_line": secondary_line,
            "waste_hit": waste_hit,
            "total_chars": total_chars,
            "real_visuals": real_visuals,
            "monolith_pics": monolith_pics,
            "tiny_icons": tiny_icons,
            "charts": charts,
            "tables": tables,
            "round_rects": round_rects,
            "bottom_pills": bottom_pills,
            "tiny_badges": tiny_badges,
            "micro_text_runs": micro_text_runs,
            "kicker_hits": kicker_hits,
            "corner_chrome_hits": corner_chrome_hits,
            "defensive_hits": defensive_hits,
            "fingerprint": fingerprint,
            "accent_colors": sorted(accent_colors),
            "scheme_colors": sorted(scheme_colors),
            "total_zh_runs": total_zh_runs,
            "missing_ea_runs": missing_ea_runs,
            "missing_zh_lang_runs": missing_zh_lang_runs,
            "non_portable_fonts": sorted(non_portable_fonts),
            "jp_quotes": jp_quotes,
            "ascii_zh_quotes": ascii_zh_quotes,
            "is_comparison": is_comparison,
            "strikethrough_runs": strikethrough_runs,
            "same_panel_fill": same_panel_fill,
            "same_panel_colors": same_panel_colors,
        })

    return slides_info


def print_report(pptx_path: Path, prs: Presentation, slides: list[dict], png_paths: list[Path], ws_ratios: list[float] | None):
    w_in = emu_to_in(prs.slide_width)
    h_in = emu_to_in(prs.slide_height)
    n = len(slides)
    total_chars_all = sum(s["total_chars"] for s in slides)
    avg_chars = total_chars_all / max(n, 1)

    print("=" * 72)
    print("【PPT 结构与反 AI 味 X 光透视单（非量化打分 · 仅供人工/AI 审稿参考）】")
    print("=" * 72)
    print(f"文件：{pptx_path.name} | 画布：{w_in:.2f} × {h_in:.2f} in | 共 {n} 页 | 平均 {avg_chars:.0f} 字/页（总计 {total_chars_all} 字）")
    if ws_ratios:
        print(f"渲染图：已匹配 {len(png_paths)} 张 PNG（已启用真实像素留白分析）")
    else:
        print("渲染图：未检测到渲染 PNG（跳过像素级留白分析；可用 --png-dir 指定）")
    print("⚠️ 审稿铁律：本透视单绝不输出总分、评级或 PASS/FAIL，防止为凑指标而机械删改。")
    print("   请结合渲染图逐项人工判断——机器只负责把盲区摊在桌上。")
    print("-" * 72)

    # Module 1: Narrative Headline Spine
    print("\n[一、标题骨架与叙事推进一览（只读这一列，像故事推进还是抽屉目录？）]")
    waste_slides = []
    for s in slides:
        tag = f"  S{s['idx']:02d}  {s['headline'][:46]}"
        if s["secondary_line"]:
            tag += f"  ｜  {s['secondary_line']}"
        if s["waste_hit"]:
            tag += "  [⚠️ 疑似废页]"
            waste_slides.append(f"S{s['idx']:02d}")
        print(tag)
    if waste_slides:
        print(f"  · 疑似目录/谢谢聆听废页：{', '.join(waste_slides)}")
    print("  💡 请做“顺序互换测试”：如果把中间几页调换顺序毫无违和感，说明写成了一格格“中药铺抽屉”而非因果推进的故事弧。")

    # Module 2: Whitespace, Visual Presence & Closing Density
    print("\n[二、视觉留白、图文密度与尾页拥挤度]")
    if ws_ratios and len(ws_ratios) == n:
        ws_line = "  ".join(f"S{i+1:02d}:{r:.0f}%" for i, r in enumerate(ws_ratios))
        print(f"  · 真实像素留白 %（带底色卡片视为已占用像素）：")
        for i in range(0, n, 6):
            chunk = "  ".join(f"S{j+1:02d}:{ws_ratios[j]:4.1f}%" for j in range(i, min(i + 6, n)))
            print(f"    {chunk}")
        crowded = [f"S{i+1:02d}({r:.0f}%)" for i, r in enumerate(ws_ratios) if 0 <= r < 52.0]
        if crowded:
            print(f"  · 视觉较满页（留白 < 52%）：{', '.join(crowded)}")
    text_only = [f"S{s['idx']:02d}({s['total_chars']}字)" for s in slides if s["real_visuals"] == 0 and not s["charts"] and s["tables"] == 0]
    heavy_text = [f"S{s['idx']:02d}({s['total_chars']}字)" for s in slides if s["total_chars"] >= 160]
    table_slides = [f"S{s['idx']:02d}" for s in slides if s["tables"] > 0]
    print(f"  · 无主视觉纯文字/纯图标页（忽略 ≤0.55in 小图标）：{', '.join(text_only) if text_only else '无'}（共 {len(text_only)}/{n} 页）")
    if heavy_text:
        print(f"  · 高字数页（≥160 字）：{', '.join(heavy_text)}")
    if table_slides:
        print(f"  · 原生表格页（LIVE TABLE）：{', '.join(table_slides)}")
    last = slides[-1]
    print(f"  · 尾页（S{last['idx']:02d}）文字量：{last['total_chars']} 字")
    print("  💡 高字数页、纯文字页与臃肿尾页会让观众陷入“默读 vs 听讲”撞车；检查能否拆成两页、换视觉 Diff 图或大幅减字。")

    # Module 3: Boxes, Tag Pills, Kickers & Defensive Text
    print("\n[三、卡片框、标签胶囊与边角杂物雷达]")
    total_rr = sum(s["round_rects"] for s in slides)
    rr_dist = [f"S{s['idx']:02d}×{s['round_rects']}" for s in slides if s["round_rects"] > 0]
    total_bdg = sum(s["tiny_badges"] for s in slides)
    bdg_dist = [f"S{s['idx']:02d}×{s['tiny_badges']}" for s in slides if s["tiny_badges"] > 0]
    micro_slides = [f"S{s['idx']:02d}" for s in slides if s["micro_text_runs"] > 0]
    kicker_slides = [f"S{s['idx']:02d}" for s in slides if s["kicker_hits"]]
    chrome_slides = [f"S{s['idx']:02d}({','.join(s['corner_chrome_hits'])})" for s in slides if s["corner_chrome_hits"]]
    def_items = [(f"S{s['idx']:02d}", h) for s in slides for h in s["defensive_hits"]]

    print(f"  · roundRect 容器框：共 {total_rr} 个" + (f"（{', '.join(rr_dist)}）" if rr_dist else "（0 个，画布干净）"))
    print(f"  · 微型标签胶囊/编号圆点：共 {total_bdg} 个" + (f"（{', '.join(bdg_dist)}）" if bdg_dist else "（0 个）"))
    print(f"  · < 12pt 微文字：{len(micro_slides)}/{n} 页检出" + (f"（含顶部字距眉题：{len(kicker_slides)} 页）" if kicker_slides else ""))
    if chrome_slides:
        print(f"  · 疑似页码/角标：{', '.join(chrome_slides)}")
    if def_items:
        print("  · 防御性元话语/过程说明残留：")
        for sid, hit in def_items[:8]:
            print(f"    · {sid}: “{hit}”")
    print("  💡 拿掉眉题、小胶囊、防御性小字和圆角底框，只靠对齐与留白，层级是否反而更清晰？")

    # Module 4: Layout & Chart Monotony
    print("\n[四、版式指纹与图表重复雷达]")
    fp_seq = [f"S{s['idx']:02d}:{s['fingerprint']}" for s in slides]
    for i in range(0, len(fp_seq), 4):
        print("  " + "  ".join(fp_seq[i:i+4]))
    consec = []
    for i in range(1, n):
        if slides[i]["fingerprint"] == slides[i-1]["fingerprint"]:
            consec.append(f"S{i:02d}→S{i+1:02d}({slides[i]['fingerprint']})")
    fp_counts = collections.Counter(s["fingerprint"] for s in slides[1:])  # exclude cover
    dominant = [(fp, cnt) for fp, cnt in fp_counts.most_common() if cnt >= 4 or (n >= 8 and cnt / n >= 0.25)]
    chart_counts = collections.Counter(c for s in slides for c in s["charts"])
    if consec:
        print(f"  · 相邻重复版式：{', '.join(consec)}")
    if dominant:
        print("  · 高频复用版式：" + "；".join(f"{fp}（{cnt} 页）" for fp, cnt in dominant))
    if chart_counts:
        print("  · 原生图表类型分布：" + "，".join(f"{k}×{v}" for k, v in chart_counts.items()))
    print("  💡 同一种版式或条形图反复出现会立刻引发审美疲劳，检查是否需要穿插示意图、视觉 Diff 或极简留白页。")

    # Module 5: Color Discipline
    print("\n[五、配色克制与强调色雷达]")
    all_accents = sorted({c for s in slides for c in s["accent_colors"]})
    multi_accent = [f"S{s['idx']:02d}({','.join(s['accent_colors'])})" for s in slides if len(s["accent_colors"]) >= 2]
    print(f"  · 全篇非中性强调色（HSV S≥0.18, V≥0.18）：{', '.join(all_accents) if all_accents else '无'}（共 {len(all_accents)} 色）")
    if multi_accent:
        print(f"  · 多强调色叠加页（≥2 色）：{', '.join(multi_accent[:10])}")
    print("  💡 理想状态下每页只用 1 个主角强调色，其余全部压灰；多色并存时请确认是否承载明确语义。")

    # Module 6: Simplified Chinese Typography & Punctuation
    total_zh_all = sum(s["total_zh_runs"] for s in slides)
    if total_zh_all > 0:
        print("\n[六、简体中文排版与标点雷达（检测到中文内容）]")
        ea_missing_slides = [f"S{s['idx']:02d}" for s in slides if s["missing_ea_runs"] > 0]
        lang_missing_slides = [f"S{s['idx']:02d}" for s in slides if s["missing_zh_lang_runs"] > 0]
        jp_q_slides = [(f"S{s['idx']:02d}", s["jp_quotes"]) for s in slides if s["jp_quotes"]]
        asc_q_slides = [f"S{s['idx']:02d}" for s in slides if s["ascii_zh_quotes"]]
        print(f"  · 缺失 <a:ea> 东亚字体标签：{len(ea_missing_slides)}/{n} 页" + ("（LibreOffice 极易回退日文字形！）" if ea_missing_slides else "（全部已绑定）"))
        print(f"  · 缺失 lang=\"zh-CN\" 属性：{len(lang_missing_slides)}/{n} 页")
        if jp_q_slides:
            samples = [f"{sid}:{qs[0]}" for sid, qs in jp_q_slides[:5]]
            print(f"  · 日文/繁体直角引号「」『』：{len(jp_q_slides)}/{n} 页（示例：{'、'.join(samples)}）")
        else:
            print("  · 日文/繁体直角引号「」『』：0 页（规范）")
        if asc_q_slides:
            print(f"  · 中文旁混用英文直引号 \"：{', '.join(asc_q_slides)}")
        bad_font_slides = [(f"S{s['idx']:02d}", s.get("non_portable_fonts", [])) for s in slides if s.get("non_portable_fonts")]
        theme_issues = inspect_theme_cjk_fallbacks(pptx_path)
        if bad_font_slides:
            bad_names = sorted({f for _, fs in bad_font_slides for f in fs})
            print(f"  · 跨平台缺失/偏日式字体名：{len(bad_font_slides)}/{n} 页（{', '.join(bad_names)}）— Windows/macOS PowerPoint 打开会丢字体并回退日式/宋体！")
        else:
            print("  · 跨平台字体兼容性：未检出 Linux 专有 Noto CJK 或日文字体名")
        if theme_issues:
            print(f"  · 母版 theme*.xml 未修补回退表：{'; '.join(theme_issues[:4])}")
        else:
            print("  · 母版 theme*.xml 东亚回退表：已修补（无 ＭＳ Ｐゴシック / 老宋体 残留）")
        if ea_missing_slides or lang_missing_slides or jp_q_slides or bad_font_slides or theme_issues:
            print("  💡 简体中文成稿请统一用 Microsoft YaHei / PingFang SC，显式写入 lang=\"zh-CN\" 与 <a:ea>，修补 theme*.xml，并统一用弯引号 “” ‘’。")

    # Module 7: Before/After Diff Contrast
    comp_slides = [s for s in slides if s["is_comparison"]]
    if comp_slides:
        print("\n[七、前后对比页视觉差异雷达]")
        comp_ids = ", ".join(f"S{s['idx']:02d}" for s in comp_slides)
        print(f"  · 检出疑似对比页：{comp_ids}（共 {len(comp_slides)} 页）")
        no_strike = [f"S{s['idx']:02d}" for s in comp_slides if s["strikethrough_runs"] == 0 and s["real_visuals"] == 0]
        same_fill = [f"S{s['idx']:02d}" for s in comp_slides if s["same_panel_fill"]]
        same_col = [f"S{s['idx']:02d}" for s in comp_slides if s["same_panel_colors"]]
        if no_strike:
            print(f"  · 纯文字对比且无删除线（strike=0）：{', '.join(no_strike)}")
        if same_fill:
            print(f"  · 左右面板底色完全一致：{', '.join(same_fill)}")
        if same_col:
            print(f"  · 左右面板文字色完全一致：{', '.join(same_col)}")
        print("  💡 观众没时间在投影仪上玩“找茬”：用删除线、降灰+单色高光或专门的视觉 Diff 图，让变化在 1 秒内跳出来。")


    # Module 8: Canvas Polarity Continuity (Anti-Flash Radar)
    polarities = detect_slide_polarity(prs, png_paths)
    if polarities:
        print("\n[八、全篇画布明暗极性带（跨页视觉连续性雷达）]")
        strip_tokens = []
        flashes = []
        for i, (code, lum) in enumerate(polarities):
            prev_c = polarities[i - 1][0] if i > 0 else None
            next_c = polarities[i + 1][0] if i + 1 < len(polarities) else None
            is_flash = (prev_c is not None and next_c is not None and prev_c == next_c and code != prev_c and {code, prev_c} == {"L", "D"})
            if is_flash:
                flashes.append(f"S{i+1:02d}({prev_c}→{code}→{next_c}, 亮度 {int(lum*100)}%)")
                strip_tokens.append(f"S{i+1:02d}:[{code}!]")
            else:
                strip_tokens.append(f"S{i+1:02d}:{code}")
        for row_i in range(0, len(strip_tokens), 8):
            print("  " + "  ".join(strip_tokens[row_i:row_i + 8]))
        if flashes:
            print(f"  · 检出孤立单页明暗频闪：{', '.join(flashes)} — 建议改为同极性大留白或微弱同色阶纸底（如亮度差 ≤ 8%），避免打断叙事与刺眼跳变。")
        else:
            print("  · 孤立单页明暗频闪（L→D→L / D→L→D）：0 处（视觉连续）")
        if len(polarities) >= 3 and polarities[0][0] != polarities[-1][0] and polarities[-1][0] != polarities[-2][0]:
            print(f"  · 非对称孤岛尾页：封面 S01 为 {polarities[0][0]}，但尾页 S{len(polarities):02d} 单独跳变为 {polarities[-1][0]}（请确认是否应与封面保持同一纸面极性）。")
        print("  💡 把全篇当作材质统一的画册：极性反转只用于首尾双深色封套或连续多页暗场章节，不用单页黑屏冒充呼吸节奏。")


    # Module 9: Editability & Monolith Image Radar (Anti-"PDF-in-PPTX")
    mono_slides = [s for s in slides if s.get("monolith_pics")]
    print("\n[九、可编辑性与整版贴图雷达（防“PPT 套壳 PDF”）]")
    if mono_slides:
        mono_desc = [f"S{s['idx']:02d}({s['monolith_pics'][0][2]}%面积, 原生仅{s['total_chars']}字)" for s in mono_slides]
        print(f"  · 检出横幅整版大图页（单图占面积 ≥ 45% 且宽高比 ≥ 1.5）：{len(mono_slides)}/{n} 页")
        print(f"    明细：{', '.join(mono_desc)}")
        print("  💡 请逐页审视：这些整版大图里是否夹带了本可用原生 PPT 富文本/形状实现的内容（如文字 Diff、三层列表、KPI 数字、简单框图）？")
        print("     原则：一图一语义——复杂图表只导纯图本体，文字与简单结构回归原生，让人类能改字、调位、加分步动画。")
    else:
        print("  · 横幅整版大图页（单图 ≥ 45% 面积）：0 页（原生与局部图拆分良好，可编辑性高）")

    print("\n" + "=" * 72)
    print("下一步：对照渲染图逐页检查视觉节奏与故事推进，再回源脚本修改。")
    print("=" * 72)


def main():
    parser = argparse.ArgumentParser(description="Non-numeric PPT X-Ray diagnostic mirror (anti-reward-hacking)")
    parser.add_argument("pptx", type=Path, help="Path to .pptx file")
    parser.add_argument("--png-dir", type=Path, default=None, help="Directory of rendered slide PNGs")
    parser.add_argument("--png-glob", type=str, default="*slide_*.png", help="Glob for PNGs inside --png-dir")
    parser.add_argument("--json", action="store_true", help="Output raw JSON facts (no scores)")
    args = parser.parse_args()

    if not args.pptx.exists():
        print(f"Error: file not found: {args.pptx}", file=sys.stderr)
        sys.exit(1)

    prs = Presentation(str(args.pptx))
    slides = extract_slide_data(prs)
    png_paths = find_pngs(args.pptx, args.png_dir, args.png_glob)
    ws_ratios = measure_png_whitespace(png_paths) if len(png_paths) == len(slides) else None

    if args.json:
        out = {
            "file": args.pptx.name,
            "slide_count": len(slides),
            "whitespace_pct": ws_ratios,
            "slides": slides,
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print_report(args.pptx, prs, slides, png_paths, ws_ratios)


if __name__ == "__main__":
    main()
