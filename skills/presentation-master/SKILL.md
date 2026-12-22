---
name: presentation-master
description: Design and build minimalist, conference- and competition-grade presentations (PPTX, HTML slides, interactive web canvases, Typst/Slidev, and dual-purpose illustrated Markdown guides/scripts) backed by cognitive science, Chinese tech keynotes (雷军/罗永浩/柴静), competition pitch rules (互联网+/挑战杯国金/YC), civic storytelling, and top academic/keynote methodology (MIT Patrick Winston, MSR Simon Peyton Jones, ETH Markus Püschel, Michael Alley Assertion-Evidence, Jean-luc Doumont, Nancy Duarte). Use this skill whenever the user wants to create a presentation, PPT, slide deck, group meeting share (组会分享), academic oral talk (顶会 Oral / 答辩), competition pitch (大赛路演 / 互联网+ / 挑战杯), civic/ideological showcase (课程思政 / 我的专业我的国), web-based slides, speech script (演讲稿), or wants to audit/redesign an existing cluttered PPT — even if they only say "帮我做个汇报" or "整理成几页展示".
---

# Presentation Master

Build presentations that look like a SIGGRAPH/CVPR Oral, Apple/Xiaomi Keynote, Y Combinator / Gold-Medal Competition Pitch, or Editorial Magazine — never like a generic or AI-generated PowerPoint template. Every slide obeys cognitive science: minimal text, zero meaningless boxes or bottom pill banners, zero live tables, one idea per slide, and a visual a zero-context audience grasps in under 3 seconds.

---

## ⚠️ Phase 0: Mandatory Pre-Flight Alignment Gate (Do NOT Assume Format or Style!)

**CRITICAL RULE**: Never silently assume whether the user wants a `.pptx`, an `.html` web deck, a PDF, or an accompanying `.md` document, and never invent their visual theme or scope when unspecified. Choosing `.html` when the user must upload a `.pptx` to a contest podium computer — or choosing a rigid dark 10-slide `.pptx` when they want a light-theme illustrated deep dive — wastes the entire build.

Before generating visuals or slide code, check which of the **5 Alignment Dimensions** below are already clear from the user's prompt. **If any critical dimension is missing or ambiguous, STOP and ask concise, structured questions first** (skip anything the user already answered, or offer a multi-version comparison only if they explicitly asked for choices):

1. **Deliverable Format(s) (产物形式 — 严禁默认假定 HTML 或 PPTX)**:
   - Native editable `.pptx`? Standalone `.html` web slides (editorial cinema vs. interactive live widgets)? Vector PDF (`Typst/Touying` or `Slidev/Marp`)?
   - Should we **also generate a Dual-Purpose Illustrated Markdown (`.md`)** (an image-rich document that serves simultaneously as a standalone human-readable article and a verbatim spoken script), a **1-page Podium Cue Card**, or **multiple contrasting versions**?
2. **Scenario Type & Audience (场景类型与受众)**:
   - Lab group meeting / top-conference Oral, startup / competition pitch (e.g., 互联网+ / 挑战杯 / Demo Day), civic / classroom showcase (e.g., 课程思政 / 公共汇报), technical workshop, or executive review?
   - Who is listening (domain peers, cross-disciplinary judges/investors, or zero-background newcomers)?
3. **Visual Theme, Tone & Corner Chrome (视觉主题、风格与边角极简约定)**:
   - **Light theme** (warm editorial ivory `#F8F7F3` or crisp academic white `#FAFBFD` — best for bright classrooms, daytime seminars, and rich positive/negative comparisons) vs. **Dark theme** (obsidian `#090C12` — best for theater keynotes and dramatic single-metric pitches)?
   - **Tone**: Serious & restrained, or **witty & engaging with custom metaphorical illustrations**?
   - **Page Numbers, Citations & Footnotes (默认全无 — 严禁擅自加页码与角标注释)**: Default to **zero corner page numbers (`01 / 20`), zero running footers, and zero corner annotations** to keep every slide as clean and simple as possible. If the scenario might require citing paper/dataset sources (e.g., academic Orals) or adding footnotes/page numbers, **ask the user explicitly before adding any**.
4. **Duration & Slide Budget (时长与页数弹性)**:
   - Strictly timed (e.g., 5-min pitch ≈ 8–10 slides; 10-min talk ≈ 12–18 slides) vs. **unconstrained / comprehensive** (e.g., 25–30 fast-paced 1-idea-per-slide pages packing extensive positive & negative examples)?
5. **Core Thesis, Opening Hook & Source Material (核心论点、开场切口与素材)**:
   - Specific opening hook or central thesis the user wants to lead with? Existing drafts, data, papers, or bad slides to teardown/redesign?

---

## Core Philosophy (Why Every Rule Exists)

1. **The Audience Is a Narrow-Bandwidth "Distracted Small Model" (MIT Patrick Winston / Cognitive Load)**: Listeners do not have a 1M-token context window. Working memory holds `4 ± 1` chunks, and humans have **only one language processor**: dense on-screen text forces silent reading (~350 chars/min), colliding head-on with your spoken voice (~145–150 chars/min). Replace text walls with visuals so ears and eyes run in parallel.
2. **Curse of Knowledge (Peyton Jones / Püschel / Lei Jun / Luo Yonghao)**: You lived underwater with your topic for 6 months; the audience only gets 10 minutes above water. Put only the **10% visual anchor** on screen, explain through everyday analogies (`陌生概念 = 熟知痛点 + 画面感`), and hook macro data to a personal or concrete incident (`柴静微观引信` / `雷军单数字锚点`).
3. **`Simple = sim (one) + plex (fold)` (Kevin Hale, YC)**: Every slide delivers **one fold** (one idea). If rehearsing a slide requires saying "also, look at the bottom right", split it into two slides immediately.
4. **Hick's Law & Pre-attentive Visuals (Doumont / Cleveland–McGill)**: Multi-box architecture diagrams are mazes, and live tables force silent mental math. Strip borders, gridlines, and legends; mute supporting data to gray and apply **one single accent color** to the sole protagonist.
5. **Narrative Sparkline, Not Waste Pages (Duarte / Peyton Jones)**: Eliminate `Outline / 目录`, repetitive `01–04` section filler pages, and `Thank You / 谢谢聆听` (which waste 25–30% of typical decks). Open directly with tension (*What Is*), alternate conflict and resolution (*What Could Be*), lead with concrete examples before formulas (*"Your paper is the beef; your talk is the beef advertisement"*), and freeze the final Q&A screen on **3 core takeaways**.

---

## End-to-End Production Workflow (After Phase 0 Alignment)

### Phase 1: Narrative Blueprint & Domain Routing
Read `references/chinese-and-multidomain.md` and `references/methodology-playbook.md` to match the confirmed scenario's rhetorical grammar (notice: **domain rhetorical logic is independent of file format** — any domain can be built as `.pptx`, `.html`, or PDF per the user's Phase 0 choice):
- **Academic Oral / Group Meeting**: Full-sentence Assertion-Evidence headlines, physical intuition visual before equations, log-scale/Pareto visual instead of multi-column tables, honest limitations slide, 3-point Contributions close.
- **Competition / Startup Pitch (互联网+ / 挑战杯 / YC)**: 1-sentence plain positioning, single shocking pain metric, 2×2 quadrant moat (never a self-congratulatory `✓/×` table), real traction metrics instead of 20-certificate thumbnail walls, detailed proofs tucked into `Slide 11+` Q&A backup slides.
- **Civic / Classroom / Public Storytelling (课程思政 / 公共汇报)**: Micro-incident or real engineering bottleneck hook → human struggle & discipline → honest gaps → concrete action tonight. Zero hollow slogan banners or 4-grid icon cards.
- **Methodological / Engaging Masterclass**: Humorous cognitive hook → forensic Before/After teardowns → actionable rules → memorable 3-law close.

### Phase 2: Visual Design — Diagrams, Metaphorical Illustrations & Real Before/After Contrasts
Read `references/style-systems.md` and `references/visual-chart-recipes.md`. Choose the right visual weapon for each slide:
1. ** Humorous & Metaphorical Editorial Illustrations (Platform-Agnostic Method)**:
   - Use custom illustrations to bring warmth, humor, and instant memorability to opening hooks, audience pain points, abstract mental models (e.g., *overheating tiny brain distracted by a butterfly*, *firehose blasting a teacup vs. teapot single drop*), and behavioral contrasts (*dumping heavy blueprints vs. serving a sizzling steak*, *shaky laser pointer back-turned vs. open-handed eye contact*).
   - **Universal Method (works with any image generator, vector tool, or illustration workflow)**:
     - *Style Charter*: Lock one exact canvas background hex across the whole deck (e.g., `#F8F7F3` warm ivory), one dark ink color, and 1–2 restricted accent colors so all artwork looks drawn by the same hand.
     - *Pure Illustration Only — Zero Text Inside Generated Art*: **Image-generation models must ONLY generate pure illustrations without any text, letters, numbers, or logos** (never generate whole slides with baked-in text or labeled diagrams as flat pixels). Text baked into raster images cannot be fine-tuned, reworded, or restyled by the user later and frequently garbles CJK/Latin characters. Keep every headline, data value, and `❌ / ✅` caption as a native editable text layer in the slide/HTML/vector file.
     - *Intentional Negative Space*: Specify clear empty zones (e.g., left 45% blank for cover/spec text, or frameless side-by-side vignettes separated only by whitespace).
     - *Seamless Edge Blending*: Normalize near-background corner/edge pixels to the exact slide canvas RGB so illustrations float organically with **zero rectangular box seams**.
2. **High-DPI Seamless Data Visuals & Annotated Before/After Plates**:
   - Transform raw tables/charts via the `1→4` surgery (strip cage/grid → humanize units like `92190 亿元 → 9.2 万亿` → gray out baselines → pop out 1 hero color).
   - Match diagram background hex and exact placement aspect ratio (`width / height`) to the slide slot so distortion is `0.0%`.

### Phase 3: Build in the Confirmed Medium
Follow `references/format-workflows.md` for the chosen output format (`.pptx` clean-slate batch build + embedded speaker notes, `100dvh` zero-scroll `.html`, `Typst/Touying`, or `Slidev`).

### Phase 4: Anti-AI-Slop & Dual-Gate Visual QA (Zero Compromise)
Read `references/ai-ppt-antipatterns.md` (the **8 Deadly Sins** distilled from 141 real layout bugs across 43 AI-generated slides). Every deck must pass **both** gates before handoff:
1. **Structural / Automated Gate**: Run schema & layout checks (e.g., `scripts/qa_pptx.py` for `.pptx`) until **0 validation errors, 0 text overflows, and 0 stretched images**.
2. **Rendered Visual & Editability Inspection Gate (Platform-Agnostic)**: Automated checks cannot see clipped SVG labels, lines crossing text, stray text baked into illustrations, or awkward single-character orphan wraps. Always verify both:
   - **Generated Illustration Zero-Text Verify**: Visually inspect every generated raster illustration *before* placing it on a slide; confirm **0 baked-in text, letters, numbers, pseudo-glyphs, or watermarks** so all slide text remains 100% user-editable (if any stray text appears, regenerate or cleanly remove it — never compromise).
   - **Clean-Canvas Chrome Verify**: Confirm **zero unrequested corner page numbers, running headers/footers, or bottom annotations/captions** — keep the canvas as clean and minimal as possible. Any citation, source line, or page number present must have been explicitly requested or confirmed by the user first (including in academic talks).
   - **Full-Deck Rendered Slide Verify**: Export/capture the finished slides as `1920×1080` PNG images (using whatever slide exporter, PDF-to-PNG converter, CLI renderer, or headless browser is available in the environment) and visually inspect contact grids + full-res spot checks, fixing every blemish before delivery.

### Phase 5: Dual-Purpose Illustrated Markdown Edition & Podium Kit
Read `references/script-and-delivery.md`. Whenever the user requests a script, readable handout, or dual-purpose `.md` companion:
- **Build a Dual-Purpose Illustrated Markdown (`.md`)** that works **both** as an engaging standalone illustrated article for human readers **and** as a verbatim spoken script on stage:
  1. Export every finished slide to `./slides_png/slide_01.png` .. `slide_NN.png` using relative paths so the `.md` renders cleanly anywhere (GitHub, VS Code, Obsidian, Typora).
  2. Beneath each `![Slide XX](./slides_png/slide_XX.png)`, write natural, spoken first-person narrative (de-AI-ified: zero stiff written glue words, vivid analogies, crisp rhythm).
  3. Place physical delivery cues (`pause 2.0s after flip`, `eye contact`, `point to callout`) inside subtle `> 🎙️` blockquotes so readers enjoy smooth prose while speakers see every stage cue.
  4. Include a top **Slide Routing Table** (e.g., *20-min Full Deep Dive* vs. *10-min Curated Core Route*) when the deck is extensive, and sync the spoken copy into the slide file's native Speaker Notes.

---

## Bundled Resources Index

### `references/`
- `references/ai-ppt-antipatterns.md` — Forensic 8 Deadly Sins of "一眼 AI" PPTs + zero-issue pre-flight gate.
- `references/chinese-and-multidomain.md` — Lei Jun / Luo Yonghao / Chai Jing + 互联网+/挑战杯国金 pitch rules + civic storytelling + academic Orals.
- `references/methodology-playbook.md` — Cognitive science laws, Sparkline structure, and 3MT compression.
- `references/style-systems.md` — Light & dark palettes, type scales, spacing, and visual guardrails.
- `references/format-workflows.md` — Build pipelines for native `.pptx`, standalone `.html`, interactive web canvas, Typst/Touying, Slidev, and Dual-Purpose Illustrated `.md`.
- `references/visual-chart-recipes.md` — `1→4` chart surgery, box-maze dismantling, **platform-agnostic humorous/metaphorical illustration method**, and 2× Retina rendering.
- `references/script-and-delivery.md` — Pacing math, spoken de-AI-ification, 2s silence pauses, podium cue cards, and **Dual-Purpose Illustrated Markdown authoring guide**.
- `references/sources-and-citations.md` — Catalog of 42 international classics, Chinese multi-domain benchmarks, `skills.sh` survey, and forensic AI anti-examples.

### `scripts/`
- `scripts/render_svg_visual.py` — Render HTML/SVG composite plates into crisp 2× Retina PNGs via headless browser.
- `scripts/qa_pptx.py` — Automated `.pptx` schema & overflow/stretch validator (`0 errors, 0 issues` gate).

### `assets/`
- `assets/templates/v5_light_editorial_masterclass_builder.py` — Light-theme `#F8F7F3` illustrated masterclass `.pptx` builder (with embedded speaker notes & Before/After plates).
- `assets/templates/v2_academic_oral_assertion_builder.py` — Light Assertion-Evidence academic Oral `.pptx` builder.
- `assets/templates/v4_startup_pitch_zen_morph_builder.py` — Dark Zen Keynote Morph pitch `.pptx` builder (`morph-1200`).
- `assets/templates/v3_frontend_slides_cinema_template.html` — Warm editorial cinema `.html` template (`E`-key inline edit).
- `assets/templates/v1_interactive_web_flagship_template.html` — Interactive web canvas `.html` template (3s glance test, `1→4` live chart surgery, `P`-key HUD).
- `assets/templates/Michael_Alley_Assertion_Evidence_16x9_Template.pptx` — Official 16:9 Assertion-Evidence reference `.pptx`.
- `assets/examples/illustrated_guide_and_script_example.md` — Complete 28-slide Dual-Purpose Illustrated Markdown Guide & Spoken Script exemplar.
- `assets/examples/10min_slide_blueprint_example.md` — 10-minute slide-by-slide blueprint exemplar.
- `assets/examples/10min_speech_script_example.md` — 10-minute pure spoken script exemplar.
