# Multi-Format Slide & Companion Production Workflows

Only enter a format workflow **after Phase 0 alignment confirms which deliverable(s) the user actually wants** (never auto-assume `.html` over `.pptx` or vice versa). All formats share the same 1-slide-1-idea blueprint, anti-AI-slop rules, and rendered visual QA gate.

---

## Format A: Light-Theme Editorial / Academic `.pptx` (`officecli` Clean-Slate Batch)
Best for bright classrooms, seminars, academic Orals, and illustrated masterclasses with rich Before/After comparisons.

1. Start from `assets/templates/v5_light_editorial_masterclass_builder.py` (warm gallery ivory `#F8F7F3` with illustrations + Before/After plates) or `assets/templates/v2_academic_oral_assertion_builder.py` (crisp academic light `#FAFBFD`).
2. Render high-DPI `2× Retina` visual plates matching the exact background hex and exact placement aspect ratio (`width / height`, e.g., `2560×1280` placed in a `28.4cm × 14.2cm` `2:1` slot = `0.0%` distortion).
3. Embed spoken notes on every slide (`/slide[N]` `--type notes`).
4. Build via the reliable **clean-slate `batch` + `close` idiom** (`officecli close` → delete old file → `officecli create` → `officecli batch --input cmds.json` → `officecli close`) so changes flush atomically to disk in `< 2s` with zero lingering file locks.
5. Run automated QA (`python scripts/qa_pptx.py output.pptx` → must report `0 errors, 0 issues`) **plus** export slides to PNGs for visual inspection.

---

## Format B: Dark-Stage Zen Keynote Morph `.pptx` (`officecli` + `morph-1200`)
Best for competition pitches (互联网+ / 挑战杯 / Demo Day), product launches, and dramatic auditorium talks requiring native `.pptx` handoff.

1. Start from `assets/templates/v4_startup_pitch_zen_morph_builder.py`.
2. Use deep obsidian `#090C12` canvas, 1 giant hero metric or 1 borderless 2×2 quadrant / curve visual per slide, and shared `!!actor_name` shapes across consecutive slides with `transition=morph-1200`.
3. Flush via `batch` + `close`, pass `scripts/qa_pptx.py` (`0 errors, 0 issues`), and visually inspect exported PNGs.

---

## Format C: Standalone Editorial Cinema `.html` (`frontend-slides` Architecture)
Best when the user wants a zero-dependency browser presentation with magazine typography, smooth CSS transitions, and live inline text editing.

1. Start from `assets/templates/v3_frontend_slides_cinema_template.html`.
2. Lock every `<section class="slide">` to `100dvh` (`overflow: hidden`) so scrollbars never appear at any 16:9 resolution.
3. Keep assets self-contained or linked via clean relative paths; press **`E`** in the browser anytime to edit copy inline.
4. Capture `1920×1080` headless browser screenshots across representative slides to verify zero clipping or overflow.

---

## Format D: Beyond-PPT Interactive Web Canvas `.html`
Best for live teaching, workshops, and tech demos where live audience experiments outperform static slides.

1. Start from `assets/templates/v1_interactive_web_flagship_template.html`.
2. Customize interactive onstage widgets to the topic (e.g., timed 3.0-second cognitive glance challenge, `1→4` interactive chart decluttering stepper, interactive Before/After toggle, 2.0-second silence breathing ring).
3. Populate `data-time` and `data-cue` on each `<section>` so pressing **`P`** toggles the live countdown + speaker teleprompter HUD.

---

## Format E: Code-Driven Vector PDF / Developer Decks (When Requested)
- **Typst + Touying**: Ideal LaTeX Beamer replacement for equation-heavy theoretical talks needing vector PDF output and clean Git diffs.
- **Slidev / Marp**: Ideal for live code-diff walkthroughs (`Shiki` Magic Move) or rapid Markdown-driven developer updates.

---

## Format F: Dual-Purpose Illustrated Markdown Companion (`.md` + `./slides_png/`)
Produce alongside any slide format above whenever the user wants a **readable + speakable图文并茂 `.md` edition**:
1. Export all `N` finished slides to `./slides_png/slide_01.png` .. `./slides_png/slide_NN.png` (`1920×1080`) using any available slide-to-image exporter in the environment.
2. Author `<Deck_Name>_Illustrated_Guide.md` following `assets/examples/illustrated_guide_and_script_example.md`:
   - Optional top **Slide-Selection Route** (full deep dive vs. compact 10-min route);
   - Each slide image embedded via relative link `![Slide XX](./slides_png/slide_XX.png)`;
   - Optional `> 🎙️` blockquote for physical stage/pause choreography;
   - Natural, de-AI-ified first-person spoken narrative directly underneath, equally enjoyable to read silently or speak aloud onstage.
