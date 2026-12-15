# iMindMap 10 / Buzan Mindmap Standard — Supermind Books

Distilled from the ground-truth sample: `0191-the-old-man-and-the-sea` mindmap
(`quotes-mindmap <0191-نقشه-ذهنی-پیرمرد-و-دریا>.pdf`, page **3500 × 1465 pt**,
white background, single page). All coordinates/sizes below are in **canvas pt**
for that reference canvas. Every measurement was sampled from the rendered PDF,
so reproduce by keeping the same canvas size, or scale proportionally.

## Canvas & output

| Property | Value |
|---|---|
| Page | 3500 × 1465 pt, landscape, pure white `#ffffff` |
| Aspect | ≈ 2.39 : 1 (very wide) |
| Export | PNG (≥ 2 px per pt, i.e. 7000 × 2930 px) **and** PDF (PIL `save(..., "PDF", resolution=72·scale)` reproduces exact pt page size) |
| Preview | ~1560 px wide JPEG for review |
| Determinism | all procedural randomness (watercolor blobs) seeded from `meta.seed` |

## Drawing order (z-stack, bottom → top)

1. dashed cross-links
2. branch shadows (soft gray, offset ≈ (3.5, 6.5) pt, blur ≈ 2.5 pt)
3. branch ribbons
4. watercolor blobs (sit **above** branches, **below** center image)
5. leaf/label text, badges, cloud callouts
6. center image last — trunks root **behind** it, hidden; they visually emerge from its edge

## Center image

- A **free, organic watercolor illustration** (no frame, no box, no central text).
  The illustration *is* the title/topic symbol.
- Diameter/width ≈ **0.28–0.34 of canvas width**; vertically centered ≈ 0.51 of height.
- All 5 main trunks start inside its footprint (root ≈ 46 pt from canvas center):
  the image covers the roots; trunks emerge from behind its edge.
- For a book mindmap the emblem must **symbolize the book's core tension visually**
  (e.g. 0191 = watercolor boat on sea), not be a plain cover render.

## Main branches (L1 trunks) — 5 branches

| Property | Value |
|---|---|
| Colors (exact sampled palette) | purple `#a463f3`, royal blue `#384ce1`, cyan `#03e6e6`, green `#04ea76`, gold `#e9d603` |
| Trunk weight | ribbon 26 pt at root → 9 pt at tip (green may be thickest: 34 pt) |
| Shape | cubic Hermite S-curve: leaves the center roughly radially, bulges, then lands at the tip **horizontally** (end tangent horizontal, magnitude ≈ 0.30 × chord) |
| Root | at canvas center, hidden behind center image |
| Tip cap | rounded (ellipse cap = ribbon width) |
| Label | branch title in **dark ink `#22222a`**, rotated flush **along the trunk tangent**, clamped ±38° from horizontal, floating **above** the trunk (perpendicular offset ≈ 36 pt), placed at ≈ 70–80 % of path length |
| Badge | numbered circle ① … ⑤ sitting **on the trunk line** between label and fan crotch (≈ 94 % of path length), radius ≈ 15.5 pt |
| Badge style | white fill, **olive-green ring `#9bc45d` + green digit for every branch** (regardless of branch color!), weight 700 digit ≈ 18 pt |

## Children fans (L2 keywords)

- Each L1 has 2–6 children. They attach **along the trunk's last ~25 %** (near the
  tip/crotch), spreading alternately up and down.
- Per-side vertical slots are anchored at the **trunk tip Y** with even rhythm:
  step ≈ `1.35 × text height + 34 pt`, first slot ≈ 44 pt from the trunk line.
- Each child is its own small S-curve (root width ≈ 8.4 pt → 3.2 pt) that ends
  **at the text's inner edge**, then the branch flattens into a
  **straight horizontal terminal underline** extending outward past the text.
- Text: keyword in ink `#2e3138`, weight 400, ≈ 21 pt, sitting **≈ 2.6 pt above**
  the underline line. For an RTL (Persian/Arabic) map:
  - **right-side branches**: text's left edge ≈ 14 pt right of the curve tip,
    underline continues rightward past the text (`anchor="ls"`);
  - **left-side branches**: text's right edge ≈ 14 pt left of the curve tip,
    underline continues leftward past the text (`anchor="rs"`).
  - Text measurement must use the same direction/anchor as drawing.
- Grand-children (L3): same pattern hanging off the L2 leaf tip, thinner
  (≈ 5.4 → 2.1 pt), step ≈ `1.35 × h + 26 pt`, own underlines.

## Word-length rule

Leaf keywords are 1–6 words. In the sample, long phrases exist (up to a full
sentence) — the underline simply extends. Never hyphenate or wrap leaf text;
one line per leaf.

## Cloud callout (speech-bubble quote)

- Scalloped/puffy outline cloud, fill `#d8f6e5` (pale mint), stroke `#42cc82`
  ≈ 3.2 pt, soft gray shadow (offset ≈ (4, 7) pt, blurred).
- Text ink, weight 700, ≈ 27 pt, centered.
- Position: usually a margin or an under-branch pocket, connected to its source
  branch by a **short, slightly curved colored stub** (≈ 9 → 7 pt ribbon in the
  branch color), not a long line.

## Dashed cross-links (associations)

- Dashed line: **dash ≈ 15 pt, gap ≈ 9 pt**, width ≈ 3.4 pt.
- Color = the **source** branch's color. Slightly saggy arc between the two zones.
- No arrowheads.
- Rendered at the very bottom of the z-stack.

## Watercolor texture

- Soft translucent blobs (a handful of overlapping ellipses, alpha ≈ 150–170,
  blurred ≈ 1.6 pt) placed inside/near top of branch areas and under the center
  image — no hard edges, single hue per blob (e.g. boat-blue `#6fa8dc`).

## Typography & Persian specifics

- Supermind house font **Parastoo (variable)**: label weight **700**, leaf **400**,
  cloud **700**. Sizes for the 1465-pt-tall canvas: label 40 pt, leaf 21 pt,
  cloud 27 pt, badge digit 18 pt.
- **Pillow must have libraqm** (`PIL.features.check("raqm")`): render raw
  Unicode Persian with `direction="rtl", language="fa"`.
  - ⚠️ **Never** feed `arabic_reshaper`'s presentation-form output to Parastoo —
    its cmap lacks the FB/FE presentation blocks → tofu. Reshaper+bidi is only
    a raqm-less fallback, and then a presentation-form-capable font is required.
- ⚠️ **Word bidi trap**: Persian numeric ranges (`X تا Y`) display reversed in
  Word/DOCX — avoid such patterns in any doc text; in images, draw numbers as
  separate tokens or use badge digits.

## Layout discipline (Buzan)

- 5 branches, one per major theme; radial balance left/right of the center;
  keywords single-line; text always horizontal **at the terminal underline**,
  main labels tangent-rotated along trunks; numbers only in badges; organic
  curves everywhere — no straight rulers, no boxes.

## Common failure modes seen during development

| Symptom | Cause |
|---|---|
| everything renders at half position, squashed | geometry drawn in pt into the px canvas — convert coordinates ×`scale` at renderer entry points |
| all branch colors black | passing an already-converted RGB tuple back through `hex2rgb` — guard with `isinstance(col, (tuple, list))` |
| Persian tofu | reshaped presentation forms + font without FB/FE cmap — use raqm (`direction="rtl"`) |
| rotated label upside-down / flat trunks tilted | tangent angle not normalized to (−180,180] before clamping |
| rotated label steeper than clamp | the +180 flip pushed the normalized angle out of clamp range — `angd = (angd + 180) % 360 - 180` **after** the flip |
| label sits ON the trunk | perpendicular offset too small (< half text height); use ≈ 36 pt |
| children texts collide | per-child accumulated offsets measured from *variable* attach points — slot per side absolutely from the trunk tip Y |
| tails cross texts | RTL anchor semantics: PIL anchors are geometric — for RTL left-branches use `anchor="rs"` at the tip |
| trunk tips swallowed by emblem | center image width too large for left-branch tips; keep emblem ≤ 0.28·W or move tips out |
