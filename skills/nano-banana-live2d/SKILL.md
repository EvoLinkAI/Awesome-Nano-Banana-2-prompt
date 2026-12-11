---
name: nano-banana-live2d
description: >-
  Turns one character image or a one-line idea into a Live2D-style interactive
  web character: Nano Banana 3 (through EvoLink) splits the character into
  pixel-registered transparent part layers, scripts calibrate and audit them,
  and everything ships as one self-contained HTML file (zero-dependency WebGL,
  mouse follow, blinking, lip movement, per-part hair physics and wind, 8
  expressions, 5 motions, a rig-viewer UI with live parameter sliders and a
  part-layer checklist, layer breakdown and mesh views, Chinese / English /
  Japanese UI). Use when the user
  asks to make a Live2D model, animate a character illustration, turn a picture
  into Live2D, build a VTuber-style web avatar, or "nano banana live2d". Not for
  official Cubism .moc3 projects, and not for parallax websites (use
  nano-banana-parallax).
homepage: https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library
license: Apache-2.0
metadata:
  author: cheercheung
  version: "1.1.0"
  model: gemini-nano-banana-3 via EvoLink
---

# Nano Banana Live2D

Input: one image or one sentence. Output: `dist/index.html`, a 0.3 to 0.8 MB single file that opens
straight in a browser: a character that follows the mouse, blinks, talks and sways its hair.

The page is a dark **rig viewer**: expressions and motions on the left, a toolbar on top (follow, blink,
breathing, physics, mesh, layer breakdown, background, view reset), live parameter sliders and a part-layer
checklist on the right, an FPS badge. This is the default layout; `build --ui classic` keeps the old one.

- **Not Live2D Cubism.** No `.moc3`, no Cubism SDK. Call the result "Live2D-style"; the page footer already
  says it is not affiliated with Live2D Inc.
- **Division of labour.** Nano Banana 3 *draws*: every part, the hidden areas behind other parts, the
  closed-eye and open-mouth states. Scripts *measure and assemble*: silhouette clipping, registration checks,
  landmark calibration and packaging, so positions are deterministic and reproducible.
- Measured results, failure cases and their fixes: [references/evals.md](references/evals.md).

## Setup

```bash
cd <skill-root>/scripts && npm install          # sharp + playwright
npx playwright install chromium                  # browser QA, once
```

- EvoLink key: `EVOLINK_API_KEY`, passed with `node --env-file=<.env> ...`; see `.env.example`
- `ffmpeg` is needed only for the demo video
- Below, `P=<skill-root>/scripts/live2d_pipeline.mjs` and `Q=<skill-root>/scripts/qa_capture.mjs`. Use one
  working folder per character and run the commands inside it.

## Cost and time (2K, 3:4, measured)

| Tier | Calls | Billed | Layer generation (4 in parallel) |
| --- | --- | --- | --- |
| standard (default) | master 1 + cutout 1 + 10 parts + 0 to 1 extras = 12 to 13 | $0.72 to $0.79 | about 100 s |
| lite | master 1 + cutout 1 + 7 parts = 9 | about $0.49 | about 55 s |
| uploaded image | plus 1 normalize pass | +$0.06 | +35 s |

Each call is $0.05 to $0.076 and 24 to 56 s. `layers` stops at `--budget` (use 1.2 per character). Check
the ledger `evolink-tasks.jsonl` before re-generating anything.

## Workflow

### 0. Pick a tier
- **standard** (default): closed eyes, brows and an open mouth, so the character can talk
- **lite**: looks around and blinks only; there is no open-mouth layer, so the page hides Talk mode
- Twin tails, long locks, headwear, headphones, hats or tails that should sway on their own: add `extras`
  to the profile (step 2)

### 1. Get `master.png` (1752x2336)
- **From an idea**: write an English master prompt from the user's idea (any language) using the master
  template in [references/layer-prompts.md](references/layer-prompts.md), then
  `node --env-file=.env $P generate --out master.png --background opaque --prompt "..."`
- **From an image**: `node $P prepare --input <image> --out input/prepared.png`. If it reports
  `flatBackground: false`, or the character is not front-facing, a hand covers the face, or it holds
  something, run the normalize template: `generate --ref input/prepared.png --out master.png ...`.
  A front-facing image on a flat background can be used as the master directly.
- **Look at the master before going on**: front-facing, both eyes open and not covered by bangs, no hands
  near the face, flat background. If not, generate it again; do not split a flawed master.

### 2. Write `profile.json`
Fill it in after looking at the master; fields are documented in
[layer-prompts.md](references/layer-prompts.md#profilejson).
- `name` / `intro`: Chinese, English and Japanese, for the page card and title
- `faceBox`: `{cx, cy, w}` normalized to the master, framing the whole head (hair top, headwear, chin),
  usually `w` 0.45 to 0.55. **Required**: the 7 face layers are generated on this zoomed crop and pasted
  back. On a full canvas, Nano Banana 3 tends to enlarge a small bald head and the layer no longer lines up.
- `extras`: one entry per part that sways on its own (`role`: `hair_tail` / `accessory_head` /
  `accessory_body`; `z`: `behind_back_hair` / `behind_body` / `above_body` / `above_front_hair`)
- `baseline`: skin and jawline notes that keep the face layer from drifting in colour
- For a very detailed rig (separate arms, side locks, ahoge, ribbon knot and tails), follow
  [Fine split](references/layer-prompts.md#fine-split-17-parts): about 9 more calls

### 3. Plan and generate the layers
```bash
node $P plan --profile profile.json --out plan.json           # writes reports/face-crop-preview.jpg: check the red box covers the head
node --env-file=.env $P layers --plan plan.json --concurrency 4 --budget 1.2
```

### 4. Post-process, audit, contact sheets
```bash
node $P clean --plan plan.json && node $P lock --plan plan.json
node $P calibrate --plan plan.json --profile profile.json
node $P audit --dir . ; node $P sheet --plan plan.json
```
- Do not continue past a **FATAL**. Use the "failure → fix" table in [references/qa.md](references/qa.md);
  usually only that one layer is redone: move the bad file to `layers/rejected/`, run
  `layers --only <id> --force`, then rerun from `clean`.
- Judge every **WARN** by eye and mention it in the hand-off.
- Always look at `sheets/layers-breakdown.jpg` and `sheets/recomposite-vs-master.jpg` (a normal
  re-composite difference is 1 to 2.5 out of 255).

### 5. Build and browser QA
```bash
node $P build --dir .                                          # -> dist/index.html (add --height 2336 for full detail, --ui classic for the old UI)
node $Q --html dist/index.html --out qa --video                # screenshot matrix + qa.json + demo video
```
Look at every one of `qa/R2-turn-matrix.jpg`, `R3-gaze.jpg`, `R4-eyes-mouth.jpg`, `R4b-expressions.jpg`,
`R5-layers-exploded.png`, `R6-languages.jpg`, `R7-mobile-ja.png`. `qa.json` must show no errors. What to
look for: [qa.md](references/qa.md#browser-qa).

### 6. Hand-off
- `dist/index.html`: one file, no network requests, opens by double-click or from any static host
- A short note: tier, number of calls and cost (`node $P cost --ledger evolink-tasks.jsonl`), audit result,
  remaining WARNs, known limits
- For promo or tutorial material: `qa/demo-1080p.mp4`, `R5-layers-exploded.png`,
  `sheets/layers-breakdown.jpg`, `sheets/recomposite-vs-master.jpg`

## Rules
- Every layer is generated with the master as reference, at the master's size. Never hand-edit files in
  `layers/raw/`; fix by re-generating or by changing a deterministic script.
- Colour lock (`lock --color-lock`) is off by default: in testing it printed ghosts of upper-layer edges
  onto lower layers.
- An extra's `removeHint` is added to part layers only, never to the cutout or the edit layers (otherwise
  the accessory disappears from the silhouette).
- Runtime changes are documented in [references/runtime.md](references/runtime.md). New UI text needs all
  three languages.
- Never call the result "official Live2D" or "a Cubism model"; say "Live2D-style web character" and
  "split into layers by Nano Banana 3".

## Known limits
- Nano Banana 3 does not follow framing ratios well (asked for a face one third of the width, got 22 to 30%).
  The runtime frames a bust-up shot on phones anyway.
- When the master has half-closed eyes, the top of the iris can come out flat (audit A4 WARN); it only
  shows when the character looks fully down.
- An accessory layer sits on top of the hair, so strands that hang in front of it in the master get covered
  (the headphones test). A full fix would split the accessory into a front and a back layer.
- The head turns about ±20 degrees in 2.5D; no profile views, body turns or arm motion.
