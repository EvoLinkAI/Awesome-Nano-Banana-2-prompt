# Web runtime

`build` inlines three files from `assets/viewer/` into one `index.html`: `template.html` (UI and styles),
`i18n.js` (Chinese, English, Japanese strings) and `runtime.js` (WebGL 1 mesh deformation, no dependencies).

## Contents
- rig.json
- Parameters
- How each part moves
- Expressions, modes and UI
- Hooks for tests and recording
- Tuning and extending

## rig.json

`calibrate` measures landmarks from the layer alphas; `build` scales everything to the output size (default
height 1600) and adds each layer's `crop` and inlined WebP.

```json
{
  "schema": "evolink-live2d/v1", "width": 1200, "height": 1600,
  "meta": { "name": {"zh":"…","en":"…","ja":"…"}, "intro": {…}, "tier": "standard" },
  "landmarks": {
    "head": {x,y,w,h}, "headCenter": {x,y}, "face": {rx,ry}, "headPivot": {x,y},
    "eyeL": {x,y,w,h}, "eyeR": …, "irisL": …, "irisR": …, "browL": …, "browR": …,
    "mouth": …, "mouthOpen": …, "neckY": 0, "hairTop": 0, "frontHair": …, "backHair": …
  },
  "parts": [{ "id": "iris", "role": "iris", "z": 41, "crop": {x,y,w,h}, "src": "data:image/webp;base64,…" }],
  "tuning": {}
}
```

`L` / `R` mean screen left and right, not the character's own left and right.

## Parameters

| Parameter | Range | Meaning |
| --- | --- | --- |
| `ax` / `ay` | -1 to 1 | Head turn / nod (2.5D: features shift by depth, more near the centre) |
| `az` | degrees | Head tilt; hair is affected less the lower it hangs (gravity) |
| `bx` | -1 to 1 | Body sway |
| `eyeL` / `eyeR` | 0 to 1.2 | Eye openness; above 1 widens the eyes |
| `ebx` / `eby` | -1 to 1 | Gaze |
| `mOpen` / `mForm` | 0 to 1 / -1 to 1 | Mouth open / mouth corners up or down |
| `browY` / `browA` | -1 to 1 | Brow height / frown angle |
| `cheek` | 0 to 1 | Blush (shader on the face base) |

Parameters ease toward their targets every frame. Breathing, blinking (random 2.2 to 5.4 s, 15% chance of a
double blink) and idle sway are automatic.

## How each part moves

| role | Depth | Motion |
| --- | --- | --- |
| `body` | – | Breathing (chest rises and widens slightly), sway, hop on click |
| `back_hair` | -0.5 | Reverse parallax with the head, spring sway, gravity |
| `head_base` | 0 | 2.5D head warp; blush is drawn on this layer |
| `eye_white` / `iris` | 0.55 / 0.62 | Blink squashes around 62% of eye height; the iris shows only inside the eye-white alpha where the eye white is bright (not lashes) |
| `eyes_closed` | 0.55 | Cross-fades in when openness drops below 0.2 |
| `brows` | 0.58 | Up/down and rotation; drawn again at 50% over the bangs (the anime "brows through hair" convention) |
| `mouth_closed` / `mouth_open` | 0.5 | Cross-fade between 0.06 and 0.25 open; the open mouth scales vertically; corners bend with `mForm` |
| `front_hair` | 0.35 | Head warp + spring sway from the forehead down + gravity |
| `hair_tail` | -0.25 | Strong sway from its own top edge |
| `accessory_head` | 0.25 | Springs around its bottom centre |
| `accessory_body` | – | Follows the body, sways from its top edge |

Without `eyes_closed`, a blink only squashes the eyes. Without `mouth_open`, Talk mode and the mouth-open
slider are hidden.

## Expressions, modes and UI

- Expressions: `normal` `smile` `wink` `surprised` `sleepy` `angry` `shy`, defined in `EXPR` in `runtime.js`
  as parameter overrides
- Modes: `follow` (mouse follow; gentle idle when the pointer leaves), `idle` (automatic sway and glances),
  `talk` (random syllable mouth shapes and nods), `manual` (parameter sliders)
- Clicking the character makes it hop and play one of wink / smile / surprised / shy for 1.3 s
- Toolbar: layer breakdown (diagonal stack of sheets with layer names in three languages), mesh wireframe,
  reset; backgrounds: studio, dark, green screen (only the character remains and the toolbar fades out, for
  OBS keying), transparent
- Language: `?lang=zh|en|ja`, then the saved choice, then the browser language; switch at the top right
- Portrait phones: automatic bust-up framing with the face at about 36% of the screen height
- Keys: `w` wireframe, `e` breakdown; wheel zooms, double-click resets; `?debug` shows FPS

## Hooks for tests and recording

`window.live2d`:

```js
live2d.ready                          // textures loaded
live2d.setParams({ax: 1, ebx: 0.8}, {reset: true, instant: true, panel: false})
live2d.setExpression('smile'); live2d.setMode('talk'); live2d.setLang('ja'); live2d.setBackground('green')
live2d.toggle('layers', true); live2d.toggle('wire', true)
live2d.setAuto({blink: false, breath: false})
live2d.settle(1.2)                    // simulate 1.2 s synchronously, then render; use before screenshots
live2d.frozen = true                  // freeze time
live2d.headBox()                      // head rectangle on screen, for close-up captures
live2d.fps()
```

## Tuning and extending

- Overall amplitude: `tuning` in the profile: `headTurn`, `hairSwing`, `breath` (1 is the default)
- New expression: add it to `EXPR`, add a button to `#exprs` in `template.html`, and add `expr_<name>` to all
  three languages in `i18n.js`
- New language: add a full dictionary to `i18n.js`, a button to `#langs`, and a browser-language check in
  `pickLang`
- After changing the runtime, `build` existing characters again and rerun `qa_capture.mjs`
