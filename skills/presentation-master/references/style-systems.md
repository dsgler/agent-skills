# Style Systems & Visual Design Tokens

Choose one cohesive visual system per deck. Never mix templates, never add decorative title underlines, and never put rounded cards with colored left-border stripes.

---

## System 1: Zen Keynote Morph (`V1`)
- **Best for**: Competition finals, dark auditoriums, TED/Apple-style talks, inspiring group shares.
- **Canvas**: Pure Pitch Obsidian `#0A0A0A` (seamless with dark stages/projectors).
- **Primary Ink**: `#FAFAFA` (titles `40–52pt` Bold `Microsoft YaHei UI` / `PingFang SC`).
- **Secondary Ink**: `#71717A` / `#A1A1AA` (quiet metadata only).
- **Single Spotlight Accent**: Warm Vermilion `#FF5A36` (alternative accents: Electric Cobalt `#3B82F6` or Emerald `#10B981` — pick ONLY ONE per deck).
- **Word Ceiling**: ≤ 8 words per slide (speaker is the narrator).
- **Morph Choreography (`officecli`)**:
  - Apply `transition=morph-1200` on slides 2 through N.
  - Pair 2–3 subtle persistent actors (`!!scene-dot`, `!!scene-rule`, `!!scene-glow`) with ≥ 5cm displacement across adjacent slides.
  - Place `!!scene-rule` along the bottom stage edge (`y=17.95cm`), never directly beneath a title where it mimics a generic underline.

---

## System 2: Academic Oral Assertion-Evidence (`V2`)
- **Best for**: Bright seminar rooms, CVPR / NeurIPS / CHI Oral, thesis defenses, rigorous lab reviews.
- **Canvas**: Pure High-Contrast White `#FFFFFF`.
- **Primary Ink**: Deep Slate `#0F172A` (full-sentence assertion headline `24–26pt` Bold at top-left).
- **Secondary Ink**: `#64748B` (muted labels and baseline data).
- **Single Data Accent**: Vivid Crimson `#E11D48` (alternative: Deep Royal Blue `#1D4ED8`).
- **Layout Anatomy**:
  - Top kicker (`13pt` Bold accent, no background pill).
  - Top-left **full-sentence assertion** (≤ 2 lines, states the exact conclusion, never a generic noun like `Results`).
  - Bottom **75% visual stage** containing 1 uncluttered seamless `#FFFFFF` diagram or photograph, zero bullets, zero tables.

---

## System 3: Swiss Editorial Cinema (`V3` — `frontend-slides`)
- **Best for**: Browser-based full-screen delivery, design-forward technical talks, live copy editing (`E` key).
- **Canvas**: Warm Archival Paper `#F6F3EC` (paired with Pitch Black `#0A0A0A` Act-Breaker slides on Cover, Climax, and Finale for editorial rhythm).
- **Primary Ink**: Obsidian `#111111` (Paper) / `#FAFAFA` (Dark).
- **Single Accent**: International Vermilion `#D9381E`.
- **Seamless Paper Trick**: Apply `mix-blend-mode: multiply` to pure-white `#FFFFFF` diagrams placed on `#F6F3EC` paper so white pixels turn 100% transparent with zero rectangular box edges.
- **Viewport Contract**: `height: 100dvh; overflow: hidden; scroll-snap-type: y mandatory;` — never allow vertical scrollbars inside a slide.

---

## System 4: Beyond-PPT Interactive Web Canvas (`V4`)
- **Best for**: Live teaching, workshops, Bret Victor-style "Live Demo as Argument" talks.
- **Canvas**: Deep Carbon `#08090C`, Ink `#F8FAFC`, Accent `#FF5A36`.
- **Signature Web-Only Mechanics**:
  1. **Timed Cognitive Challenge**: Flash a cluttered specimen for 3.0s then black out the screen so the audience feels overload firsthand.
  2. **Multi-Stage Live Surgery (`1`–`4` keys)**: Morph raw data live onstage from cluttered slide → stripped numbers → animated bars → single highlighted conclusion.
  3. **Live Silence Pulse**: Run a real 2.0-second visual breathing bar onstage while staying silent.
  4. **Secret Presenter HUD (`P` key)**: Toggle a live countdown timer and spoken cue strip without cluttering the audience view.

---

## Universal Anti-Slop Checklist
Before shipping any slide in any system, confirm:
- [ ] Zero container boxes wrapped around text or bullet lists.
- [ ] Zero decorative horizontal bars directly beneath slide titles.
- [ ] Zero live numerical tables (tables belong in Backup Slides after the finale).
- [ ] Zero repeated corner logos, date footers, or progress banners eating screen real estate.
- [ ] **Zero unrequested corner page numbers (`01 / 20`) or bottom footnotes/annotations**: Default to a completely clean, bare canvas (simpler is always better). Even for academic reports that might need paper/dataset citations or other footnotes, **ask the user first** before placing any corner text.
- [ ] Every chart has zero outer borders, zero heavy gridlines, zero separate legend boxes, and horizontal-only labels.
