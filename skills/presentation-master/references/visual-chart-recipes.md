# Visual, Chart & Illustration Minimalism Recipes

> *"Design a graph to view, not a graph to read."* — Jean-luc Doumont

---

## 1. The `1 → 4` Chart Surgery (Raw Table / Excel → 0.5-Second Visual)
Never put a live audience through a multi-column numerical table or raw spreadsheet chart. Transform it in four deterministic cuts:
1. **Strip the cage**: Remove outer chart borders, card boxes, background fills, 3D shadows, and gridlines.
2. **Humanize the units & kill redundant axes**: Translate raw units like `92190 (亿元)` into instant human scale (`9.2 万亿`), and place direct values next to bars/endpoints instead of forcing eye ping-pong against axes or legend boxes.
3. **Gray out the supporting cast**: Set all baselines/competitors to quiet neutral gray (`#CBD5E1` / `#DEDAD2` on light, `#334155` on dark).
4. **Pop out the single hero & write the takeaway math**: Apply your single saturated accent color exclusively to the protagonist bar/curve, and state the ratio directly (`134 FPS · 2,200× faster` or `9.2 万亿 · 占 67%`), always horizontally (never rotated 90°).

---

## 2. Specialized Academic & Analytical Visual Recipes (Kill Identical Bars & Meaningless Donuts)

AI decks fail worst when they reuse the same bar chart or donut chart for every analytical slide. Match the visual form to the exact cognitive question:

### A. Ablation Studies (消融实验 — Show the *Process*, Not Black Text or Equal-Length Bars)
- **Never**: Paste a 12-column LaTeX table, or plot 92.1% vs. 91.4% vs. 90.8% as identical-looking bars (and never truncate bar y-axes to fake drama).
- **Recipe 1 — Step-Down / Step-Up Waterfall (Bridge)**: Anchor **Full System** (or **Baseline**) as a solid bar; float each removed/added module as a signed delta brick (`-13.3%`, `-8.1%`) connected by thin dashed hairlines so the eye sees *which single piece carried the gain*.
- **Recipe 2 — Component Unplugging Schematic**: Repeat a simplified 3–4 block pipeline; keep active modules clean, **gray out + slash/unplug** the ablated component, and pin its exact `Δ` metric directly beside the gap.
- **Recipe 3 — Dot / Lollipop Delta Plot**: When absolute metrics cluster tightly (e.g., 90%–95%), plot explicit `Δ` from a zero-baseline reference line with dots/lollipops instead of bars.
- **Progressive Reveal**: In `.pptx`, use deterministic **multi-slide builds** (Slide N shows Full System → Slide N+1 grays out Module A and drops the delta) so the audience watches the ablation happen live.

### B. Attribution & Root-Cause Analysis (归因过程 — Never Use a Donut Chart!)
- **Never**: Slap a meaningless donut/pie chart on a root-cause slide; human eyes cannot compare similar arc lengths or see causal direction.
- **Recipe 1 — Attribution Waterfall (McKinsey Bridge)**: Solid Start (`Baseline`) → 3–5 floating signed driver bricks ranked by materiality → Solid End (`Actual`), with an outline-only brick for any residual/unexplained gap.
- **Recipe 2 — Quantitative Sankey / Flow Diagram**: Encode attribution share directly in **band width** (mute context bands to light gray; highlight the single root-cause stream in 1 accent color).
- **Recipe 3 — Annotated Stage Funnel**: 4–6 sequential stages annotated with stage name, absolute count, and stage-to-stage drop-off %.

### C. Paper-Grade Architecture & Mechanism Diagrams (Code-Rendered, Never PPT Box Mazes)
- **Never**: Draw architecture diagrams with native PPT rounded rectangles, drop shadows, gradients, or unlabeled arrows that merely restate a numbered list.
- **Code-First Stack**: Render clean **HTML/CSS/SVG via headless Chromium** (`scripts/render_svg_visual.py`, `2×` Retina scale) or Matplotlib/TikZ-style vector graphics.
- **3-Second Legibility Rules**:
  1. Left-to-right forward flow; snap all elements to a consistent `4px` grid.
  2. Hairline strokes (`1–1.5px`), zero shadows, zero gradients; group by whitespace, not nested cages.
  3. Collapse standard plumbing into `3–5` macro blocks on live slides; mute standard modules to gray and apply **1 accent color exclusively to your novel contribution**.
  4. Annotate key tensor/data dimensions (`[B, C, H, W]`) and label non-standard edges (`skip`, `async`).

### D. High-Contrast Before / After Text & Design Diffs (1-Second Pop — Never Flat Side-by-Side Boxes)
- **Never**: Put two 100-character paragraphs inside identical beige rounded cards side by side, forcing the audience to play "spot the difference" on a projector.
- **Visual Diff Plate Recipe (HTML/SVG → 2× PNG)**:
  1. Render unchanged context in muted low-contrast gray (`#94A3B8`).
  2. Slice deleted fluff/clichés with crisp **coral strikethrough (`#C93B1E`)**.
  3. Spotlight the **single surgical addition or active verb** in bold ink / soft accent highlight.
  4. Add a proportional **length-shrinkage bar** (`103 字 → 67 字 · -35%`) or **slope line** (`95 秒 → 28 秒`) so the gain reads in 0.5 seconds.

---

## 3. Adding Wit & Engagement via Custom Metaphorical Illustrations (Platform-Agnostic Method)

Abstract claims become 10× more engaging and memorable when paired with **humorous, relatable editorial illustrations**:

### 5 Universal Rules for Cohesive, Non-Cheesy Illustrations
1. **Lock a Single Deck-Wide Style Charter**: One exact background hex matching your slide canvas (e.g., `#F8F7F3`), one primary linework ink (`#0F172A`), and 1–2 restricted accent colors in clean editorial flat/gouache style.
2. **Pure Illustrations Only — Strict Zero-Text Rule Inside Generated Raster Artwork**: Image-generation models must ONLY generate pure visual illustrations, never any text, letters, numbers, labels, or full-slide layouts. Add all headlines and annotations as native editable text or vector SVG layers.
3. **Specify Intentional Negative-Space Zones**: Reserve clear empty margins so typography breathes cleanly.
4. **Seamless Canvas Normalization**: Normalize near-background corner pixels to the exact slide canvas RGB so artwork floats with **zero rectangular box seams**.
5. **Alternate Humor with Forensic Proof**: Open hooks and mental models with playful illustrations; switch to custom SVG/code diagrams and visual Diff plates for hard evidence.

---

## 4. High-DPI Seamless Composite Rendering
When rendering HTML/SVG diagrams, ablation waterfalls, or Before/After visual Diff plates via `scripts/render_svg_visual.py` (headless Chromium):
- Render at **2× Retina resolution** (`device_scale_factor=2`) with exact slot aspect ratio (`0.0%` distortion).
- Ensure `font-family: "Noto Sans CJK SC", "PingFang SC", "Microsoft YaHei", sans-serif` and `<html lang="zh-CN">` so Simplified Chinese glyphs and `“”` quotes render crisply.
- Keep `≥ 40–60px` internal safety margins so no stroke or label clips at the edge.
