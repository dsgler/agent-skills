# Speech Script, Dual-Purpose Markdown & Stage Delivery Guide

---

## 1. Time & Word-Count Math
A calm, authoritative delivery leaves room for breath and 2-second pauses after slide flips:
- **Chinese**: **140–150 chars/min** (10 minutes ≈ **1,400–1,500 chars**).
- **English**: **125–135 words/min** (10 minutes ≈ **1,250–1,350 words**).
- **Slide Rhythm**: Because 1-idea-per-slide visual pages flip briskly (~25–45s on visual contrast flips, ~45–60s on core thesis slides), a 10-minute talk comfortably spans **13–20 visual slides**, while an unconstrained comprehensive masterclass can span **25–30+ crisp slides**.
- **Time Checkpoints**: Mark minute targets at the 25%, 50%, 75%, and Finale marks so the speaker can tighten or expand without rushing the closing takeaways.

---

## 2. Humanizing Spoken Copy (Zero AI / Written Clichés)
Write for the ear and for human enjoyment, never like a bureaucratic report:
- **Cut written glue words**: Delete `此外`、`不仅如此`、`值得注意的是`、`综上所述`、`至关重要`、`抓手`、`赋能`.
- **Use verbal punctuation (Patrick Winston)**: Signal section turns conversationally so zoning-out listeners immediately re-attach — e.g., *"刚才那是第一把刀：砍标题。现在上更狠的第二把刀：拆框灭表。"*
- **Vary sentence rhythm**: Follow a vivid 25-word concrete scenario with a punchy 5-word verdict (*"字越少，事越大。"*).
- **Never open with an apology**: Never start with *"准备比较仓促，请多包涵."* Open directly with a relatable hook, a shocking pain metric, or an Empowerment Promise.

---

## 3. Authoring a Dual-Purpose Illustrated Markdown Edition (`.md` = Human-Readable Article + Podium Script)

When a user asks for an accompanying Markdown version that **both serves as a speech script AND reads delightfully as a standalone illustrated document for humans**, never dump a dry bullet outline or raw speaker notes without visuals. Build a **Dual-Purpose Illustrated Markdown Edition** using this platform-agnostic method:

### Step 1: Export Every Slide to Relative High-Res PNGs (`./slides_png/`)
- Convert all `N` slides of the finished presentation into numbered raster images (`./slides_png/slide_01.png` through `./slides_png/slide_NN.png`, ideally `1920×1080`) using whatever export pipeline is available in the environment (desktop presentation app export, LibreOffice/PDF-to-PNG conversion, CLI slide renderer, or headless browser screenshot for HTML/SVG decks).
- Always reference them with **portable relative paths** (`![Slide 01](./slides_png/slide_01.png)`) so the `.md` displays every visual inline in GitHub, VS Code, Obsidian, Typora, or static doc sites with zero external software required.

### Step 2: Write First-Person "Talk-Essay" Prose Beneath Each Slide
- Right under each embedded slide image, write the narrative in **first-person spoken prose** that satisfies two readers at once:
  - **For the human reader**: Reads like an engaging, witty illustrated longform essay (clear logic transitions, vivid examples, self-contained context so every chart and Before/After contrast makes total sense without hearing a live speaker).
  - **For the speaker onstage**: Every paragraph is natural spoken language that can be delivered aloud verbatim without sounding stiff or bookish.

### Step 3: Isolate Physical Stage Choreography in Subtle Blockquotes
- Put physical podium actions, intentional silences, and pointer cues inside dedicated blockquotes above the spoken text:
  `> 🎙️ **讲台动作**：切出这页插画后先闭嘴停顿 2 秒，等台下看清画面笑出声再开口。`
- This keeps the prose clean for silent readers while giving the speaker unmistakable visual anchors during rehearsal or live delivery.

### Step 4: Add a Multi-Duration Slide-Selection Route at the Top
- When the deck is rich in positive/negative examples (e.g., 25–30 slides), place a 4-line **Quick Pacing & Slide-Selection Guide** at the top of the `.md` (for example: *20-Minute Full Deep-Dive Route: Slides 01–28* vs. *10-Minute High-Impact Route: curated 16–18 core slides*), making one package adaptable to multiple time slots.

### Step 5: Sync Back to Native Slide Notes
- Embed a concise version of each slide's spoken narrative directly into the presentation file's native notes layer (e.g., `.pptx` `/slide[N]/notes` or HTML `data-cue` Presenter HUD) so Presenter View and the `.md` companion never diverge.
- Reference exemplar: `assets/examples/illustrated_guide_and_script_example.md`.

---

## 4. Stage Mechanics That Separate Top 1% Speakers
1. **Throw Away the Laser Pointer (Winston / Püschel)**: Turning to aim a red dot gives the audience your back and magnifies hand tremor. Bake high-contrast highlights directly into the visual and keep 90% of eye contact on human faces.
2. **The 2.0-Second Golden Silence (Uri Alon)**: Whenever a new visual appears, **close your mouth for 2 full seconds**. Let the audience's single-threaded brain load the visual first; your next sentence will land with 100% impact.
3. **Podium Cue Card**: For pure memorized delivery without a teleprompter, distill the full script into a **1-page Podium Cue Card** (1 keyword + 1 action + minute checkpoints).
4. **Backup Arsenal (`Slide N+1..`) for Q&A**: Keep the main deck ruthlessly clean and store full parameter tables, certificates, ROC curves, and cost breakdowns in backup slides after the final Takeaways slide, ready to jump to in 1 second when questioned.
