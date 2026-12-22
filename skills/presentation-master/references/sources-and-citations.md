# Primary Sources & Citations

This skill synthesizes **42 international classics**, **Chinese multi-domain benchmarks**, an **open-source `skills.sh` ecosystem survey**, and a **forensic teardown of 3 real AI-generated `.pptx` decks (43 slides / 141 issues)**.

---

## 1. Academic & Technical Presentation Classics
- **Patrick Winston (MIT)** — *How to Speak* (`01_resources/downloaded_materials/Patrick_Winston_MIT_How_to_Speak_Official_Transcript.pdf`)
- **Simon Peyton Jones (Microsoft Research)** — *How to Give a Great Research Talk* (`Simon_Peyton_Jones_Great_Research_Talk_Slides.pptx`, `1993_Paper_Giving_a_Talk.pdf`)
- **Markus Püschel (ETH Zurich)** — *How to Give a Strong Technical Presentation* (`Markus_Pueschel_ETH_Zurich_Guide_to_Technical_Presentations.pdf`)
- **Uri Alon (Weizmann Institute)** — *How to Give a Good Talk* (*Molecular Cell*, 2009 PDF)
- **Michael Alley (Penn State)** — *The Assertion-Evidence Approach* (`assets/templates/Michael_Alley_Assertion_Evidence_16x9_Template.pptx`)
- **Jean-luc Doumont** — *Trees, Maps, and Theorems* (7 Principiae PDFs)
- **Kevin Hale (Y Combinator)** — *How to Design a Better Pitch Deck* (`Kevin_Hale_YC_How_to_Design_a_Better_Pitch_Deck.pdf`)
- **Nancy Duarte** (*Sparkline*), **Steve Jobs (2007 Keynote)**, **UQ 3MT Guide**

## 2. Chinese Keynotes & Multi-Domain Benchmarks (`01_resources/chinese_and_multidomain/`)
- **`CHINESE_TECH_KEYNOTES_AND_DATA_STORYTELLING.md`**: 雷军小米发布会（极简大字/心智锚点/真诚示弱）、罗永浩锤子发布会（生活化类比/像素强迫症）、柴静《穹顶之下》（个人情感引信 + 因果数据叙事）。
- **`COMPETITION_AND_STARTUP_PITCH_PLAYBOOK.md`**: 中国国际大学生创新大赛（互联网+）& 挑战杯国金 10 页路演铁律、投资人/学术专家/企业高管三方视角、“去学生气、去证书墙”。
- **`CIVIC_IDEOLOGICAL_STORYTELLING_GUIDE.md`**: 高校课程思政《我的专业我的国》告别假大空三大叙事策略 + 软件工程真实切口（12306 春运并发、天问一号零容错、openEuler/鸿蒙生态）。

## 3. Forensic AI-PPT Anti-Example Corpus (`01_resources/ai_anti_examples/`)
- **Deck A** (`deck_a_3dgs_ai_19slides.pptx`, 19 slides, **39** `officecli` issues): Card-box + bottom pill addiction, `134 FPS` breakout overflow, 7-column table + "怎样读这张表" sidebar, 0 real 3DGS renders.
- **Deck B** (`deck_b_3dgs_doubao_14slides.pptx`, 14 slides, **65** `officecli` issues + 71 schema errors): `(待填写)` placeholders, `豆包 AI 生成` watermark, equation line overlap, arrow slicing text.
- **Deck C** (`deck_c_civic_se_doubao_10slides.pptx`, 10 slides, **37** `officecli` issues incl. **587%** stretched Picture 15): `〔姓名〕` placeholder, beige icon-card grids + hollow red slogan bars, raw `92190` Excel bar chart.
- Full report: `02_synthesis/AI_PPT_ANTI_PATTERNS_TEARDOWN.md`.

## 4. Open-Source Slide Skills Ecosystem Survey (`skills.sh`)
Archived in `01_resources/ppt_skills_and_tools/SKILLS_SH_ECOSYSTEM_SURVEY.md` (retrieved via `npx skills find`):
- Top ecosystem skills synthesized: `anthropics/skills@pptx` (281.2K), `nextlevelbuilder/ui-ux-pro-max-skill@slides` (69.2K), `jimliu/baoyu-skills@baoyu-slide-deck` (32.8K), `lewislulu/html-ppt-skill@html-ppt` (22.6K), `yuan1z0825/nature-skills@nature-paper2ppt` (19.4K), `wshobson/agents@data-storytelling` (19.2K), `antfu/skills@slidev` (13.8K), `wondelai/skills@made-to-stick` (7.6K), `anthropics/financial-services@pitch-deck` (3.0K), `iofficeai/officecli@morph-ppt` (386), plus `zarazhangrui/frontend-slides`.
