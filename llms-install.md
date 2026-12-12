# Nano Banana 3 Agent Skills: Installation Guide

You are an AI agent. Follow these steps to install a skill from this repository.

## Step 1: Pick the skill

| Skill | Use it when the user asks for |
|-------|-------------------------------|
| `nano-banana-parallax` | a parallax website, scroll-driven 2.5D microsite, scrollytelling page, or layered visual story |
| `nano-banana-live2d` | a Live2D-style model, an animated version of a character illustration, a VTuber-style web avatar, or a moving character from a one-line idea |
| `nano-banana-25d-poster` | a 2.5D poster, a parallax video from one image, "split this image into layers and animate it", or a 3D text poster with the headline behind the subject |
| `nano-banana-ecom-layers` | product detail pages, a 详情页 set, ad / 投流 variants, marketplace main images, "split my product photo into layers", or a whole store image set from one product |
| `nano-banana-relighting` | relighting a scene, switching the lights in a photo on and off one by one, a light orb moving through a picture, or an interactive lighting demo |

The steps below use `nano-banana-parallax`; for another skill, replace the name everywhere. For `nano-banana-25d-poster`, replace Step 3 with checking that `uv` and `ffmpeg` are installed (its Python scripts fetch their own dependencies through `uv run`; the text poster also needs Node 18+). For `nano-banana-ecom-layers`, Step 3 needs Python 3 and `curl` for generation (`nb3.py` uses only the standard library), plus Node 20+ for rendering: run `npm install` and `npx playwright install chromium` in its `scripts` folder, or set `CHROME=chrome` to render with the local Chrome. For `nano-banana-relighting`, check `uv`, Node 18+ and `ffmpeg`, then run `npm install && npx playwright install chromium` in its `scripts/` folder.

To install every skill at once: `npx skills add EvoLinkAI/Awesome-Nano-Banana-3-prompt-library --skill '*' -g -y`

## Step 2: Install

Preferred (works for most agents):

```bash
npx skills add EvoLinkAI/Awesome-Nano-Banana-3-prompt-library --skill nano-banana-parallax
```

If that is unavailable, copy the folder into your skills directory:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library.git /tmp/nb3-skills
git -C /tmp/nb3-skills sparse-checkout set skills
cp -R /tmp/nb3-skills/skills/nano-banana-parallax {SKILLS_DIR}/
```

Replace `{SKILLS_DIR}` with your skills directory:

| Agent | SKILLS_DIR |
|-------|-----------|
| Claude Code | `~/.claude/skills` (or the project's `.claude/skills`) |
| Codex | `~/.agents/skills` |
| Cursor | `~/.cursor/skills` (or the project's `.cursor/skills`) |
| OpenCode | `~/.opencode/skills` |
| Other | ask the user where to install |

## Step 3: Install script dependencies

Requires Node.js 22 or newer and `curl`.

```bash
cd {SKILLS_DIR}/nano-banana-parallax/scripts
npm install
npx playwright install chromium
```

## Step 4: Set the API key (or use EvoLink MCP)

Check whether a key is already available:

```bash
[ -n "$EVOLINK_API_KEY" ] && echo "EVOLINK_API_KEY is set" || echo "EVOLINK_API_KEY is missing"
```

If it is missing, ask the user for their EvoLink API key. They can create one at https://evolink.ai/signup?utm_source=github&utm_medium=llms-install&utm_campaign=awesome-nano-banana-3-prompt-library . Then either set it for the session:

```bash
export EVOLINK_API_KEY=their_key_here
```

or ask the user to copy `{SKILLS_DIR}/nano-banana-parallax/.env.example` to a `.env` file outside the repository and run the scripts with `node --env-file=<path-to-.env>`. Never print the key, write it into source files, or commit it.

`nano-banana-live2d`, `nano-banana-ecom-layers` and `nano-banana-relighting` need the API key (the MCP route below applies to `nano-banana-parallax` only).

If the user has no key but the EvoLink MCP server (`https://mcp.evolink.ai/mcp`) is connected to you, skip the key: generate images with the MCP tools as described in the skill's API Key section.

## Step 5: Load the skill

Read `{SKILLS_DIR}/nano-banana-parallax/SKILL.md` and follow its workflow. Image generation is billed to the user's EvoLink account (about $0.11 per 4K image, about $0.035 per 1K image), so confirm a budget before generating and draft at 1K when the user has not asked for 4K.

For `nano-banana-live2d`: a standard character costs about $0.75 (12 to 13 images at 2K), a lite one about $0.49. Confirm the tier and budget first; the `layers` command takes `--budget`.

## Step 6: Verify

Run one cheap call to confirm the key and wiring:

```bash
node {SKILLS_DIR}/nano-banana-parallax/scripts/layer_pipeline.mjs generate \
  --size 1K --background opaque \
  --prompt "A wide 16:9 photograph of a misty mountain valley at dawn" \
  --out work/smoke.png
```

Success prints `Saved generated image -> work/smoke.png` and appends a line to `work/evolink-tasks.jsonl`.

For `nano-banana-live2d`, the equivalent check is:

```bash
node --env-file=<path-to-.env> {SKILLS_DIR}/nano-banana-live2d/scripts/live2d_pipeline.mjs generate \
  --size 1K --background opaque \
  --prompt "Original anime character, front-facing upper body, flat light grey background" \
  --out smoke/master.png
```

Success prints `saved smoke/master.png` with the size and cost, and appends a line to `smoke/evolink-tasks.jsonl`.
