---
name: presentation-master
description: Design and build minimalist, story-driven, conference- and competition-grade presentations (PPTX, HTML slides, interactive web canvases, Typst/Slidev, and dual-purpose illustrated Markdown guides/scripts) backed by cognitive science, human-writing narrative flow, Chinese tech keynotes (雷军/罗永浩/柴静), competition pitch rules (互联网+/挑战杯国金/YC), civic storytelling, and top academic/keynote methodology (MIT Patrick Winston, MSR Simon Peyton Jones, ETH Markus Püschel, Michael Alley Assertion-Evidence, Jean-luc Doumont, Nancy Duarte, Edward Tufte, Cole Nussbaumer Knaflic). Use this skill whenever the user wants to create a presentation, PPT, slide deck, group meeting share (组会分享), academic oral talk (顶会 Oral / 答辩), competition pitch (大赛路演 / 互联网+ / 挑战杯), civic/ideological showcase (课程思政 / 我的专业我的国), web-based slides, speech script (演讲稿), or wants to audit/redesign an existing cluttered PPT — even if they only say "帮我做个汇报" or "整理成几页展示".
---

# Presentation Master

Build presentations that look like a SIGGRAPH/CVPR Oral, Apple/Xiaomi Keynote, Y Combinator / Gold-Medal Competition Pitch, or Editorial Magazine — never like an AI-generated template deck full of rounded cards, kickers, tag pills, identical bar charts, or walls of text.

**Core Anti-Hacking Principle**: Passing a schema/overflow validator (`0 errors`) does **NOT** mean a PPT is good. A deck with zero collisions can still be unreadable template slop. Always design with **global narrative consciousness (全局意识)** first, choose **visual-first formats** over boxed text, and inspect every deck through **both** structural QA and the **non-numeric X-Ray mirror (`scripts/deck_xray.py`)** plus rendered PNG eyeball review.

---

## ⚠️ Phase 0: Mandatory Pre-Flight Alignment Gate (Do NOT Assume Format or Style!)

Before generating visuals or slide code, check which of the **5 Alignment Dimensions** below are clear from the user's prompt. **If any critical dimension is missing or ambiguous, STOP and ask concise, structured questions first**:

1. **Deliverable Format(s)**: Native `.pptx`, standalone `.html` web slides, vector PDF (`Typst/Slidev`), and whether to include a **Dual-Purpose Illustrated Markdown (`.md`)** script/handout.
2. **Scenario Type & Audience**: Academic Oral / lab group meeting, competition / startup pitch, civic / classroom showcase, or workshop; domain peers vs. general audience.
3. **Visual Theme, Tone & Corner Chrome**:
   - **Light theme** (`#F8F7F3` warm ivory / `#FAFBFD` crisp white) vs. **Dark theme** (`#090C12` obsidian).
   - **Tone**: Restrained academic vs. witty editorial with custom metaphorical illustrations.
   - **Corner Chrome (默认全无 — 严禁擅自加页码、眉题与角标)**: Default to **zero corner page numbers, zero running footers, zero kickers, zero tag pills, and zero defensive subtitles**. Ask the user explicitly before adding citations, footnotes, or page numbers.
4. **Duration & Slide Budget**: Tightly timed (e.g., 10-min ≈ 12–16 slides) vs. deep dive (16–24 crisp breathing slides).
5. **Core Thesis, Opening Hook & Source Material**: Key thesis, real data/papers, or bad slides to teardown.

---

## Core Philosophy (Global Narrative + Visual-First + Anti-Slop)

Read `references/narrative-and-chinese-typography.md` and `references/methodology-playbook.md`:
1. **One Irreversible Story Spine, Not an Apothecary Drawer ("中药铺")**: Borrowed from `human-writing` — run the **Shuffle Test** on your slide titles. If swapping Slide N and Slide N+1 still makes sense, you built a flat catalog of drawers instead of a causal story arc. Show friction/evidence first, then reveal the principle.
2. **Information-Zero Cut Test (`信息归零删句测试`) on Every Slide Element**: Default to **zero kickers, zero tag pills, zero rounded card boxes, zero defensive subtitles** (`"案例：不新增原素材..."`). If deleting a label loses zero real facts, delete it.
3. **Visual-First, Never Box-Default**: Never default to native PPT `cards()`, `table()`, or flat side-by-side `comparison()` text boxes. Choose between:
   - **Full-bleed / frameless text-free metaphorical illustrations** (hooks, mental models),
   - **Code-rendered 2× Retina HTML/SVG visual plates** (`scripts/render_svg_visual.py` via Chromium) for architecture diagrams, ablation waterfalls/unplugging schematics, attribution bridges/Sankeys, and **high-contrast Visual Diff plates** (strikethrough + muted gray + 1 accent spotlight + shrinkage bar),
   - **Minimal kinetic typography breathing slides** (`>= 65%` whitespace, `<= 25` words) to pace cognitive load.
   - Use deterministic **multi-slide step builds** when unfolding complex diagrams or ablations instead of dumping walls of text.
4. **Asymmetric Breathing Rhythm, Canvas Polarity Discipline & Ultra-Minimal Close**: Alternate dense evidence/diff plates with quiet breathing slides (`>= 45–60%` true pixel whitespace). **Preserve canvas polarity across the deck**—create pauses via whitespace, scale contrast, or subtle same-polarity tonal paper shifts (`<= 8%` luminance delta, e.g., `#F8F7F3` -> `#EFECE4`), NEVER via isolated single-slide black flashes (`L->D->L`) or an asymmetric lone dark closing slide on a light-cover deck. Eliminate `目录 / Outline`, `01–04` filler dividers, and `谢谢聆听 / Thank You`. Keep the closing slide ultra-minimal (**3–12 punchy words** or 3 ultra-short phrases, never a wordy recap + Q&A card).
5. **Native-First & Editability Discipline (Anti-"PDF-in-PPTX" Monolith Images)**: Follow the 4-tier split in `references/narrative-and-chinese-typography.md` — keep text hierarchies, strikethrough/highlight Text Diffs, big KPI callouts, simple 2–4 box diagrams, and simple bars **100% native editable PPTX**; restrict script-rendered PNGs strictly to complex data/mechanism charts and **one semantic unit per image** (never weld two different modules or whole-slide prose into one giant `9in × 4in` dead PNG).
6. **Standard Simplified Chinese Typography (`zh-CN`)**: For Simplified Chinese decks, **always** use a real cross-platform Chinese font (`Microsoft YaHei` / `PingFang SC` — **never** Linux-only `Noto * CJK *` names in PPTX XML, which miss on Windows/macOS and fall back to Japanese fonts), bind `<a:ea typeface="..."/>` + `lang="zh-CN"` on every Chinese run, **patch `ppt/theme/theme*.xml`** (`Hans`/`Jpan`/`ea`) to eliminate `宋体`/`ＭＳ Ｐゴシック` fallbacks, and strictly use standard curly quotes `“”` / `‘’` (**zero `「」` / `『』`**).

---

## End-to-End Production Workflow (After Phase 0 Alignment)

### Phase 1: Global Storyboard & Visual-First Routing
Read `references/narrative-and-chinese-typography.md` and `references/chinese-and-multidomain.md`. Draft the slide-by-slide **Headline Spine** first and verify it passes the **Shuffle Test** before touching any code or images. Assign each slide a distinct visual vehicle (never repeating the same layout or chart type across consecutive slides).

### Phase 2: Visual Assets — Pure Illustrations + Code-Rendered 2× Diagrams & Diff Plates
Read `references/visual-chart-recipes.md` and `references/style-systems.md`:
1. **Pure Illustrations (Zero Text Inside Generated Art)**: Lock one canvas hex + ink + 1 accent color; generate strictly **text-free** illustrations and visually verify zero leaked letters/numbers before placement.
2. **Professional Code-Rendered Visuals (HTML/SVG → 2× Retina PNG via Chromium)**:
   - Use for architecture diagrams (4px grid, hairline strokes, 3–5 macro blocks, 1 accent for novel contribution), ablation waterfalls/unplugging diagrams, attribution bridges/Sankeys, and **Before/After Visual Diff plates** (strikethrough + fade-to-gray + 1 spotlight color + shrinkage bar).
   - Match exact slot aspect ratio (`0.0%` distortion) and bind `<html lang="zh-CN">` + SC fonts.

### Phase 3: Build in Confirmed Medium
Follow `references/format-workflows.md`. When building `.pptx` via `python-pptx`, inject `<a:ea>` + `lang="zh-CN"` on all Chinese runs, embed concise spoken speaker notes on every slide, and keep the canvas free of unrequested corner chrome.

### Phase 4: Dual-Lens QA — Anti-Hacking X-Ray + Rendered Visual Inspection (Zero Compromise)
Read `references/ai-ppt-antipatterns.md`. Passing mechanical validation is only step 1:
1. **Structural Gate**: Run schema/overflow checks (`scripts/qa_pptx.py` or `validate_pptx.py`) for 0 errors / 0 collisions / 0 stretched images.
2. **Non-Numeric X-Ray Mirror (Anti-Reward-Hacking)**: Export finished slides to PNGs and run:
   ```bash
   python3 scripts/deck_xray.py <deck.pptx> --png-dir <rendered_png_dir>
   ```
   `deck_xray.py` deliberately outputs **zero scores and zero PASS/FAIL grades** (just like `human-writing/scripts/prose_xray.py`). Read all 7 diagnostic panels critically:
   - Does the **Headline Spine** tell a story or read like a drawer catalog?
   - Are there **text-only walls**, **bloated closing slides**, or **low-whitespace (< 45%) slides**?
   - Did **roundRect cards, tag pills, kickers, or defensive meta-text** sneak back in?
   - Are **layouts or bar charts repeating**? Are **accent colors disciplined**, is the **canvas polarity strip** free of jarring `L→D→L` flashes, and are there **monolith whole-slide PNGs** hiding editable text?
   - Are **`<a:ea>` + `lang="zh-CN"`** bound and **`「」` brackets = 0**?
   - Do **Before/After slides** show unmistakable 1-second visual diff contrast?
3. **Rendered PNG Eyeball Check**: Visually inspect the contact sheet and dense/diagram slides as a real back-row viewer before handoff.

### Phase 5: Dual-Purpose Illustrated Markdown Edition (When Requested)
Read `references/script-and-delivery.md`. Export slides to `./slides_png/slide_01..NN.png`, write first-person spoken "talk-essay" prose beneath each image with `> 🎙️` stage cues and a top multi-duration pacing route, and sync back to slide notes.

---

## Bundled Resources Index

### `references/`
- `references/narrative-and-chinese-typography.md` — **NEW**: Global narrative spine (borrowed from `human-writing`), Shuffle Test, Visual-First format rules, and strict Simplified Chinese `<a:ea>` + `zh-CN` + `“”` typography rules.
- `references/visual-chart-recipes.md` — `1→4` chart surgery, **ablation waterfalls/unplugging, attribution bridges/Sankeys, paper-grade HTML/SVG architecture diagrams, high-contrast Visual Diff plates**, and pure text-free illustration rules.
- `references/ai-ppt-antipatterns.md` — Forensic 8 Deadly Sins of "一眼 AI" PPTs.
- `references/chinese-and-multidomain.md` — Lei Jun / Luo Yonghao / Chai Jing + competition pitch + civic + academic Oral playbooks.
- `references/methodology-playbook.md` — Cognitive science laws, Sparkline structure, and 3MT compression.
- `references/style-systems.md` — Light & dark palettes, type scales, spacing, and visual guardrails.
- `references/format-workflows.md` — Build pipelines for `.pptx`, `.html`, `Typst/Touying`, `Slidev`, and `.md`.
- `references/script-and-delivery.md` — Pacing math, spoken de-AI-ification, 2s pauses, and Dual-Purpose Illustrated Markdown guide.
- `references/sources-and-citations.md` — Catalog of international classics, Chinese benchmarks, and forensic anti-examples.

### `scripts/`
- `scripts/deck_xray.py` — **NEW**: Non-numeric, anti-reward-hacking PPT X-Ray diagnostic mirror (7 structural/visual/CJK radars, zero scores).
- `scripts/render_svg_visual.py` — Render HTML/SVG diagrams and Visual Diff plates into crisp 2× Retina PNGs via headless Chromium.
- `scripts/qa_pptx.py` — Automated `.pptx` schema & overflow validator.
