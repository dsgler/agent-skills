# AI-Generated PPT Anti-Patterns ("一眼 AI" 排雷清单)

Derived from forensic teardown of 3 real AI-generated `.pptx` decks (**43 slides total, 141 automated layout defects + 587% image distortion**). Before delivering ANY deck, verify ZERO occurrences of these 8 dead giveaways.

## The 8 Deadly Sins of AI / Template PPTs

1. **Card-Box & Bottom-Pill Addiction**
   - *Symptom*: Wrapping paragraphs inside `1px` gray/blue/beige rounded cards on every slide, topped off by a full-width dark summary pill bar (`结论：...` / `判断：...`).
   - *Fix*: Use open canvas, subtle hairline dividers (`1px`), and `>= 40%` whitespace to group ideas.
2. **Zero Visual QA Collisions & Stretching**
   - *Symptom*: Giant numbers overlapping units (`134 FPS`), text bursting card edges (`0.14 F...`), equations colliding (`Σ = R S S^T R^T`), arrows slicing through labels, or 1:1 images stretched to 6.87:1 (`587% off`).
   - *Fix*: Pass automated layout checks (`0 issues`) **and** export finished slides to raster PNGs (using whatever presentation exporter, PDF-to-image tool, CLI screenshotter, or headless browser is available) to visually inspect contact grids + key slides before delivery.
3. **25–30% Structural Waste (`目录` + `01–04` + `谢谢聆听`)**
   - *Symptom*: Wasting Slide 2 on `目录 CONTENTS`, 20% on giant faded section-number dividers, and the final slide on `THANK YOU`.
   - *Fix*: Open directly with the hook/tension; end permanently on 3 crisp takeaways + Q&A prompt.
4. **Zero Real Domain Visuals**
   - *Symptom*: 19 slides on SIGGRAPH *3D Gaussian Splatting* with zero rendered visuals—only crude oval primitives and text boxes.
   - *Fix*: Show intuition diagrams, real renders, or clean architecture before formulas.
5. **Self-Defeating Table + "How to Read This Table" Sidebar**
   - *Symptom*: Dumping a 7-column dense table alongside a text box explaining how to read the table.
   - *Fix*: Replace live-slide tables with a single-focus highlighted bar chart or Pareto scatter (`134 FPS = 2,200×`). Keep full tables in backup slides (`Slide N+1..`).
6. **Raw Uncleaned Excel/Python Charts**
   - *Symptom*: `0..100000` dense gridlines, `92190` (亿元) raw numbers instead of `9.2 万亿`, uniform color bars with zero highlight focus.
   - *Fix*: Apply the `1 → 4` visual surgery: strip gridlines → remove frames → humanize units → mute baselines to gray & highlight one hero color.
7. **Slogan Soup Without Human Story (Civic / Public Talks)**
   - *Symptom*: 2×2 or 1×4 beige cards with generic red icons + hollow red slogan bars.
   - *Fix*: Anchor in one concrete real incident or engineering discipline (`12306` concurrency lock, `Tianwen-1` zero-defect landing software), acknowledge real gaps honestly, and land on concrete personal action.
8. **Unfilled Placeholders, Watermarks, Noisy Covers, Baked-In Image Text & Unrequested Corner Clutter**
   - *Symptom*: Leaving `(待填写)`, `〔姓名〕`, visible cover seams, AI tool watermarks, baking text into raster illustrations ("图内烤字"), or reflexively stamping page numbers (`01/20`), footers, and bottom annotations into slide corners when the user never asked for them.
   - *Fix*: Keep generated illustrations strictly text-free, keep slide corners completely clean by default (ask the user first before adding citations, footnotes, or page numbers even in academic talks), and verify every image and rendered slide PNG before delivery.
