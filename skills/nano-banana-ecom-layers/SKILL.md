---
name: nano-banana-ecom-layers
description: >-
  Turns one product into a full, consistent e-commerce image set with Nano Banana 3 (through EvoLink):
  a hero photo, the hero split into editable layers (background with hidden areas filled, transparent
  product, transparent props), the product placed into new backgrounds with real shadows, product variants
  edited on the same photo (lid on, other colours), lifestyle scenes, a white-studio main image, then
  12 detail pages and 10 ad variants (3:4 / 1:1 / 9:16 × backgrounds × headlines × offers) with live,
  editable copy and prices. Use when the user asks for product detail pages, a 详情页 set, ad / 投流
  variants, marketplace main images, "split my product photo into layers", or "one product image, a whole
  store set". Not for parallax websites (nano-banana-parallax) or animated characters (nano-banana-live2d).
homepage: https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library
license: Apache-2.0
metadata:
  author: cheercheung
  version: "1.0.0"
  model: gemini-nano-banana-3 via EvoLink
---

# Nano Banana E-commerce Layers

Input: one product (a photo, or a description). Output: `out/pages/` 12 detail pages (3:4, 1500x2000),
`out/ads/` 10 ad variants, `out/overview.png`, plus the source layers. The example set
([examples/yuguang-candle-zh](examples/yuguang-candle-zh/)) cost **$1.15 for 20 Nano Banana 3 calls**.

- **Division of labour.** Nano Banana 3 makes every *picture*: the hero, the layers, every background
  swap, every variant, every scene. HTML templates only set *type*: headline, prices, buttons, badges.
  Because copy is never baked into the image, changing a headline or a price is a re-render, not a
  re-generation.
- **The one rule that keeps a set from looking fake: never paste a cut-out product onto a background in
  code.** A transparent layer carries no contact shadow and no light from the scene, and a drawn ellipse
  shadow always reads as "composited". Every full picture on a page is a whole photo from Nano Banana 3.
  Use the transparent layers to *show* the split, and as references when asking Nano Banana 3 to place the
  product somewhere new.

## Setup

```bash
cd <skill-root>/scripts && npm install && npx playwright install chromium   # or CHROME=chrome to use local Chrome
```

- EvoLink key in `EVOLINK_API_KEY`; copy `.env.example` to a `.env` outside the repo. `nb3.py` uses only
  the Python standard library and `curl`.
- One working folder per product; run everything inside it.

## Workflow

### 1. Decide the look before generating anything
Write down, in one line each: product and material, palette (2 to 3 colours plus one accent), surface and
backdrop, light (one key light, one direction), season or occasion, and the audience's language. Premium
reads as: one light direction kept across every image, real materials (stone, linen, glass, brass),
negative space for type, and one accent colour used sparingly. Pick a product whose material can carry
that (glass, ceramics, metal, fabric); keep the product consistent before anything else.

### 2. Write `jobs.json` and generate in stages
Copy [examples/yuguang-candle-zh/jobs.json](examples/yuguang-candle-zh/jobs.json) and rewrite the prompts
for your product with the templates in [references/prompts.md](references/prompts.md). Stages:

| Stage | Jobs | Refs |
| --- | --- | --- |
| 1 | hero photo (3:4, opaque, upper 45% empty for a headline) | product photo, if the user has one |
| 2 | split the hero: background (objects removed, holes filled), product (transparent), props (transparent); 2 to 3 empty backgrounds in the same light; a still life of ingredients or materials | hero |
| 3 | product variants as transparent layers (lid on, colourways, a set of three); macro detail; lifestyle scenes; gift box | product layer + hero |
| 4 | **place** the product layer into each empty background (NB3 adds the contact shadow and relights); the hero edited into its variant (same framing, only the product changes) | background + product layer / hero + variant layer |
| 5 | white-studio main image; a photo with empty space for the spec table | the variant photo |

```bash
python3 <skill-root>/scripts/nb3.py --env .env jobs.json          # re-running skips files that exist
python3 <skill-root>/scripts/nb3.py cost                           # calls and $ from evolink-tasks.jsonl
```

**Look at every image before the next stage** (label text, product shape, light direction, nothing
floating). Re-generate a bad one by deleting its file and re-running with its id: `nb3.py jobs.json <id>`.

### 3. Write `kit.json`, build and render
Copy [examples/yuguang-candle-zh/kit.json](examples/yuguang-candle-zh/kit.json); fields are in
[references/kit.md](references/kit.md). Map each page to a whole photo, write the copy, the prices, the
headline set and the ad matrix.

```bash
python3 <skill-root>/scripts/build_set.py kit.json
node <skill-root>/scripts/render.mjs out
```

### 4. Check and hand off
- Open `out/overview.png`, then every page at full size: text never sits on the product, no two lines of
  copy overlap, the price is legible on light backgrounds, every variant reads as different at thumbnail size.
- Hand off: `out/pages/`, `out/ads/`, `out/overview.png`, the layers (`layers/`), the cost line, and which
  values are placeholders (specs, prices, offers) that must be replaced before going live.

## Rules
- Every page picture is a whole Nano Banana 3 photo; transparent layers are never composited onto a
  background in code.
- Variants of the hero (lid on, flame out, another colour) are **edits of the hero photo** with the variant
  layer as a second reference, so the framing, light and shadows stay identical and the two can be
  cross-faded or shown side by side.
- One light direction for the whole set; say it in every prompt.
- Copy, prices and badges are never generated into the image. Product labels are the only text Nano Banana 3
  draws; keep them short (a brand word and one line).
- Mark fictional brands, sample prices and sample specs as such on the spec page.

## Known limits
- Nano Banana 3 does not follow placement ratios exactly (asked for 30% of the frame width, got 25% to 36%).
  Check sizes before building matched cuts or a video on top of them.
- Small labels on secondary objects (the candles inside a gift box) may not match the main label letter for letter.
- The background layer from the split has the product's shadow removed by design, so stacking the layers back
  does not look like the hero. Show the hero photo whenever the full picture is on screen.
