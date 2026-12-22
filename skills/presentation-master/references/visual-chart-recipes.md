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

## 2. Dismantling Box-Maze Architecture Diagrams
When faced with a 10-box system diagram:
- Ask: *"Which single step is my actual contribution?"*
- Collapse standard plumbing into 1 quiet input step and 1 quiet output step.
- Remove every rectangular border box around text; establish hierarchy purely via **number scale + font weight + clean whitespace + 1 accent color on the core innovation** (`01 Input` → **`02 Core Innovation [Accent]`** → `03 Result`).

---

## 3. Adding Wit & Engagement via Custom Metaphorical Illustrations (Platform-Agnostic Method)

Abstract claims become 10× more engaging and memorable when paired with **humorous, relatable editorial illustrations**. This methodology applies regardless of which image-generation model, vector drawing library, or illustration workflow is available in the current environment:

### Where Humorous / Metaphorical Illustrations Shine Most
- **Opening Empathy & Shared Fate**: e.g., a frameless triptych of the scenarios everyone faces (pitch stage, lab group meeting, classroom podium), or a view from behind the lectern showing real distracted audience archetypes (scrolling a phone, sleeping, daydreaming of a goldfish, snacking, eyes spinning with loading circles).
- **Anthropomorphizing Cognitive / Technical Constraints**: e.g., depicting the listener's narrow-bandwidth brain as an overheating mini computer chip with a tiny cooling fan getting distracted by a passing butterfly; or contrasting a firehose blasting paper sheets into an overflowing teacup vs. a small teapot placing one single drop.
- **Behavioral Before / After Contrasts**: e.g., dumping a 10-volume tower of blueprints onto a dinner plate (*"giving the whole cow"*) vs. lifting a cloche on one sizzling steak (*"the 30-second beef advertisement"*); or hunching backward waving a mosquito-like red laser squiggle vs. facing the audience open-handed in front of a self-highlighting chart.

### 5 Universal Rules for Cohesive, Non-Cheesy Illustrations
1. **Lock a Single Deck-Wide Style Charter**:
   - Define **one exact background hex** matching your slide canvas (e.g., warm gallery ivory `#F8F7F3`), **one primary linework ink** (e.g., deep navy `#0F172A`), and **1–2 restricted accent colors** (e.g., coral `#E85D3F` + soft sky blue `#93C5FD`) in clean modern editorial flat style. Uniformity across all illustrations makes the deck look art-directed rather than patched from random clipart.
2. **Pure Illustrations Only — Strict Zero-Text Rule Inside Generated Raster Artwork**:
   - **Image-generation models must ONLY generate pure visual illustrations, never any text, letters, numbers, labels, or full-slide text layouts.**
   - *Why*: Baking text into raster pixels makes it impossible for the user to fine-tune wording, adjust phrasing, fix typos, or change font styles later — and frequently introduces garbled CJK/Latin glyphs. Any screens, signs, books, or charts inside the drawing must stay blank or show simple abstract shapes only.
   - Add all headlines, labels, data values, and `❌ / ✅` captions as **native editable text elements** in the slide, HTML, or vector composition layer so the user retains 100% control.
3. **Specify Intentional Negative-Space Zones**:
   - For cover or spec-callout slides: place the subject on one half (e.g., right 52%) and keep the other half (left 48%) completely empty background space for typography.
   - For side-by-side contrasts: compose two frameless vignettes separated only by clean background whitespace (never boxed inside comic frames).
4. **Seamless Canvas Normalization (Eliminate Rectangular Seams)**:
   - Generated raster backgrounds often drift by a few RGB points (e.g., `(249, 248, 243)` vs. `(248, 247, 243)`), leaving a faint rectangle edge on light slides. Sample the corner pixels and normalize near-background tones within a small tolerance to the exact slide background RGB (or gently feather outer margins) so the artwork melts invisibly into the slide.
5. **Alternate Humor with Forensic Proof**:
   - Use playful illustrations to open chapters, disarm skepticism, and teach mental models; then switch to real annotated screenshots and sharp data visuals when proving concrete domain claims.

### Mandatory Illustration Verify Gate (Before Assembly)
- [ ] **Zero-Text Verify**: Visually inspect every generated illustration file individually; confirm **zero stray letters, numbers, pseudo-text, or watermarks** exist anywhere in the pixels. If the image model leaked text, regenerate or cleanly paint it out before embedding.
- [ ] **Editability Verify**: Confirm every visible title, label, and caption on the final slide is a native editable text object that the user can directly tweak without regenerating images.
- [ ] **Seamless Edge Verify**: Confirm the normalized background blends invisibly into the slide canvas with zero visible rectangular border.

---

## 4. Composing Persuasive Before / After Plates
When teaching or pitching a redesign, show — don't just tell:
- Pair the **authentic negative specimen** on the left (with a crisp red highlight box/circle isolating the exact collision, dense table, or hollow slogan card) against the **redesigned minimalist positive version** on the right.
- Add a 1-line diagnostic caption under each side (`❌ Problem root cause` vs. `✅ Why the redesign works in <3 seconds`).

---

## 5. High-DPI Seamless Composite Rendering
When rendering vector diagrams or multi-panel Before/After plates to raster PNGs (e.g., via `scripts/render_svg_visual.py` or any headless browser / SVG rasterizer):
- Render at **2× Retina resolution** (e.g., `1280×640` viewport at `2×` device scale → `2560×1280` for `2:1` Evidence slots, or `2400×1350` for `16:9` full-bleed slots).
- Match the image aspect ratio (`width / height`) **1:1** to the target picture box on the slide (`0.0%` aspect distortion) and keep `≥ 50–60px` internal safety margins so labels never clip at the canvas edge.
