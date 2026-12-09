<div align="center">

<a href="https://evolink.ai/changelog?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=awesome-nano-banana-3-prompt-library&amp;utm_content=banner#2026-12-08-nano-banana-3"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/banner/nano-banana-3-6ee9b6a285006ada.webp" alt="Nano Banana 3 Prompts &amp; Use Cases" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![Try Nano Banana 3 in Browser](https://img.shields.io/badge/Try_in_Browser-EvoLink-black)](https://evolink.ai/nano-banana-3?model=gemini-nano-banana-3&utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompt-library&utm_content=badge#playground)

[![🇺🇸 English](https://img.shields.io/badge/%F0%9F%87%BA%F0%9F%87%B8_English-Default_Source-111111)](README.md)
[![🇪🇸 Español](https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8_Espa%C3%B1ol-Ver-ffb703)](README_es.md)
[![🇵🇹 Português](https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9_Portugu%C3%AAs-Ver-2a9d8f)](README_pt.md)
[![🇯🇵 日本語](https://img.shields.io/badge/%F0%9F%87%AF%F0%9F%87%B5_%E6%97%A5%E6%9C%AC%E8%AA%9E-%E8%A1%A8%E7%A4%BA-52b788)](README_ja.md)
[![🇰🇷 한국어](https://img.shields.io/badge/%F0%9F%87%B0%F0%9F%87%B7_%ED%95%9C%EA%B5%AD%EC%96%B4-%EB%B3%B4%EA%B8%B0-4ea8de)](README_ko.md)
[![🇩🇪 Deutsch](https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA_Deutsch-Ansehen-f4a261)](README_de.md)
[![🇫🇷 Français](https://img.shields.io/badge/%F0%9F%87%AB%F0%9F%87%B7_Fran%C3%A7ais-Voir-e76f51)](README_fr.md)
[![🇹🇷 Türkçe](https://img.shields.io/badge/%F0%9F%87%B9%F0%9F%87%B7_T%C3%BCrk%C3%A7e-G%C3%B6r%C3%BCnt%C3%BCle-d62828)](README_tr.md)
[![🇹🇼 繁體中文](https://img.shields.io/badge/%F0%9F%87%B9%F0%9F%87%BC_%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-%E6%9F%A5%E7%9C%8B-8338ec)](README_zh-TW.md)
[![🇨🇳 简体中文](https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3_%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-%E6%9F%A5%E7%9C%8B-ef476f)](README_zh-CN.md)
[![🇷🇺 Русский](https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA_%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-%D0%A1%D0%BC%D0%BE%D1%82%D1%80%D0%B5%D1%82%D1%8C-577590)](README_ru.md)

</div>

<a id="intro"></a>

## 🍌 Introduction

**Explore original prompts and real workflows in the Nano Banana 3 Gallery.** This repository also preserves 96 prompts from the Nano Banana 2 collection in their original wording.

[Browse the Gallery](nano-banana-3/README.md)

<a id="quick-start"></a>

## ⚡ Quick Start

Open the [Nano Banana 3 playground](https://evolink.ai/nano-banana-3?model=gemini-nano-banana-3&utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompt-library&utm_content=quickstart_try#playground), paste a prompt and add any reference images it requires.

To use the API, [create an EvoLink API key](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompt-library&utm_content=quickstart_keys), export it as `EVOLINK_API_KEY` and submit a first image task.

```bash
(
set -o pipefail
: "${EVOLINK_API_KEY:?Export your EvoLink API key first}"
task_id=$(
  curl --fail-with-body --silent --show-error --request POST \
    'https://api.evolink.ai/v1/images/generations' \
    --header "Authorization: Bearer ${EVOLINK_API_KEY}" \
    --header 'Content-Type: application/json' \
    --data '{"model":"gemini-nano-banana-3","prompt":"A sunlit yellow ceramic vase on an ivory table","size":"1:1","quality":"1K"}' |
    jq --exit-status --raw-output '.id'
) || exit 1

for attempt in $(seq 1 60); do
  task=$(curl --fail-with-body --silent --show-error --request GET \
    "https://api.evolink.ai/v1/tasks/${task_id}" \
    --header "Authorization: Bearer ${EVOLINK_API_KEY}") || exit 1
  case $(printf '%s' "$task" | jq --raw-output '.status') in
    completed) printf '%s\n' "$task" | jq --raw-output '.results[]'; exit 0 ;;
    failed|canceled|cancelled) printf '%s\n' "$task" >&2; exit 1 ;;
  esac
  sleep 3
done
printf 'Task still pending: %s\n' "$task_id" >&2
exit 1
)
```

The script polls the task until completion. Save the returned image URL promptly.

<a id="news"></a>

## 📰 News

- **December 9, 2026:** Added the Nano Banana 3 Gallery with 168 examples, including 36 with original prompts.

<a id="menu"></a>

## 📑 Menu

- [🍌 Introduction](#intro)
- [⚡ Quick Start](#quick-start)
- [📰 News](#news)
- [📑 Menu](#menu)
- [🎬 Nano Banana 3 Gallery](#nano-banana-3-gallery)
- [📸 Nano Banana 2 · Product Photography](#category-1)
  - [Case 1: Orange Juice Brand Product Shot](#prompt-case-1)
  - [Case 2: Luxury Product Photography](#prompt-case-2)
- [👤 Nano Banana 2 · Photorealism & Portraits](#category-2)
  - [Case 3: Spherical Cute Animals](#prompt-case-3)
  - [Case 4: Needle-Felted Wool Miniature](#prompt-case-4)
  - [Case 5: Candid Street Portrait](#prompt-case-5)
  - [Case 6: Pixel Art Game Enemy](#prompt-case-6)
  - [Case 7: Hyper-Realistic Dual-Tone Portrait](#prompt-case-7)
  - [Case 8: Gritty Lion Bond Portrait](#prompt-case-8)
  - [Case 9: Soft Glow Mirror Selfie](#prompt-case-9)
  - [Case 10: Mosque Prayer Scene](#prompt-case-10)
- [🏙️ Nano Banana 2 · Street & Documentary](#category-3)
  - [Case 11: Black & White Urban Cyclist](#prompt-case-11)
  - [Case 12: White Horse in Motion](#prompt-case-12)
  - [Case 13: Minimalist Orange Wall](#prompt-case-13)
  - [Case 14: Blue Hour Child & Cat](#prompt-case-14)
  - [Case 15: Golden Hour Walking](#prompt-case-15)
  - [Case 16: Basketball Court Twilight](#prompt-case-16)
  - [Case 17: Vintage Indoor Portrait](#prompt-case-17)
  - [Case 18: iPhone Mirror Selfie](#prompt-case-18)
- [🏞️ Nano Banana 2 · Panoramic & Landscape](#category-4)
  - [Case 19: Mars Rover Panorama](#prompt-case-19)
  - [Case 20: Balcony River View](#prompt-case-20)
  - [Case 21: Jungle Cabin & Sunset Panorama](#prompt-case-21)
  - [Case 22: Enceladus Ice Surface Panorama](#prompt-case-22)
  - [Case 23: Snow Leopard at Dawn](#prompt-case-23)
- [🧊 Nano Banana 2 · 3D & Diorama](#category-5)
  - [Case 24: Hyper-Realistic City Diorama](#prompt-case-24)
  - [Case 25: Shanghai Bund Isometric](#prompt-case-25)
  - [Case 26: Resident Evil Vibe Box](#prompt-case-26)
- [🎨 Nano Banana 2 · Creative & Artistic](#category-6)
  - [Case 27: Tourlitis Lighthouse Sketch](#prompt-case-27)
  - [Case 28: Candid Flash Record Store](#prompt-case-28)
  - [Case 29: Margherita Pizza Ghibli Infographic](#prompt-case-29)
  - [Case 30: Cinematic Fashion Portrait (Spanish)](#prompt-case-30)
- [👗 Nano Banana 2 · Fashion & Lifestyle](#category-7)
  - [Case 31: Hyper-Realistic Crowd Composition](#prompt-case-31)
  - [Case 32: 2000s Mirror Selfie](#prompt-case-32)
  - [Case 33: Victoria's Secret Style Photoshoot](#prompt-case-33)
  - [Case 34: 1990s Camera Style Portrait](#prompt-case-34)
  - [Case 35: Professional Headshot Creator](#prompt-case-35)
  - [Case 36: Fisheye Movie Character Selfie](#prompt-case-36)
  - [Case 37: Character Consistency Selfie](#prompt-case-37)
  - [Case 38: Museum Art Exhibition Selfie](#prompt-case-38)
  - [Case 39: Compact Camera Screen Display](#prompt-case-39)
  - [Case 40: Magazine Cover Portrait](#prompt-case-40)
  - [Case 41: Portrait with Puppy in Snow](#prompt-case-41)
- [🔤 Nano Banana 2 · Text & Typography](#category-8)
  - [Case 42: Star Wars "Where's Waldo"](#prompt-case-42)
  - [Case 43: Aging Through the Years](#prompt-case-43)
  - [Case 44: Recursive Visuals](#prompt-case-44)
  - [Case 45: Coordinate Visualization](#prompt-case-45)
  - [Case 46: Conceptual Visualization](#prompt-case-46)
  - [Case 47: Literal Interpretation](#prompt-case-47)
  - [Case 48: Multi-Subject Compositing](#prompt-case-48)
  - [Case 49: Whiteboard Marker Art](#prompt-case-49)
  - [Case 50: Split View 3D Render](#prompt-case-50)
  - [Case 51: USA 3D Diorama with Landmarks](#prompt-case-51)
  - [Case 52: US Map Made of Famous Foods](#prompt-case-52)
  - [Case 53: City's Tallest Buildings 3D View](#prompt-case-53)
  - [Case 54: 3D Isometric Home Office](#prompt-case-54)
  - [Case 55: Emoji Combination](#prompt-case-55)
  - [Case 56: Torn Paper Art Effect](#prompt-case-56)
  - [Case 57: Floating Country Island Diorama](#prompt-case-57)
  - [Case 58: Miniature Swimming Pool Diorama](#prompt-case-58)
  - [Case 59: Christmas Ornament 3D Character](#prompt-case-59)
  - [Case 60: Ironing Out Wrinkles](#prompt-case-60)
  - [Case 61: Perfectly Isometric Photography](#prompt-case-61)
- [🛠️ Nano Banana 2 · Photo Editing & Restoration](#category-9)
  - [Case 62: Shop Window Cartoon Reflection](#prompt-case-62)
  - [Case 63: Urban 3D LED Display](#prompt-case-63)
  - [Case 64: Smart Outpainting](#prompt-case-64)
  - [Case 65: Smart Crowd Removal](#prompt-case-65)
  - [Case 66: Face Detection CCTV Simulation](#prompt-case-66)
  - [Case 67: Concept Visualization Infographic](#prompt-case-67)
  - [Case 68: Kids' Crayon Travel Journal](#prompt-case-68)
  - [Case 69: Financial Sankey Diagram](#prompt-case-69)
- [🛍️ Nano Banana 2 · E-commerce & Marketing](#category-10)
  - [Case 70: Virtual Model Try-On](#prompt-case-70)
  - [Case 71: Professional Product Photography](#prompt-case-71)
  - [Case 72: 3D Chibi-Style Brand Store 3D Q](#prompt-case-72)
  - [Case 73: Room Furnishing Visualization](#prompt-case-73)
  - [Case 74: Hand-drawn Flowchart to Corporate Charts](#prompt-case-74)
  - [Case 75: UI Sketch to High-Fidelity Prototype](#prompt-case-75)
  - [Case 76: Magazine Layout Generator](#prompt-case-76)
  - [Case 77: Viral Cover Image](#prompt-case-77)
  - [Case 78: Commercial Promotional Poster](#prompt-case-78)
  - [Case 79: Physical Store Translation](#prompt-case-79)
  - [Case 80: Digital Content Localization](#prompt-case-80)
  - [Case 81: 3D Blind Box Style Avatar](#prompt-case-81)
  - [Case 82: Pet Meme Creation](#prompt-case-82)
  - [Case 83: Japanese High School Student Snap](#prompt-case-83)
  - [Case 84: Hard Furnishing Preview](#prompt-case-84)
  - [Case 85: Y2K Scrapbook Poster](#prompt-case-85)
  - [Case 86: AI Skin Analysis](#prompt-case-86)
  - [Case 87: Chalkboard Anime Art](#prompt-case-87)
  - [Case 88: Fisheye Matcha Girl](#prompt-case-88)
  - [Case 89: Novel Scene 3D Poster](#prompt-case-89)
  - [Case 90: Photo Book Magazine Cover](#prompt-case-90)
  - [Case 91: Canon IXUS Aesthetic Portrait](#prompt-case-91)
  - [Case 92: Cinematic Keyframe Generator](#prompt-case-92)
  - [Case 93: Trans-Dimensional Liquid Pour](#prompt-case-93)
  - [Case 94: Extreme Wide Angle Phone Edit](#prompt-case-94)
  - [Case 95: Hyperrealistic Anime Portrait](#prompt-case-95)
  - [Case 96: Chalkboard Anime Art (Alternate)](#prompt-case-96)
- [📚 Resources](#resources)
- [🤝 Contributing](#contributing)
- [🔗 Related Repositories](#related-repositories)
- [📄 License](#license)
- [🙏 Acknowledge](#acknowledge)
- [⭐ Star History](#star-history)

<a id="nano-banana-3-gallery"></a>

## 🎬 Nano Banana 3 Gallery

Browse 168 Nano Banana 3 cases, including 36 with original prompts, across image generation, editing, design and model comparisons.

- [Cases with original prompts](nano-banana-3/README.md#prompts)
- [Layers and editable output](nano-banana-3/README.md#layers)
- [Local and iterative edits](nano-banana-3/README.md#editing)
- [Game assets, 3D and web workflows](nano-banana-3/README.md#spatial)
- [Visual design and content](nano-banana-3/README.md#design)
- [Comparisons and limitations](nano-banana-3/README.md#comparisons)

The cases below come from the Nano Banana 2 collection.

<a id="1-product-photography"></a>
<a id="category-1"></a>

## 📸 Nano Banana 2 · Product Photography

<a id="11-orange-juice-brand-product-shot"></a>
<a id="prompt-case-1"></a>
### Case 1: [Orange Juice Brand Product Shot](https://x.com/kane_120/status/2027298049211367884) (by [@kane_120](https://x.com/kane_120))

*A monochromatic product shot with precise color matching and studio lighting.*

<img alt="Orange Juice Brand Product Shot" width="400" src="https://pbs.twimg.com/media/HCJo0_IXMAEl4-W.jpg" />

**Prompt:**

```
A photorealistic product shot of a person holding a slim, light orange can of kane orange juice. The person is wearing a dark orange, fuzzy fleece zip-up hoodie patterned with light orange four-leaf clovers. Both hands are holding the can centrally in front of their torso, displaying perfectly manicured nails painted in a glossy orange polish. The can features an illustration of a sliced orange with green leaves. The background is a solid, moody dark orange, creating a striking monochromatic orange aesthetic. Soft, professional studio lighting, highly detailed.
```

---

<a id="12-luxury-product-photography"></a>
<a id="prompt-case-2"></a>
### Case 2: [Luxury Product Photography](https://x.com/AmirMushich/status/1974767431714304456) (by [@AmirMushich](https://x.com/AmirMushich))

*A floating luxury product shot on dark water with flowers and elegant lighting.*

<img alt="Luxury Product Photography" width="400" src="https://pbs.twimg.com/media/G2fIgYqWMAA2e_P?format=jpg&name=large" />

**Prompt:**

```
Product:
[BRAND] [PRODUCT NAME] - [bottle shape], [label description], [liquid color]

Scene:
Luxury product shot floating on dark water with [flower type] in [colors] arranged around it.
[Lighting style - e.g., "golden hour glow" /
"bright fresh light"] creates reflections and ripples across the water.

Mood & Style:
[Adjectives - e.g., "ethereal and luxurious" /
"fresh and clean"], high-end commercial photography, [camera angle], shallow depth of field with soft bokeh background
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="2-photorealism-portraits"></a>
<a id="category-2"></a>

## 👤 Nano Banana 2 · Photorealism & Portraits

<a id="21-spherical-cute-animals"></a>
<a id="prompt-case-3"></a>
### Case 3: [Spherical Cute Animals](https://x.com/NanoBanana/status/2027298143134478451) (by [@NanoBanana](https://x.com/NanoBanana))

*Transform any animal into an adorable ball-shaped character with oversized eyes.*

<img alt="Spherical Cute Animals" width="400" src="https://pbs.twimg.com/media/HCJoZvHW0AAGMHB.jpg" />

**Prompt:**

```
Make a photo of a cute ball-shaped version of a [animal], with big adorable over-sized eyes, it has no head, instead its face is part of the ball, its head and body are one. They are in their usual habitat. Must be almost spherical and cartoonishly cute. Its eyes are looking up in the most adorable cheeky fashion.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="22-needle-felted-wool-miniature"></a>
<a id="prompt-case-4"></a>
### Case 4: [Needle-Felted Wool Miniature](https://x.com/firatbilal/status/2027298605216739483) (by [@firatbilal](https://x.com/firatbilal))

*A structured JSON prompt for creating handcrafted needle-felted wool miniature characters.*

<img alt="Needle-Felted Wool Miniature" width="400" src="https://pbs.twimg.com/media/HCJovThXkAAHgvH.jpg" />

**Prompt:**

```
{
  "target_style": "Handcrafted needle-felted wool miniature",
  "texture_properties": {
    "material": "organic roving wool, fuzzy fibers, soft tactile felt",
    "details": "visible needle-punch textures, soft fuzzy surface, handcrafted seams",
    "eyes": "small black bead eyes or simple felted circles"
  },
  "adaptation_rules": {
    "proportions": "stylized, slightly oversized head, simplified limbs, cute aesthetic",
    "color_palette": "retain original colors from source image but soften with wool texture",
    "clothing": "simplified felt versions of the original outfits, tiny fabric buttons, stitched details",
    "accessories": "replicate key items from source as miniature felted props"
  },
  "environment": {
    "camera": "macro photography, close-up shot",
    "lighting": "soft studio lighting, warm highlights, gentle shadows",
    "background": "clean, out-of-focus bokeh background, neutral craft studio setting",
    "depth_of_field": "shallow depth of field (f/2.8)"
  },
  "rendering_engine_hints": "high fidelity, 8k, photorealistic wool texture, Pixar-like character charm"
}
```

---

<a id="23-candid-street-portrait"></a>
<a id="prompt-case-5"></a>
### Case 5: [Candid Street Portrait](https://x.com/babymemexx/status/2027299162148983166) (by [@babymemexx](https://x.com/babymemexx/status/2027299162148983166))

*Photorealistic candid portrait with documentary-style composition and natural lighting.*

<img alt="Candid Street Portrait" width="400" src="https://pbs.twimg.com/media/HCHgy0AbQAAsQGO.jpg" />

**Prompt:**

```
Photorealistic candid street photography portrait of an elderly woman, expressive eyes looking directly at the camera, covering her mouth and nose with a tissue. She stands on a sun drenched coastal promenade with a wide angle lens distortion. Sharp foreground detail on her textured skin, windswept short blonde hair, and gold rings on her fingers, with a subtle zebra-patterned strap visible. A slightly blurred crowd of people walks behind her, creating a sense of spontaneous urban movement. Natural daylight illuminates her with cool sky tones contrasting with warm skin tones, at f/4, ISO 320. The composition captures raw emotional realism, an intimate human moment in a gritty documentary style, shot with a 28mm lens. Masterpiece candid composition with high clarity and natural color grading.
```

---

<a id="24-pixel-art-game-enemy"></a>
<a id="prompt-case-6"></a>
### Case 6: [Pixel Art Game Enemy](https://x.com/ProperPrompter/status/2027131849643028921) (by [@ProperPrompter](https://x.com/ProperPrompter))

*Highly-detailed pixel art character design for fantasy ARPG games.*

<img alt="Pixel Art Game Enemy" width="400" src="https://pbs.twimg.com/media/HCHRq-la8AAijWu.jpg" />

**Prompt:**

```
create a highly-detailed pixel art top-down view directly front facing view of a complex evil dual banana-wielding monkey designed enemy for a fantasy arpg game, isolated on a plain white background
```

---

<a id="25-hyper-realistic-dual-tone-portrait"></a>
<a id="prompt-case-7"></a>
### Case 7: [Hyper-Realistic Dual-Tone Portrait](https://x.com/ChillaiKalan__/status/2027193329692356909) (by [@ChillaiKalan__](https://x.com/ChillaiKalan__))

*Dramatic dual-tone studio lighting with high contrast and commercial fashion style.*

<img alt="Hyper-Realistic Dual-Tone Portrait" width="400" src="https://pbs.twimg.com/media/HCIJljHbgAEYjwF.jpg" />

**Prompt:**

```
Hyper-realistic, cinematic portrait of a stylish person in a cool side-profile pose, looking back over their shoulder. One hand is raised, gripping the lapel near the chest. The image features dramatic, dual-tone studio lighting: an intense blue rim light outlining the back and arm, contrasting with a red edge light highlighting the face and sunglasses. The background is pitch black, creating high contrast. The style is commercial fashion photography with 8K resolution.
```

---

<a id="26-gritty-lion-bond-portrait"></a>
<a id="prompt-case-8"></a>
### Case 8: [Gritty Lion Bond Portrait](https://x.com/iamrealsnow/status/2027193518708662672) (by [@iamrealsnow](https://x.com/iamrealsnow))

*A raw, hyper-realistic portrait showing a deep bond between man and lion.*

<img alt="Gritty Lion Bond Portrait" width="400" src="https://pbs.twimg.com/media/HCIJwJebkAAbsi4.jpg" />

**Prompt:**

```
A gritty, intense portrait of a man, a friend of real lion, captured in a raw, hyper-realistic style. The background is a textured, neutral concrete wall, keeping the environment simple and industrial. Lighting is soft and diffuse, provided by a large octagon softbox, mimicking overcast daylight. The camera is a Canon EOS R5 with an 85mm f/1.2 lens. The subject, with the [face from reference image], is forehead-to-forehead with the lion, displaying a deep bond. He wears a distressed leather motorcycle jacket and a white t-shirt, embracing a classic rebel aesthetic. The 8K image captures the pores on his skin and the coarse individual hairs of the lion's mane. The HDR aesthetic ensures vibrant colors and deep shadows, making the image feel three-dimensional and alive.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="27-soft-glow-mirror-selfie"></a>
<a id="prompt-case-9"></a>
### Case 9: [Soft Glow Mirror Selfie](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-9) (by [@Zainabfat2728](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-9))

*The title links to the archived catalog entry.*

*A structured JSON prompt for stylish mirror selfie with warm ambient lighting.*



**Prompt:**

```
{
  "title": "Soft Glow Mirror Selfie",
  "category": "portrait",
  "description": "A stylish young woman capturing a mirror selfie in a softly lit indoor setting. She is wearing a light-colored sleeveless fitted top that complements her natural look. Holding her smartphone in one hand and gently touching her hair with the other, she poses with a calm and confident expression. The warm lighting enhances her smooth complexion and creates a soft glow across the scene, while subtle curtains in the background add depth and elegance to the composition.",
  "appearance": {
    "hair": {
      "color": "dark",
      "style": "straight, shoulder-length"
    },
    "makeup": "minimal and natural",
    "expression": "calm, confident, and slightly thoughtful"
  },
  "outfit": {
    "top": {
      "color": "white",
      "style": "sleeveless fitted tank top",
      "details": "simple and clean design with thin straps"
    }
  },
  "pose": {
    "type": "mirror selfie",
    "hand_position": "one hand holding the phone, other hand placed near the neck",
    "body_angle": "slightly turned sideways"
  },
  "environment": {
    "location": "indoor room",
    "background_elements": ["curtains", "soft wall tones"],
    "lighting": "warm and soft ambient lighting"
  },
  "mood": "natural, elegant, and serene",
  "photography_details": {
    "camera_type": "smartphone",
    "framing": "upper body portrait",
    "focus": "clear subject focus with softly blurred background"
  }
}
```

---

<a id="28-mosque-prayer-scene"></a>
<a id="prompt-case-10"></a>
### Case 10: [Mosque Prayer Scene](https://x.com/auqibhabib/status/2027187999163953206) (by [@auqibhabib](https://x.com/auqibhabib))

*A spiritual father-son prayer scene with elegant Islamic architecture.*

<img alt="Mosque Prayer Scene" width="400" src="https://pbs.twimg.com/media/HCIEu9dbIAANYc9.jpg" />

**Prompt:**

```
Inside a majestic mosque with elegant Islamic architecture and soft warm lighting, a father and his young son stand side by side offering salah. The camera angle is from behind, capturing a peaceful spiritual moment. Both face the qibla in still devotion.
The father wears a black hoodie with the hood up, black trousers, and stands barefoot on the soft green patterned prayer carpet. The child stands beside him, small and attentive in prayer.
Large Arabic calligraphy reading "Allah" and "Muhammad ﷺ" is displayed prominently on the mosque walls. The interior features tall white columns, intricate gold detailing, stained glass windows, and a beautifully crafted minbar staircase. A folded prayer mat rests on the carpet nearby.
Soft natural light filters through the windows, creating a calm, sacred, and emotional atmosphere of faith, unity, and devotion.
Add these tags: ultra-realistic, cinematic lighting, spiritual atmosphere, soft shadows, symmetrical composition, depth of field, 4K detail
```

---

<a id="3-street-documentary"></a>
<a id="category-3"></a>

## 🏙️ Nano Banana 2 · Street & Documentary

<a id="31-black-white-urban-cyclist"></a>
<a id="prompt-case-11"></a>
### Case 11: [Black & White Urban Cyclist](https://x.com/babymemexx/status/2027131358636822718) (by [@babymemexx](https://x.com/babymemexx/status/2027131358636822718))

*High-contrast monochrome urban photography with motion blur and brutalist architecture.*

<img alt="Black &amp; White Urban Cyclist" width="400" src="https://pbs.twimg.com/media/HCHQ57Sa0AAgNtK.jpg" />

**Prompt:**

```
Black and white cinematic urban photograph of a cyclist riding down a curved concrete ramp inside an underground tunnel, motion blur on the rider to show speed, graffiti covered concrete walls, strong directional light entering from the upper left creating high contrast shadows, brutalist architecture, wide angle lens perspective, dramatic composition, gritty texture, moody atmosphere, deep shadows, leading lines from handrails, documentary street photography style, high dynamic range, sharp architectural detail with soft motion blur on subject, film grain, 35mm photography, f/2.8, ISO 800, high contrast monochrome, artistic urban realism, masterpiece composition.
```

---

<a id="32-white-horse-in-motion"></a>
<a id="prompt-case-12"></a>
### Case 12: [White Horse in Motion](https://x.com/michal_gren/status/2027139544789774514) (by [@michal_gren](https://x.com/michal_gren))

*Experimental long-exposure photography capturing raw velocity in darkness.*

<img alt="White Horse in Motion" width="400" src="https://pbs.twimg.com/media/HCHYgoDagAAUm0K.jpg" />

**Prompt:**

```
A white horse sprinting at full speed through darkness, extreme motion blur capturing raw velocity, long-exposure photography aesthetic, abstracted anatomy with smeared limbs and trailing light, cinematic night atmosphere, deep blacks and cold blue highlights, high contrast, soft glow edges, heavy analog film grain, ISO noise texture, imperfect focus, dynamic panning shot, experimental photography, emotional intensity, sense of acceleration and instability, minimalist background, blurred ground streaks, modern fine art, visceral movement, organic chaos, poetic realism, editorial art photography
```

---

<a id="33-minimalist-orange-wall"></a>
<a id="prompt-case-13"></a>
### Case 13: [Minimalist Orange Wall](https://x.com/auqibhabib/status/2027251173246529808) (by [@auqibhabib](https://x.com/auqibhabib))

*Minimalist urban street scene with strong color contrast and geometric shadows.*

<img alt="Minimalist Orange Wall" width="400" src="https://pbs.twimg.com/media/HCI-KlsagAArkwL.jpg" />

**Prompt:**

```
A minimalist urban street scene with a large textured orange wall dominating the background. A man sits alone on a black metal bench placed against the wall, creating a strong contrast between dark elements and the vibrant orange surface. He is casually dressed, wearing a cap, jacket, trousers, and sneakers, and is relaxed while reading an open newspaper. Bright sunlight casts sharp shadows on the wall and pavement, emphasizing geometry and texture. A small cloth or bag rests beside him on the bench. The ground features warm-toned tiles, adding to the balanced composition.
Style tags (optional):
minimalism, street photography, vibrant contrast, strong shadows, urban solitude, symmetry, cinematic framing, high detail
```

---

<a id="34-blue-hour-child-cat"></a>
<a id="prompt-case-14"></a>
### Case 14: [Blue Hour Child & Cat](https://x.com/rovvmut_/status/2027256604199199162) (by [@rovvmut_](https://x.com/rovvmut_))

*Cinematic anamorphic photography of a child and cat at blue hour.*

<img alt="Blue Hour Child &amp; Cat" width="400" src="https://pbs.twimg.com/media/HCJDIsobAAAYZud.jpg" />

**Prompt:**

```
Close-up, slightly low angle of a child crouched on a cobblestone street at blue hour, reaching out toward a calm white cat under soft shop lighting, narrow European street falling into cool blue shadows, anamorphic photography, gentle lens flares, dreamy atmosphere, cinematic, shot on a Hasselblad, 35mm lens, depth of field, blue and pink color grading.
```

---

<a id="35-golden-hour-walking"></a>
<a id="prompt-case-15"></a>
### Case 15: [Golden Hour Walking](https://x.com/saniaspeaks_/status/2027248447057801406) (by [@saniaspeaks_](https://x.com/saniaspeaks_))

*A structured JSON prompt for cinematic lifestyle photography during golden hour.*

<img alt="Golden Hour Walking" width="400" src="https://pbs.twimg.com/media/HCI7s4OaAAAIml1.jpg" />

**Prompt:**

```
{
  "image_generation": {
    "subject": {
      "description": "young woman walking alone on a wet rural road during golden hour",
      "pose": "mid-step walking pose with one hand gently touching her hair",
      "expression": "soft relaxed smile, calm and reflective mood",
      "gaze": "looking slightly downward in a candid moment"
    },
    "appearance": {
      "hair": {
        "color": "dark brown",
        "style": "long straight hair flowing naturally"
      },
      "makeup": "natural minimal makeup",
      "skin_tone": "fair natural tone"
    },
    "outfit": {
      "top": "black leather jacket",
      "inner": "light neutral shirt",
      "bottom": "wide-leg gray jeans",
      "footwear": "black and white sneakers",
      "accessories": "small crossbody bag"
    },
    "environment": {
      "setting": "quiet countryside road after rain",
      "background_elements": [
        "wet asphalt reflecting the sky",
        "green grass fields",
        "tall trees on the right",
        "small houses in the distance",
        "dramatic golden clouds",
        "blue sky"
      ],
      "time_of_day": "golden hour sunset",
      "weather": "clear sky after rainfall"
    },
    "lighting": {
      "type": "natural sunset lighting",
      "direction": "side warm sunlight",
      "effect": "golden glow on subject with reflective highlights on wet road"
    },
    "camera": {
      "angle": "full-body eye-level shot",
      "framing": "vertical composition with wide sky",
      "depth_of_field": "moderate depth, clear background scenery"
    },
    "aesthetic": {
      "style": "cinematic lifestyle photography",
      "vibe": "peaceful, aesthetic, moody golden hour",
      "color_palette": "warm gold, deep blue, green tones"
    },
    "quality": {
      "resolution": "high resolution",
      "realism": "photorealistic",
      "details": "sharp textures, realistic lighting, reflective wet surface"
    }
  }
}
```

---

<a id="36-basketball-court-twilight"></a>
<a id="prompt-case-16"></a>
### Case 16: [Basketball Court Twilight](https://x.com/hckinz/status/2027279574145626425) (by [@hckinz](https://x.com/hckinz))

*Grainy smartphone-style portrait on a faded basketball court at twilight.*

<img alt="Basketball Court Twilight" width="400" src="https://pbs.twimg.com/media/HCJYBqwbUAASqdT.jpg" />

**Prompt:**

```
Standing on a faded outdoor basketball court at twilight. She holds a basketball under her arm, wearing an oversized jersey as a dress and knee-high socks with sneakers. The sky is deep blue/purple. The court lights are just turning on, creating a mixed lighting situation, Grainy, smartphone style
```

---

<a id="37-vintage-indoor-portrait"></a>
<a id="prompt-case-17"></a>
### Case 17: [Vintage Indoor Portrait](https://x.com/ZaraIrahh/status/2027233824262820027) (by [@ZaraIrahh](https://x.com/ZaraIrahh))

*Natural indoor portrait with vintage artwork and cozy aesthetic.*

<img alt="Vintage Indoor Portrait" width="400" src="https://pbs.twimg.com/media/HCIuaQWXAAAmt-Q.jpg" />

**Prompt:**

```
Portrait of a young woman with long wavy dark brown hair wearing a simple white short-sleeve dress, standing indoors beside a wall decorated with framed vintage artwork and a large framed mirror reflecting a white brick wall. She is slightly leaning back with her hands behind her, head tilted gently upward, giving a soft confident smile. Natural makeup, fair skin, soft ambient indoor lighting, cozy aesthetic interior, neutral tones, shallow depth of field, high detail, realistic photography, 50mm lens, vertical composition.
```

---

<a id="38-iphone-mirror-selfie"></a>
<a id="prompt-case-18"></a>
### Case 18: [iPhone Mirror Selfie](https://x.com/daaaaanc/status/2027272824218702093) (by [@daaaaanc](https://x.com/daaaaanc))

*Raw iPhone-style mirror selfie with technical camera specifications.*

<img alt="iPhone Mirror Selfie" width="400" src="https://pbs.twimg.com/media/HCJR4fQb0AAgwAQ.jpg" />

**Prompt:**

```
(9:16). Raw iPhone 17 Pro, 35mm, f/5.6 sharp, digital grain. Identity Lock Reference A: absolute facial/hair geometry inheritance. Bio-Fidelity: micro-pores, vellus hair, satin hydration, epidermal physics on décolletage. Expression Lock Reference B: mirror-selfie geometry, partially obscured face, neutral tension. Outfit: Technical long-sleeve black floral-lace maxi-dress, architectural sweetheart neckline, eyelash-lace trim, high-tensile nude underlay, red nails. Hyper-defined S-curve, 20% bust/waist-to-hip emphasis. Pose: standing frontal mirror-selfie holding beige smartphone with skin-on-object physics. Lighting: neutral indoor ambient, soft bedside lamp glow, ray-traced shadows. Environment: pixel-perfect arched gold-framed mirror, white wall, grey floor-to-ceiling drapes, dark wood nightstand.
```

---

<a id="4-panoramic-landscape"></a>
<a id="category-4"></a>

## 🏞️ Nano Banana 2 · Panoramic & Landscape

<a id="41-mars-rover-panorama"></a>
<a id="prompt-case-19"></a>
### Case 19: [Mars Rover Panorama](https://x.com/old_pgmrs_will/status/2027160553861558344) (by [@old_pgmrs_will](https://x.com/old_pgmrs_will))

*A 4:1 panoramic photo captured on Mars with Opportunity rover visible in frame.*

<img alt="Mars Rover Panorama" width="400" src="https://pbs.twimg.com/media/HCHrZQlaQAAE933.jpg" />

**Prompt:**

```
A 4:1 panoramic photo captured on Mars by NASA's Opportunity rover, showing a vast and towering Martian landscape stretching to the horizon, dramatic cliffs, rocky plains, layered red dust terrain, cinematic scale, ultra-detailed surface textures, natural sunlight, realistic atmospheric haze, with part of the Opportunity rover itself visible in the frame, including its solar panels and mast, as if reflected in or compositionally included within the shot, authentic space photography, scientifically plausible, high-resolution, stitched ultra-wide panoramic perspective, subtle edge curvature typical of rover panorama stitching, slight barrel distortion at the far edges, gently curved horizon from panoramic projection, expansive 160-degree field of view, immersive equirectangular-style panoramic rendering, ultra-wide lens feel, spatial compression and peripheral distortion characteristic of panoramic capture
```

---

<a id="42-balcony-river-view"></a>
<a id="prompt-case-20"></a>
### Case 20: [Balcony River View](https://x.com/NyaiiBubu/status/2027252130923577706) (by [@NyaiiBubu](https://x.com/NyaiiBubu))

*A simple phone panorama capturing a river view from a balcony.*

<img alt="Balcony River View" width="400" src="https://pbs.twimg.com/media/HCI_EBMasAAOUs0.jpg" />

**Prompt:**

```
A 4:1 panoramic photo I took on my phone show river view from my balcon.
```

---

<a id="43-jungle-cabin-sunset-panorama"></a>
<a id="prompt-case-21"></a>
### Case 21: [Jungle Cabin & Sunset Panorama](https://x.com/NanoBanana/status/2027062140419334147) (by [@NanoBanana](https://x.com/NanoBanana))

*Two panoramic prompts: lush jungle view and dramatic sunset with cirrocumulus clouds.*

<img alt="Jungle Cabin &amp; Sunset Panorama" width="400" src="https://pbs.twimg.com/media/HCGSBdkaoAAB3EG.jpg" />

**Prompt:**

```
1. A 4:1 panoramic photo I took on my phone, showing the luscious jungle view from my cabin
2. A 4:1 panoramic photo I took on my phone, showing the view from my apartment, when the sunset looked perfect with rows of deep red cirrocumulus
```

---

<a id="44-enceladus-ice-surface-panorama"></a>
<a id="prompt-case-22"></a>
### Case 22: [Enceladus Ice Surface Panorama](https://x.com/old_pgmrs_will/status/2027165993223757947) (by [@old_pgmrs_will](https://x.com/old_pgmrs_will))

*A scientifically plausible panorama from Saturn's moon Enceladus.*

<img alt="Enceladus Ice Surface Panorama" width="400" src="https://pbs.twimg.com/media/HCHwhsLbsAAF1sh.jpg" />

**Prompt:**

```
A 4:1 panoramic photo captured from the icy surface of Enceladus, showing a vast frozen landscape of bright fractured ice, crystalline ridges, shallow crevasses, and smooth snow-like plains under stark sunlight, with Saturn dominating the sky at enormous scale, its pale golden disk filling a large portion of the horizon, its rings clearly visible at a noticeable diagonal angle, appearing as a brilliant tilted arc sweeping across the sky, elegantly slanted rather than edge-on, revealing the layered structure and breadth of the rings, high contrast black space above, faint stars barely visible, cold bluish-white reflected light on the ice, subtle long shadows, scientifically plausible Saturn-system astronomy, authentic space photography, ultra-detailed surface textures, realistic exposure, natural wide panoramic distortion, stitched ultra-wide rover-style panorama, slight edge curvature, immersive 160-degree field of view, high-resolution
```

---

<a id="45-snow-leopard-at-dawn"></a>
<a id="prompt-case-23"></a>
### Case 23: [Snow Leopard at Dawn](https://x.com/daaaaanc/status/2027203679804428507) (by [@daaaaanc](https://x.com/daaaaanc))

*A hyper-realistic photograph of a snow leopard in the Himalayas at dawn.*

<img alt="Snow Leopard at Dawn" width="400" src="https://pbs.twimg.com/media/HCIS_qmbcAILOtX?format=jpg&name=large" />

**Prompt:**

```
A hyper-realistic photograph of a majestic snow leopard resting on a rocky outcrop in the Himalayas at dawn. The scene is bathed in the soft, blue light of early morning, with the first rays of the rising sun casting a gentle glow on the distant peaks. The snow leopard's thick, spotted coat is illuminated by the ambient light, creating a striking contrast against the rugged, snow-covered terrain. The atmosphere is serene yet powerful, evoking a sense of the raw beauty and majesty of the high mountains. The composition emphasizes the leopard's commanding presence, with the vast, untouched landscape serving as a dramatic backdrop. The lighting is soft and diffused, with a shallow depth of field that keeps the focus on the leopard while gently blurring the distant mountains. The overall mood is awe-inspiring and contemplative, capturing the essence of a rare and elusive predator in its natural habitat.
```

---

<a id="5-3d-diorama"></a>
<a id="category-5"></a>

## 🧊 Nano Banana 2 · 3D & Diorama

<a id="51-hyper-realistic-city-diorama"></a>
<a id="prompt-case-24"></a>
### Case 24: [Hyper-Realistic City Diorama](https://x.com/Sheldon056/status/2027239150966231299) (by [@Sheldon056](https://x.com/Sheldon056))

*3D square diorama with exposed soil cross-section and whimsical cityscape. 3D*

<img alt="Hyper-Realistic City Diorama" width="400" src="https://pbs.twimg.com/media/HCIzPxUbgAANsLz.jpg" />

**Prompt:**

```
Hyper-realistic 3D square diorama of [CITY], carved out with exposed soil cross-section beneath showing rocks, roots, and earth layers. Above: whimsical fairytale cityscape featuring iconic landmarks, architecture, and cultural elements of [CITY]. Modern white "CITY" label integrated naturally. Pure white studio background with soft natural lighting. DSLR photograph quality - crisp, vibrant, magical realism style. 1080x1080 dimensions.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="52-shanghai-bund-isometric"></a>
<a id="prompt-case-25"></a>
### Case 25: [Shanghai Bund Isometric](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-25) (by [@sen41742553](https://x.com/sen41742553))

*The title links to the archived catalog entry.*

*3D isometric micro-cityscape of Shanghai Bund with Chinese characters.*

<img alt="Shanghai Bund Isometric" width="400" src="https://pbs.twimg.com/media/HCI9uhzaQAAYAyS.jpg" />

**Prompt:**

```
3D isometric micro-cityscape of Shanghai Bund, miniature tilt-shift photography style, highly detailed architecture including Oriental Pearl Tower, soft studio lighting, clay and resin material, a large 3D stylized Chinese character "外滩" integrated into the city center
```

---

<a id="53-resident-evil-vibe-box"></a>
<a id="prompt-case-26"></a>
### Case 26: [Resident Evil Vibe Box](https://x.com/ImperfectEngel/status/2027214398473879613) (by [@ImperfectEngel](https://x.com/ImperfectEngel/status/2027214398473879613))

*Hyper-detailed 3D transparent glass cube with gaming horror immersion.*

<img alt="Resident Evil Vibe Box" width="400" src="https://pbs.twimg.com/media/HCIcwHabEAE3iNb.jpg" />

**Prompt:**

```
hyper-detailed 3D rendered transparent glass cube vibe box encapsulating intense Resident Evil Requiem PS5 gamer horror immersion, cubic enclosure with thick black metal frame etched in biohazard symbols and Raccoon City cracks, interior miniature dimly lit gamer den fused with Rhodes Hill Chronic Care Center decay: grimy cracked white tile walls dripping blood veins and flickering red "RESIDENT EVIL" holographic signs, rusted hospital gurneys as shelves holding zombie props, Leon and Grace figurines, scattered Monster cans and ammo clips.

Central high-end ergonomic gaming chair with a woman playing facing massive curved OLED screen blasting ray-traced 4K PS5 Pro gameplay: first-person Grace Ashcroft (blonde bob haircut, bloodied white tee, jeans) in zombie-overrun dark hospital corridor -- flickering fluorescent lights, blood-pooled checkered floors, lurching pale infected nurses clawing from shadows, flashlight beam casting dramatic orange volumetric god rays and long eerie shadows, rain hammering broken windows, distant groans.

PS5 console disc tray open with Requiem disc, glowing blue LED, DualSense controller mid-grip on desk with adaptive triggers, RGB strips pulsing crimson and sickly green under desk casting gore reflections, RE posters of Raccoon ruins peeling on walls, soundbar humming tense soundtrack, subtle fog spilling from vents, zombie handprints pressing against inner glass.

Atmosphere: moody low-key cinematic lighting from screen glow and emergency reds illuminating floating blood particles inside cube, hyper-realistic textures -- pores on mini Grace figurine, fabric tears, glossy blood slicks, controller wear
```

---

<a id="6-creative-artistic"></a>
<a id="category-6"></a>

## 🎨 Nano Banana 2 · Creative & Artistic

<a id="61-tourlitis-lighthouse-sketch"></a>
<a id="prompt-case-27"></a>
### Case 27: [Tourlitis Lighthouse Sketch](https://x.com/MadalynSklar/status/2027224942182297794) (by [@MadalynSklar](https://x.com/MadalynSklar))

*A colored pencil sketch of a real-world landmark.*

<img alt="Tourlitis Lighthouse Sketch" width="400" src="https://pbs.twimg.com/media/HCIlu4lXUAAfXXJ.jpg" />

**Prompt:**

```
An image of Tourlitis lighthouse in Greece in the style of a colored pencil sketch. Use real world knowledge. Only show the lighthouse. 1:1 aspect ratio
```

---

<a id="62-candid-flash-record-store"></a>
<a id="prompt-case-28"></a>
### Case 28: [Candid Flash Record Store](https://x.com/IslaSterling/status/2027176467403297157) (by [@IslaSterling](https://x.com/IslaSterling))

*A structured JSON prompt for candid flash photography in a vintage vinyl shop.*

<img alt="Candid Flash Record Store" width="400" src="https://pbs.twimg.com/media/HCH6P6Ua0AAn64H.jpg" />

**Prompt:**

```
{
  "prompt_description": {
    "type": "Candid flash photography",
    "subject": "Mogul resembling Kylie Jenner browsing in an underground record store",
    "celebrity_features": {
      "hair": "Effortless messy updo with thick face-framing strands falling loose",
      "expression": "Seductive, slightly annoyed over-the-shoulder glare directly at the lens",
      "outfit": "Oversized, faded vintage rock t-shirt worn as a dress, paired with slouchy thigh-high black leather boots",
      "makeup": "Flawless matte base, signature dark brown lip liner with clear gloss, sharp contour"
    },
    "environment": {
      "location": "Narrow, cluttered aisle of a dusty vintage vinyl shop",
      "setting": "Crouching low on a scuffed black-and-white checkerboard floor, one hand pulling a worn cardboard record sleeve from the bottom crate",
      "lighting": "High-contrast HDR lighting. A mix of moody, warm overhead incandescent bulbs and a bright neon purple sign off-camera casting a dramatic, colorful rim light on the side of her face and leather boots",
      "atmosphere": "Nostalgic, high-end grunge, hyper-detailed textures on the distressed cardboard sleeves and the glossy leather"
    },
    "framing": {
      "aspect_ratio": "Vertical 9:16",
      "angle": "High angle, looking steeply down the aisle at the crouching subject",
      "focus": "Tack sharp on the subject's face and the record in her hand, with the foreground and background crates falling into a deep blur"
    }
  }
}
```

---

<a id="63-margherita-pizza-ghibli-infographic"></a>
<a id="prompt-case-29"></a>
### Case 29: [Margherita Pizza Ghibli Infographic](https://x.com/azed_ai/status/2027140890247246017) (by [@azed_ai](https://x.com/azed_ai))

*A Studio Ghibli inspired pizza recipe infographic.*

<img alt="Margherita Pizza Ghibli Infographic" width="400" src="https://pbs.twimg.com/media/HCHZ46PbYAEHjPx.jpg" />

**Prompt:**

```
margherita pizza recipe infographic, Studio Ghibli inspired illustration, traditional Italian kitchen setting, warm golden sunset light, whole pizza in center with bubbling cheese, ingredients illustrated around in cute containers, dough ball, tomato sauce 150g, mozzarella 200g, fresh basil leaves, olive oil drizzle, handwritten notebook style labels, soft pastel tones, painterly textures, gentle steam and magical glow, whimsical cozy feeling, clean organized layout, readable text, high detail
```

---

<a id="64-cinematic-fashion-portrait-spanish"></a>
<a id="prompt-case-30"></a>
### Case 30: [Cinematic Fashion Portrait (Spanish)](https://x.com/Nona_xai/status/2024199202537079252) (by [@Nona_xai](https://x.com/Nona_xai))

*A hyper-realistic cinematic fashion portrait with dramatic red lighting — prompt in Spanish.*

<img alt="Cinematic Fashion Portrait (Spanish)" width="400" src="https://pbs.twimg.com/media/HBdmcARacAEO8gm.jpg" />

**Prompt:**

```
Un retrato de moda cinematográfico hiperrealista basado directamente en la foto subida.
Mantén a la misma persona, con los mismos rasgos faciales y proporciones que en la imagen.
Plano medio: el sujeto está sentado erguido, mirando de frente a la cámara, con la cabeza ligeramente inclinada hacia arriba.
Su cabello está despeinado de forma natural, pero sin ningún mechón cayendo sobre el rostro, logrando un aspecto relajado pero elegante.
Viste un atuendo de moda editorial moderno, elegante y contemporáneo.
Fondo negro profundo con iluminación cinematográfica roja intensa a ambos lados, creando un brillo lateral fuerte y una luz de contorno dramática alrededor de la cabeza y los hombros.
La iluminación es equilibrada y profesional, envolviendo el rostro y la parte superior del cuerpo para resaltar la textura de la piel, los detalles de la tela y los reflejos brillantes.
Composición cinematográfica: elegante, moderna, realista y vanguardista.
Parámetros de la toma: lente de 85 mm, apertura f/2, ISO 200, 1/200 s, enfoque nítido en el sujeto, fondo en contraste dramático profundo.
```

---

<a id="7-fashion-lifestyle"></a>
<a id="category-7"></a>

## 👗 Nano Banana 2 · Fashion & Lifestyle

<a id="71-hyper-realistic-crowd-composition"></a>
<a id="prompt-case-31"></a>
### Case 31: [Hyper-Realistic Crowd Composition](https://x.com/SebJefferies/status/1991531687147360728) (by [@SebJefferies](https://x.com/SebJefferies))

*Handling complex compositions with multiple famous faces and specific lighting.*

<img alt="Hyper-Realistic Crowd Composition" width="400" src="https://github.com/user-attachments/assets/3a056a8d-904e-4b3e-b0d2-b5122758b7f5" />

**Prompt:**

```
Create a hyper-realistic, ultra-sharp, full-color large-format image featuring a massive group of celebrities from different eras, all standing together in a single wide cinematic frame. The image must look like a perfectly photographed editorial cover with impeccable lighting, lifelike skin texture, micro-details of hair, pores, reflections, and fabric fibers.

GENERAL STYLE & MOOD: Photorealistic, 8k, shallow depth of field, soft natural fill light + strong golden rim light. High dynamic range, calibrated color grading. Skin tones perfectly accurate. Crisp fabric detail with individual threads visible. Balanced composition, slightly wide-angle lens (35mm), center-weighted. All celebrities interacting naturally, smiling, posing, or conversing. Minimal background noise, but with enough world-building to feel real.

THE ENVIRONMENT: A luxurious open-air rooftop terrace at sunset overlooking a modern city skyline. Elements include: Warm golden light wrapping around silhouettes. Polished marble.
```

---

<a id="72-2000s-mirror-selfie"></a>
<a id="prompt-case-32"></a>
### Case 32: [2000s Mirror Selfie](https://x.com/ZaraIrahh/status/1991681614368436468) (by [@ZaraIrahh](https://x.com/ZaraIrahh))

*A structured JSON prompt to generate an authentic early-2000s aesthetic.*

<img alt="2000s Mirror Selfie" width="300" height="400" src="https://github.com/user-attachments/assets/b71755dc-ff33-4872-8161-3f5066e0ccb6" />

**Prompt:**

```
Create a 2000s Mirror Selfie of yourself using Gemini Nano Banana.

{
  "subject": {
    "description": "A young woman taking a mirror selfie with very long voluminous dark waves and soft wispy bangs",
    "age": "young adult",
    "expression": "confident and slightly playful",
    "hair": {
      "color": "dark",
      "style": "very long, voluminous waves with soft wispy bangs"
    },
    "clothing": {
      "top": {
        "type": "fitted cropped t-shirt",
        "color": "cream white",
        "details": "features a large cute anime-style cat face graphic with big blue eyes, whiskers, and a small pink mouth"
      }
    },
    "face": {
      "preserve_original": true,
      "makeup": "natural glam makeup with soft pink dewy blush and glossy red pouty lips"
    }
  },
  "accessories": {
    "earrings": {
      "type": "gold geometric hoop earrings"
    },
    "jewelry": {
      "waistchain": "silver waistchain"
    },
    "device": {
      "type": "smartphone",
      "details": "patterned case"
    }
  },
  "photography": {
    "camera_style": "early-2000s digital camera aesthetic",
    "lighting": "harsh super-flash with bright blown-out highlights but subject still visible",
    "angle": "mirror selfie",
    "shot_type": "tight selfie composition",
    "texture": "subtle grain, retro highlights, V6 realism, crisp details, soft shadows"
  },
  "background": {
    "setting": "nostalgic early-2000s bedroom",
    "wall_color": "pastel tones",
    "elements": [
      "chunky wooden dresser",
      "CD player",
      "posters of 2000s pop icons",
      "hanging beaded door curtain",
      "cluttered vanity with lip glosses"
    ],
    "atmosphere": "authentic 2000s nostalgic vibe",
    "lighting": "retro"
  }
}
```

---

<a id="73-victorias-secret-style-photoshoot"></a>
<a id="prompt-case-33"></a>
### Case 33: [Victoria's Secret Style Photoshoot](https://x.com/NanoBanana_labs/status/1991947916479762788) (by [@NanoBanana_labs](https://x.com/NanoBanana_labs))

*High-glamour backstage-style fashion photography with intricate details.*

<img alt="Victoria&#x27;s Secret Style Photoshoot" width="300" height="400" src="https://github.com/user-attachments/assets/963c0a46-cf86-4604-8782-524b94afc51d" />

**Prompt:**

```
Create a glamorous photoshoot in the style of Victoria's Secret. A young woman attached in the uploaded reference image ( Keep the face of the person 100% accurate from the reference image ) stands almost sideways, slightly bent forward, during the final preparation for the show. Makeup artists apply lipstick to her (only her hands are visible in the frame). She is wearing a corset decorated with beaded embroidery and crystals with a short fluffy skirt, as well as large feather wings. The image has a "backstage" effect.

The background is a darkly lit room, probably under the podium. The main emphasis is on the girl's face and the details of her costume. Emphasize the expressiveness of the gaze and the luxurious look of the outfit. The photo is lit by a flash from the camera, which emphasizes the shine of the beads and crystals on the corset, as well as the girl's shiny skin. Victoria's Secret style: sensuality, luxury, glamour. Very detailed. Important: do not change the face.
```

---

<a id="74-1990s-camera-style-portrait"></a>
<a id="prompt-case-34"></a>
### Case 34: [1990s Camera Style Portrait](https://x.com/kingofdairyque/status/1991780760030961768) (by [@kingofdairyque](https://x.com/kingofdairyque))

*Replicate specific film textures, flash photography, and era-specific atmosphere.*

<img alt="1990s Camera Style Portrait" width="400" src="https://github.com/user-attachments/assets/eca5066b-1bf6-4a97-8b81-63e9e7435050" />

**Prompt:**

```
Without changing her original face, create a portrait of a beautiful young woman with porcelain-white skin, captured with a 1990s-style camera using a direct front flash. Her messy dark brown hair is tied up, posing with a calm yet playful smile. She wears a modern oversized cream sweater. The background is a dark white wall covered with aesthetic magazine posters and stickers, evoking a cozy bedroom or personal room atmosphere under dim lighting. The 35mm lens flash creates a nostalgic glow.
```

---

<a id="75-professional-headshot-creator"></a>
<a id="prompt-case-35"></a>
### Case 35: [Professional Headshot Creator](https://x.com/PavolRusnak/status/1994097306526994558) (by [@PavolRusnak](https://x.com/PavolRusnak))

*Create a professional profile photo from a selfie.*

<img alt="Professional Headshot Creator" width="400" src="https://pbs.twimg.com/media/G6x00O_XIAASY0r?format=jpg&name=900x900" />

**Prompt:**

```
"A professional, high-resolution profile photo, maintaining the exact facial structure, identity, and key features of the person in the input image. The subject is framed from the chest up, with ample headroom. The person looks directly at the camera. They are styled for a professional photo studio shoot, wearing a premium smart casual blazer in a subtle charcoal gray. The background is a solid '#562226' neutral studio color. Shot from a high angle with bright and airy soft, diffused studio lighting, gently illuminating the face and creating a subtle catchlight in the eyes, conveying a sense of clarity. Captured on an 85mm f/1.8 lens with a shallow depth of field, exquisite focus on the eyes, and beautiful, soft bokeh. Observe crisp detail on the fabric texture of the blazer, individual strands of hair, and natural, realistic skin texture. The atmosphere exudes confidence, professionalism, and approachability. Clean and bright cinematic color grading with subtle warmth and balanced tones, ensuring a polished and contemporary feel."
```

---

<a id="76-fisheye-movie-character-selfie"></a>
<a id="prompt-case-36"></a>
### Case 36: [Fisheye Movie Character Selfie](https://x.com/Arminn_Ai/status/1996285140893622391) (by [@Arminn_Ai](https://x.com/Arminn_Ai))

*A 360-degree selfie with movie characters using fisheye lens.*

<img alt="Fisheye Movie Character Selfie" width="400" src="https://pbs.twimg.com/media/G7Q6stnXIAAe7Vz?format=jpg&name=small" />

**Prompt:**

```
A film-like fisheye wide-angle 360-degree selfie without any camera or phone visible in the subject's hands. A real and exaggerated selfie of [person from uploaded image] with [CHARACTERS]. They are making faces at the camera.

(more detailed version)
A hyper-realistic fisheye wide-angle selfie, captured with a vintage 35mm fisheye lens creating heavy barrel distortion. without any camera or phone visible in the subject's hands.
Subject & Action: A close-up, distorted group photo featuring [Person From Uploaded Image] taking selfie with [CHARACTERS]. Everyone is making wild, exaggerated faces, squinting slightly from the flash.
Lighting & Texture: Harsh, direct on-camera flash lighting that creates hard shadows behind the subjects. Authentic film grain, slight motion blur on the edges, and chromatic aberration. It looks like a candid, amateur snapshot as if captured during a chaotic behind-the-scenes moment, not a studio photo.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="77-character-consistency-selfie"></a>
<a id="prompt-case-37"></a>
### Case 37: [Character Consistency Selfie](https://x.com/rohanpaul_ai/status/1995641282056925680) (by [@rohanpaul_ai](https://x.com/rohanpaul_ai))

*Take a selfie with a movie character while preserving your features.*

<img alt="Character Consistency Selfie" width="400" src="https://pbs.twimg.com/media/G7HwgjGaYAAgJ67?format=jpg&name=small" />

**Prompt:**

```
"I'm taking a selfie with [movie character] on the set of [movie name].

Keep the person exactly as shown in the reference image with 100% identical facial features, bone structure, skin tone, facial expression, pose, and appearance. 1:1 aspect ratio, 4K detail."
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="78-museum-art-exhibition-selfie"></a>
<a id="prompt-case-38"></a>
### Case 38: [Museum Art Exhibition Selfie](https://x.com/brad_zhang2024/status/1996072707348201827) (by [@brad_zhang2024](https://x.com/brad_zhang2024/status/1996072707348201827))

*A commercial-grade photo with a classical oil painting version of yourself.*

<img alt="Museum Art Exhibition Selfie" width="400" src="https://pbs.twimg.com/media/G7N2KUIbMAAspf6?format=jpg&name=900x900" />

**Prompt:**

```
A commercial grade photograph of [uploaded reference image] posing inside a high-end museum exhibition space.
[the character Source: Based strictly on the uploaded reference image.
Behind them hangs a large, ornate framed classical oil painting.

The painting depicts the same person but rendered in a rich,
traditional oil painting style with thick, visible impasto brushstrokes, deep textures, and rich color palettes on canvas.
Gallery spotlights hit the textured paint surface.
Masterpiece, ultra-detailed, cinematic lighting, strong contrast, dramatic shadows, 8K UHD, highly detailed textures
, professional photography.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="79-compact-camera-screen-display"></a>
<a id="prompt-case-39"></a>
### Case 39: [Compact Camera Screen Display](https://x.com/kingofdairyque/status/1996033217795903655) (by [@kingofdairyque](https://x.com/kingofdairyque))

*A photo displayed on a compact digital camera screen with nostalgic aesthetic.*

<img alt="Compact Camera Screen Display" width="400" src="https://pbs.twimg.com/media/G7NVohbbgAcUFBe?format=jpg&name=900x900" />

**Prompt:**

```
Use facial feature of attached photo. A close-up shot of a young woman displayed on the screen of a compact Canon digital camera. The camera body surrounds the image with its buttons, dials, and textured surface visible, including the FUNC/SET wheel, DISP button, and the "IMAGE STABILIZER" label along the side. The photo on the screen shows the woman indoors at night, illuminated by a bright built-in flash that creates sharp highlights on her face and hair. She has long dark hair falling across part of her face in loose strands, with a soft, slightly open-lip expression. The flash accentuates her features against a dim, cluttered kitchen background with appliances, shelves, and metallic surfaces softly blurred. The mood is candid, raw, nostalgic, and reminiscent of early 2000s digital camera snapshots. Colors are slightly muted with cool undertones, strong flash contrast, and natural grain from the display. No text, no logos inside the photo preview itself.

Scale ratio: 4:5 vertical

Camera: compact digital camera simulation
Lens: equivalent to 28–35mm
Aperture: f/2.8
ISO: 400
Shutter speed: 1/60 with flash
White balance: auto flash
Lighting: harsh direct flash on subject, ambient low light in the background
Color grading: nostalgic digital-camera tones, high contrast flash, subtle display grain, authentic screen glow.
```

---

<a id="710-magazine-cover-portrait"></a>
<a id="prompt-case-40"></a>
### Case 40: [Magazine Cover Portrait](https://x.com/NanoBanana/status/1996262496802361675) (by [@NanoBanana](https://x.com/NanoBanana))

*Create a glossy magazine cover with dynamic portrait.*

<img alt="Magazine Cover Portrait" width="400" src="https://pbs.twimg.com/media/G7QmCFcXoAAwaet?format=jpg&name=large" />

**Prompt:**

```
A photo of a glossy magazine cover, the cover has the large bold words "Nano Banana Pro". The text is in a serif font, black on white, and fills the view. No other text.

In front of the text there is a dynamic portrait of a person in green and banana yellow colored high-end fashion.

Put the issue number and today's date in the corner along with a barcode and a price. The magazine is on a white shelf against a wall.
```

---

<a id="711-portrait-with-puppy-in-snow"></a>
<a id="prompt-case-41"></a>
### Case 41: [Portrait with Puppy in Snow](https://x.com/ZaraIrahh/status/1993560252319776812) (by [@ZaraIrahh](https://x.com/ZaraIrahh))

*Create a winter portrait with a puppy while preserving facial features.*

<img alt="Portrait with Puppy in Snow" width="400" src="https://pbs.twimg.com/media/G6qMd2abwAA-hAi?format=jpg&name=900x900" />

**Prompt:**

```
{
  "image_description": {
    "subject": {
      "face": {
        "preserve_original": true,
        "reference_match": true,
        "description": "The girl's facial features, expression, and identity must remain exactly the same as the reference image."
      },
      "girl": {
        "age": "young",
        "hair": "long, wavy brown hair",
        "expression": "puckering her lips toward the camera",
        "clothing": "black hooded sweatshirt"
      },
      "puppy": {
        "type": "small white puppy",
        "eyes": "light blue",
        "expression": "calm, looking forward"
      }
    },
    "environment": {
      "setting": "outdoors in a winter scene",
      "elements": [
        "snow covering the ground",
        "bare trees in the background",
        "blurred silver car behind the girl"
      ],
      "sky": "clear light blue sky"
    },
    "mood": "cute, natural, winter outdoor moment",
    "camera_style": "soft depth of field, natural daylight, subtle winter tones"
  }
}
```

---

<a id="8-text-typography"></a>
<a id="category-8"></a>

## 🔤 Nano Banana 2 · Text & Typography

<a id="81-star-wars-wheres-waldo"></a>
<a id="prompt-case-42"></a>
### Case 42: [Star Wars "Where's Waldo"](https://x.com/creacas/status/1991585587548348513) (by [@creacas](https://x.com/creacas))

*A complex prompt testing dense crowds and specific character recognition.*

<img alt="Star Wars &quot;Where&#x27;s Waldo&quot;" width="400" src="https://github.com/user-attachments/assets/439317c2-4be8-4b28-803f-36427ecca31e" />

**Prompt:**

```
A where is waldo image showing all Star Wars characters on Tatooine

First one to pull this off. First take. Even Waldo is there.
```

---

<a id="82-aging-through-the-years"></a>
<a id="prompt-case-43"></a>
### Case 43: [Aging Through the Years](https://x.com/dr_cintas/status/1991888364099035581) (by [@dr_cintas](https://x.com/dr_cintas))

*Demonstrates temporal consistency and aging effects on a single subject.*

<img alt="Aging Through the Years" width="400" src="https://github.com/user-attachments/assets/74fced67-0715-46d3-b788-d9ed9e98873b" />

**Prompt:**

```
"Generate the holiday photo of this person through the ages up to 80 years old"
```

---

<a id="83-recursive-visuals"></a>
<a id="prompt-case-44"></a>
### Case 44: [Recursive Visuals](https://x.com/venturetwins/status/1993174445515772086) (by [@venturetwins](https://x.com/venturetwins))

*Demonstrates the model's ability to handle infinite loop logic (Droste effect).*

<img alt="Recursive Visuals" width="400" src="https://github.com/user-attachments/assets/f7ef5a84-e2bf-4d4e-a93e-38a23a21b9ef" />

**Prompt:**

```
recursive image of an orange cat sitting in an office chair holding up an iPad. On the iPad is the same cat in the same scene holding up the same iPad. Repeated on each iPad.
```

---

<a id="84-coordinate-visualization"></a>
<a id="prompt-case-45"></a>
### Case 45: [Coordinate Visualization](https://replicate.com/) (by [@Replicate](https://replicate.com/))

*Generates a specific location and time based purely on coordinates.*

<img alt="Coordinate Visualization" width="400" src="https://github.com/user-attachments/assets/8629b88a-b872-43e2-a19e-855542702ac2" />

**Prompt:**

```
35.6586° N, 139.7454° E at 19:00
```

---

<a id="85-conceptual-visualization"></a>
<a id="prompt-case-46"></a>
### Case 46: [Conceptual Visualization](https://replicate.com/) (by [@Replicate](https://replicate.com/))

*Interpretative rendering of how engineers visualize a landmark.*

<img alt="Conceptual Visualization" width="400" src="https://github.com/user-attachments/assets/761380fe-0850-49e2-8589-797f10b7cb8d" />

**Prompt:**

```
How engineers see the San Francisco Bridge
```

---

<a id="86-literal-interpretation"></a>
<a id="prompt-case-47"></a>
### Case 47: [Literal Interpretation](https://replicate.com/) (by [@Replicate](https://replicate.com/))

*Interprets a filename as a visual subject.*

<img alt="Literal Interpretation" width="400" src="https://replicate.delivery/xezq/piAS0s9DshbqMFXJvIfw9feWaEaNsejlRifhVgMSflvZJzzaF/tmp3u2ym4f_.jpeg" />

**Prompt:**

```
rare.jpg
```

---

<a id="87-multi-subject-compositing"></a>
<a id="prompt-case-48"></a>
### Case 48: [Multi-Subject Compositing](https://replicate.com/) (by [@Replicate](https://replicate.com/))

*Combines multiple input portraits into a single cohesive group photo.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="100" src="https://replicate.delivery/pbxt/O61OKYNMCfhPTvuTf6SdRVwNlIpoKMeQPQw5WygFtvDwhWgh/guy.webp" /> <img alt="Inputs" width="100" src="https://replicate.delivery/pbxt/O61OK9ETMHHJO5m0qlCkGLhr5lcmbZ08U42C8PWLd4uszDQr/bob-ross.png" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br><img alt="Multi-Subject Compositing" width="400" src="https://github.com/user-attachments/assets/54e2a2eb-1ab4-4f2b-86a2-7a59856e615f" /></td>
</tr>
</table>

**Prompt:**

```
an office team photo, everyone making a silly face
```

---

<a id="88-whiteboard-marker-art"></a>
<a id="prompt-case-49"></a>
### Case 49: [Whiteboard Marker Art](https://x.com/nicdunz/status/1991556910106177849) (by [@nicdunz](https://x.com/nicdunz))

*Simulating specific drawing media on glass textures.*

<img alt="Whiteboard Marker Art" width="400" src="https://github.com/user-attachments/assets/b399c4d9-151b-4e15-9a40-f092f7a892b9" />

**Prompt:**

```
Create a photo of vagabonds musashi praying drawn on a glass whiteboard in a slightly faded green marker
```

---

<a id="89-split-view-3d-render"></a>
<a id="prompt-case-50"></a>
### Case 50: [Split View 3D Render](https://x.com/michalmalewicz/status/1995910758169752059) (by [@michalmalewicz](https://x.com/michalmalewicz))

*Create a 3D render with realistic left half and wireframe right half.*

<img alt="Split View 3D Render" width="400" src="https://pbs.twimg.com/media/G7LmGCQWYAAfp47?format=jpg&name=small" />

**Prompt:**

```
Create a high-quality, realistic 3D render of exactly one instance of the object: [Orange iPhone 17 Pro].
The object must float freely in mid-air and be gently tilted and rotated in 3D space (not front-facing).
Use a soft, minimalist dark background in a clean 1080×1080 composition.
Left Half — Full Realism
The left half of the object should appear exactly as it looks in real life
— accurate materials, colors, textures, reflections, and proportions.
This half must be completely opaque with no transparency and no wireframe overlay.
No soft transition, no fading, no blending.
Right Half — Hard Cut Wireframe Interior
The right half must switch cleanly to a wireframe interior diagram.
The boundary between the two halves must be a perfectly vertical, perfectly sharp, crisp cut line, stretching straight from the top edge to the bottom edge of the object.
No diagonal edges, no curved slicing, no gradient.
The wireframe must use only two line colors:
Primary: white (≈80% of all lines)
Secondary: a color sampled from the dominant color of the realistic half (<20% of lines)
The wireframe lines must be thin, precise, aligned, and engineering-style.
Every wireframe component must perfectly match the geometry of the object.
Strict Single-Object Rule
Render only ONE object in the entire frame. Render only one physical object.
Do NOT show a second object from any angle.
The object must appear alone, floating.
Pose & Lighting:
Apply a natural, subtle tilt + rotation in 3D to make it look like a floating product visualization.
Use soft, neutral global illumination and no shadows under the object.
No extra props, no text, no labels unless explicitly requested.
```

---

<a id="810-usa-3d-diorama-with-landmarks"></a>
<a id="prompt-case-51"></a>
### Case 51: [USA 3D Diorama with Landmarks](https://x.com/DataExec/status/1995876348879937648) (by [@DataExec](https://x.com/DataExec))

*Create an isometric 3D diorama of US landmarks.*

<img alt="USA 3D Diorama with Landmarks" width="400" src="https://pbs.twimg.com/media/G7LGpq0XAAAxcIP?format=jpg&name=medium" />

**Prompt:**

```
Create a high-detail 3D isometric diorama of the entire United States, where each state is represented as its own miniature platform. Inside each state, place a stylized, small-scale 3D model of that state's most iconic landmark. Use the same visual style as a cute, polished 3D city diorama: soft pastel colors, clean materials, smooth rounded forms, gentle shadows, and subtle reflections. Each landmark should look like a miniature model, charming, simplified, but clearly recognizable. Arrange the states in accurate geographical layout, with consistent lighting and perspective. Include state labels and landmark labels in a clean, modern font, floating above or near each model.
```

---

<a id="811-us-map-made-of-famous-foods"></a>
<a id="prompt-case-52"></a>
### Case 52: [US Map Made of Famous Foods](https://x.com/emollick/status/1995720976068137048) (by [@emollick](https://x.com/emollick))

*Create a map of US states made of their most famous food.*

<img alt="US Map Made of Famous Foods" width="400" src="https://pbs.twimg.com/media/G7I5dbiWwAAYOox?format=jpg&name=medium" />

**Prompt:**

```
create a map of the US where every state is made out of its most famous food (the states should actually look like they are made of the food, not a picture of the food). Check carefully to make sure each state is right.
```

---

<a id="812-citys-tallest-buildings-3d-view"></a>
<a id="prompt-case-53"></a>
### Case 53: [City's Tallest Buildings 3D View](https://x.com/michalmalewicz/status/1995532450861080956) (by [@michalmalewicz](https://x.com/michalmalewicz))

*Create a miniature 3D cartoon view of a city's tallest buildings.*

<img alt="City&#x27;s Tallest Buildings 3D View" width="400" src="https://pbs.twimg.com/media/G7GOJ7WW4AAEsNE?format=jpg&name=small" />

**Prompt:**

```
Present a clear, side miniature 3D cartoon view of [YOUR CITY] tallest buildings. Use minimal textures with realistic materials and soft, lifelike lighting and shadows. Use a clean, minimalistic composition showing exactly the three tallest buildings in Sopot, arranged from LEFT to RIGHT in STRICT descending height order. The tallest must appear visibly tallest, the second must be clearly shorter than the first, and the third must be clearly shorter than the second.
All buildings must follow accurate relative proportions: if a building is taller in real life, it MUST be taller in the image by the same approximate ratio. No building may be visually stretched or compressed.
Each building should stand separately on a thin, simple ceramic base. Below each base, centered text should display:
Height in meters — semibold sans-serif, medium size
Year built — lighter-weight sans-serif, smaller size, directly beneath the height text
Provide consistent padding, spacing, leading, and kerning. Write "YOUR CITY NAME" centered above the buildings, using a medium-sized sans-serif font.
No building top should overlap or touch the text above. Use accurate architectural proportions based on real-world references. Maintain consistent camera angle and identical scale for each building model.
No forced perspective. Use straight-on orthographic-style rendering. Do not exaggerate or stylize size differences beyond proportional accuracy.

Use a square 1080×1080 composition. Use a clean, neutral background. Ensure no extra objects are present.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="813-3d-isometric-home-office"></a>
<a id="prompt-case-54"></a>
### Case 54: [3D Isometric Home Office](https://x.com/dotey/status/1995944319677554985) (by [@dotey](https://x.com/dotey))

*Create a 3D isometric view of a home office. 3D*

<img alt="3D Isometric Home Office" width="400" src="https://pbs.twimg.com/media/G7MEwTWWEAA1DkO?format=jpg&name=medium" />

**Prompt:**

```
Based on you know about me, generate a 3D isometric colored illustration of me working from home, filled with various interior details. The visual style should be rounded, polished, and playful. --ar 1:1

[Additional details: a bichon frise and 3 monitors]
```

---

<a id="814-emoji-combination"></a>
<a id="prompt-case-55"></a>
### Case 55: [Emoji Combination](https://x.com/NanoBanana/status/1996193397913317384) (by [@NanoBanana](https://x.com/NanoBanana))

*Combine emojis in a Google-style design.*

<img alt="Emoji Combination" width="400" src="https://pbs.twimg.com/media/G7PmjRBXgAAVKXd?format=jpg&name=medium" />

**Prompt:**

```
combine these emojis: 🍌 + 😎, on a white background as a google emoji design
```

---

<a id="815-torn-paper-art-effect"></a>
<a id="prompt-case-56"></a>
### Case 56: [Torn Paper Art Effect](https://x.com/munou_ac/status/1996129537806213597) (by [@munou_ac](https://x.com/munou_ac))

*Add torn paper effect to specific areas of an image.*

<img alt="Torn Paper Art Effect" width="400" src="https://pbs.twimg.com/media/G7OpzpjbAAArAAS?format=jpg&name=900x900" />

**Prompt:**

```
task: "edit-image: add widened torn-paper layered effect"

base_image:
  use_reference_image: true
  preserve_everything:
    - character identity
    - facial features and expression
    - hairstyle and anatomy
    - outfit design and colors
    - background, lighting, composition
    - overall art style

rules:
  - Only modify the torn-paper interior areas.
  - Do not change pose, anatomy, proportions, clothing details, shading, or scene elements.

effects:
  - effect: "torn-paper-reveal"
    placement: "across chest height"
    description:
      - Add a wide, natural horizontal tear across the chest area.
      - The torn interior uses the style defined in `interior_style`.

  - effect: "torn-paper-reveal"
    placement: "lower abdomen height"
    description:
      - Add a wide horizontal tear across the lower abdomen.
      - The torn interior uses the style defined in `interior_style`.

interior_style:
  mode: "line-art"

  style_settings:
    line-art:
      palette: "monochrome"
      line_quality: "clean, crisp"
      paper: "notebook paper with subtle ruled lines"

    watercolor:
      palette: "soft transparent pigments"
      blending: "smooth bleeding"
      edges: "soft contours"
      paper: "watercolor paper texture"

    pencil-drawing:
      graphite_texture: "visible pencil grain"
      shading: "smooth gradients"
      line_quality: "mixed sharp and soft"
      tone: "gray-scale"
      paper: "notebook paper with faint ruled lines"
```

---

<a id="816-floating-country-island-diorama"></a>
<a id="prompt-case-57"></a>
### Case 57: [Floating Country Island Diorama](https://x.com/TechieBySA/status/1999110884879221052) (by [@TechieBySA](https://x.com/TechieBySA))

*A hyper-realistic floating miniature island shaped like a specific country.*

<img alt="Floating Country Island Diorama" width="400" src="https://pbs.twimg.com/media/G75EwP0WkAEpIbm?format=jpg&name=medium" />

**Prompt:**

```
Create an ultra-HD, hyper-realistic digital poster of a floating miniature island shaped like [COUNTRY], resting on white clouds in the sky. Blend iconic landmarks, natural landscapes (like forests, mountains, or beaches), and cultural elements unique to [COUNTRY]. Carve "[COUNTRY]" into the terrain using large white 3D letters. Add artistic details like birds (native to [COUNTRY]), cinematic lighting, vivid colors, aerial perspective, and sun reflections to enhance realism. Ultra-quality, 4K+ resolution. 1080x1080 format.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="817-miniature-swimming-pool-diorama"></a>
<a id="prompt-case-58"></a>
### Case 58: [Miniature Swimming Pool Diorama](https://x.com/Salmaaboukarr/status/1998394870759567373) (by [@Salmaaboukarr](https://x.com/Salmaaboukarr))

*Surreal miniature-world collage poster featuring a container as a swimming pool.*

<img alt="Miniature Swimming Pool Diorama" width="400" src="https://pbs.twimg.com/media/G7u3urdXEAA3R5K?format=jpg&name=small" />

**Prompt:**

```
Surreal miniature-world collage poster featuring an oversized open blue Nivea-style tin repurposed as a whimsical swimming pool filled with glossy white "cream-water." 
Tiny sunbathers float in pastel swim rings, lounge on miniature deck chairs, and slide into the cream pool from a small blue slide.
The background is a soft, warm, lightly textured countertop surface subtle marble or matte stone, evenly lit, no heavy veins or visual noise. 
Keep the scene grounded with soft shadows beneath props and figures.
Surrounding the tin, keep the playful diorama elements: a small wooden deck with micro figures, pastel umbrellas, lounge chairs, and compact handcrafted accessories. Maintain the hovering pastel inflatables and plush cloud-like shapes, but ensure they feel like stylised decorative objects staged above the countertop 
Preserve the soft, high-saturation, toy-like aesthetic with plush textures, pastel gradients, and gentle lighting.
```

---

<a id="818-christmas-ornament-3d-character"></a>
<a id="prompt-case-59"></a>
### Case 59: [Christmas Ornament 3D Character](https://x.com/CharaspowerAI/status/1998432458941858282) (by [@CharaspowerAI](https://x.com/CharaspowerAI))

*Transform yourself into a cute 3D character inside a Christmas ornament.*

<img alt="Christmas Ornament 3D Character" width="400" src="https://pbs.twimg.com/media/G7vbusrWUAA8omH?format=jpg&name=large" />

**Prompt:**

```
A transparent Christmas bauble hanging by a red ribbon. Inside, a tiny diorama of the person from the reference reimagined as a cute 3d chibi character. He works at a mini futuristic AI desk with three glowing holo-screens showing neural networks and code. Add tiny plants, a mini coffee cup, soft desk lighting, floating UI icons, and snow-glitter at the base. Warm magical Christmas glow, cinematic reflections on glass, cozy high-end diorama aesthetic.

Cinematic lighting, shallow depth of field, soft reflections on the glass, ultra-polished materials, high detail, festive Christmas atmosphere. Whimsical, premium, and heartwarming.
```

---

<a id="819-ironing-out-wrinkles"></a>
<a id="prompt-case-60"></a>
### Case 60: [Ironing Out Wrinkles](https://x.com/egeberkina/status/1997061102237049047) (by [@egeberkina](https://x.com/egeberkina))

*A surreal take on anti-aging with a miniature iron smoothing out wrinkles.*

<img alt="Ironing Out Wrinkles" width="400" src="https://pbs.twimg.com/media/G7b8YyVXQAALtxS?format=jpg&name=large" />

**Prompt:**

```
{
  "prompt": "An award-winning, hyper-realist macro photograph in the style of high-concept editorial art. The image features an extreme close-up of an elderly woman's eye and cheekbone. A miniature, toy-like white and blue clothes iron is positioned on her skin, actively pressing down and ironing out deep wrinkles and crow's feet, leaving a streak of unnaturally smooth skin in its wake. A thin white cord trails organically across the texture of her face. The image demands microscopic clarity, capturing mascara clumps, skin pores, and vellus hairs. The lighting is an unforgiving, high-contrast hard flash typical of avant-garde fashion photography.",
  "subject_details": {
    "main_subject": "Elderly woman's face (Macro topography of aging skin)",
    "object": "Miniature white and blue iron with realistic plastic textures and a trailing cord",
    "action": "The iron is creating a visible, flattened path through the wrinkles"
  },
  "artistic_style": {
    "genre": ["Contemporary Pop-Surrealism", "Satirical Editorial", "Visual Metaphor"],
    "aesthetic": ["Maurizio Cattelan style", "Vivid Color", "Commercial Kitsch", "Tactile Realism"],
    "lighting": "Studio Ring Flash, High-Key, Hard Shadows, Glossy finish"
  },
  "technical_specs": {
    "camera": "Hasselblad H6D-100c",
    "lens": "Macro 120mm f/4",
    "film_stock": "Kodak Ektar 100",
    "resolution": "8k, Unsplash award winner"
  },
  "mood": "Provocative, satirical, disturbingly pristine, humorous yet critical"
}
```

---

<a id="820-perfectly-isometric-photography"></a>
<a id="prompt-case-61"></a>
### Case 61: [Perfectly Isometric Photography](https://x.com/NanoBanana/status/1998085942201163905) (by [@NanoBanana](https://x.com/NanoBanana))

*Create a captured photo that just happens to be perfectly isometric.*

<img alt="Perfectly Isometric Photography" width="400" src="https://pbs.twimg.com/media/G7qgKDPX0AAEGS9?format=jpg&name=small" />

**Prompt:**

```
Make a photo that is perfectly isometric. It is not a miniature, it is a captured photo that just happened to be perfectly isometric. It is a photo of [subject].
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="9-photo-editing-restoration"></a>
<a id="category-9"></a>

## 🛠️ Nano Banana 2 · Photo Editing & Restoration

<a id="91-shop-window-cartoon-reflection"></a>
<a id="prompt-case-62"></a>
### Case 62: [Shop Window Cartoon Reflection](https://x.com/xmiiru_/status/1997182817235583293) (by [@xmiiru_](https://x.com/xmiiru_))

*Create a photograph of a person next to a shop window showing their cartoon version.*

<img alt="Shop Window Cartoon Reflection" width="400" src="https://pbs.twimg.com/media/G7drMCfXkAAN3w0?format=jpg&name=large" />

**Prompt:**

```
{
  "PROMPT": "Create a bright, high-end street-fashion photograph of the woman from the reference image, keeping her face, hair, body & outfit exactly the same. She stands outside a luxury toy-shop window, gently touching the glass. Inside the window display, place a full-height cartoon-style doll designed to resemble her—same features, hair, and outfit—transformed into a cute, big-eyed, stylized animated character. Crisp lighting, premium street-fashion look, realistic reflections, face unchanged.",
  "settings": {
    "style": "high-end street fashion",
    "lighting": "crisp and bright",
    "environment": "outside luxury toy-shop window",
    "subject": "woman from reference image",
    "focus": ["face", "hair", "body", "outfit"],
    "additional_elements": [
      {
        "type": "doll",
        "style": "cartoon-style, big-eyed, stylized",
        "location": "inside window display",
        "resemblance": "exact features, hair, outfit of woman"
      }
    ],
    "reflections": "realistic",
    "photorealism": true
  }
}
```

---

<a id="92-urban-3d-led-display"></a>
<a id="prompt-case-63"></a>
### Case 63: [Urban 3D LED Display](https://x.com/dotey/status/1997574511705657772) (by [@dotey](https://x.com/dotey))

*Create a scene with a large L-shaped 3D LED screen in an urban environment.*

<img alt="Urban 3D LED Display" width="400" src="https://pbs.twimg.com/media/G7jPBxmXwAA7igN?format=jpg&name=small" />

**Prompt:**

```
An enormous L-shaped glasses-free 3D LED screen situated prominently at a bustling urban intersection, designed in an iconic architectural style reminiscent of Shinjuku in Tokyo or Taikoo Li in Chengdu. The screen displays a captivating glasses-free 3D animation featuring [scene description]. The characters and objects possess striking depth and appear to break through the screen's boundaries, extending outward or floating vividly in mid-air. Under realistic daylight conditions, these elements cast lifelike shadows onto the screen's surface and surrounding buildings. Rich in intricate detail and vibrant colors, the animation seamlessly integrates with the urban setting and the bright sky overhead.

----
scene description: 
[An adorable giant kitten playfully paws at passing pedestrians, its fluffy paws and curious face extending realistically into the space around the screen.]
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="93-smart-outpainting"></a>
<a id="prompt-case-64"></a>
### Case 64: [Smart Outpainting](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Expands image ratios by intelligently generating matching scenery.*

<img alt="Smart Outpainting" width="400" src="https://github.com/user-attachments/assets/cc8c4e87-fe0f-4b8a-a610-a6d55ed0294c" />

**Prompt:**

```
Zoom out and expand this image to a 16:9 aspect ratio (computer wallpaper size). Context Awareness : Seamlessly extend the scenery on both left and right sides. Match the original lighting, weather, and texture perfectly. Logical Completion : If there are cut-off objects (like a shoulder, a tree branch, or a building edge) on the borders, complete them naturally based on logical inference. Do not distort the original center image.
```

---

<a id="94-smart-crowd-removal"></a>
<a id="prompt-case-65"></a>
### Case 65: [Smart Crowd Removal](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Removes unwanted people from backgrounds and fills with logical textures.*

<img alt="Smart Crowd Removal" width="400" src="https://github.com/user-attachments/assets/bade2fb0-f7d8-4435-91d4-ad0b41819c9b" />

**Prompt:**

```
Remove all the tourists/people in the background behind the main subject. Intelligent Fill : Replace them with realistic background elements that logically fit the scene (e.g., extend the cobblestone pavement, empty park benches, or grass textures). Consistency : Ensure no blurry artifacts or 'smudges' remain. The filled area must have the same grain, focus depth, and lighting as the rest of the photo.
```

---

<a id="95-face-detection-cctv-simulation"></a>
<a id="prompt-case-66"></a>
### Case 66: [Face Detection CCTV Simulation](https://x.com/egeberkina/status/1994804061024010628) (by [@egeberkina](https://x.com/egeberkina))

*Create a high angle CCTV surveillance shot with face detection.*

<img alt="Face Detection CCTV Simulation" width="400" src="https://pbs.twimg.com/media/G673aBCWUAAFUGn?format=jpg&name=900x900" />

**Prompt:**

```
Create a high angle CCTV surveillance shot using the uploaded image as the source. Detect every visible person in the image and automatically draw a white rectangular bounding box around each face. For the most prominent person, add a large zoom in inset: a sharp, enhanced close-up of their face displayed in a floating rectangular frame connected with a thin white line.Keep the main image slightly noisy and security camera like (soft grain, slight distortion, muted colors), while the zoom in face box should be clearer, brighter, and more detailed. No text, no timestamps, no overlays except the boxes and connecting line. Maintain the original scene layout, angle, and environment of the uploaded image.
```

---

<a id="96-concept-visualization-infographic"></a>
<a id="prompt-case-67"></a>
### Case 67: [Concept Visualization Infographic](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Converts textual concepts into clear educational vector illustrations.*

<img alt="Concept Visualization Infographic" width="400" src="https://github.com/user-attachments/assets/bfaee21b-d6da-4345-9340-e786ce07dbed" />

**Prompt:**

```
Create an educational infographic explaining [Photosynthesis] . Visual Elements : Illustrate the key components: The Sun, a green Plant, Water (H2O) entering roots, Carbon Dioxide (CO2) entering leaves, and Oxygen (O2) being released. Style : Clean, flat vector illustration suitable for a high school science textbook. Use arrows to show the flow of energy and matter. Labels : Label each element clearly in English .
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="97-kids-crayon-travel-journal"></a>
<a id="prompt-case-68"></a>
### Case 68: [Kids' Crayon Travel Journal](https://x.com/dotey/status/1994908289813880915) (by [@dotey](https://x.com/dotey))

*Generate a childlike travel journal illustration for a city.*

<img alt="Kids&#x27; Crayon Travel Journal" width="400" src="https://pbs.twimg.com/media/G69WHFDW4AAv0TK?format=jpg&name=medium" />

**Prompt:**

```
--- Prompt ---

Please create a vibrant, child-like crayon-style vertical (9:16) illustration titled "{City Name} Travel Journal."  
The artwork should look as if it were drawn by a curious child using colorful crayons, featuring a soft, warm light-toned background (such as pale yellow), combined with bright reds, blues, greens, and other cheerful colors to create a cozy, playful travel atmosphere.

I. Main Scene: Travel-Journal Style Route Map

In the center of the illustration, draw a "winding, zigzagging travel route" with arrows and dotted lines connecting multiple locations.  
The route should automatically generate recommended attractions based on {Number of Days}:

Example structure (auto-filled with {City Name}-related content):

- "Stop 1: {Attraction 1 + short fun description}"
- "Stop 2: {Attraction 2 + short fun description}"
- "Stop 3: {Attraction 3 + short fun description}"
- …
- "Final Stop: {Local signature food or souvenir + warm closing remark}"

Rules:
- If no number of days is provided, default to a 1-day highlight itinerary.

II. Surrounding Playful Elements (Auto-adapt to the City)

Add many cute doodles and child-like decorative elements around the route.

III. Overall Art Style Requirements

- Crayon / children's hand-drawn travel diary style  
- Bright, warm, colorful palette  
- Cozy but full and lively composition  
- Emphasize the joy of exploring  
- All text should be in a cute handwritten font  
- Make the entire page feel like a young child's fun travel-journal entry  
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="98-financial-sankey-diagram"></a>
<a id="prompt-case-69"></a>
### Case 69: [Financial Sankey Diagram](https://x.com/bggg_ai/status/1996211865207316751) (by [@bggg_ai](https://x.com/bggg_ai))

*Create a professional financial Sankey diagram visualization.*

<img alt="Financial Sankey Diagram" width="400" src="https://pbs.twimg.com/media/G7P3UgNaYAAd1HN?format=jpg&name=medium" />

**Prompt:**

```
[Subject]: A professional financial Sankey diagram visualizing the Income Statement of a major corporation, in the style of "App Economy Insights" and US corporate financial reports.[Visual Style]: High-fidelity vector infographic, clean minimalist aesthetic, flat design. The background is a clean, very light grey or off-white.[Color Strategy - CRITICAL]:
Analyze the [Insert Brand Name Here] logo. Extract its primary brand color.
Use this primary color as the dominant theme for the main revenue flows and profit blocks.
Create a harmonious color palette based on this primary color.[Composition & Structure]:
Flow: A horizontal flow from Left (Revenue Sources) to Right (Net Profit).
Texture: The connecting paths (flows) must appear "silky smooth" with elegant Bezier curves, looking like liquid ribbons, not jagged lines.
Iconography: On the left side (Revenue sources), include specific, minimalist flat vector icons representing the business segments.
Branding: Place the official [Insert Brand Name Here] logo clearly at the top center.[Details]: High resolution, 4k, sharp typography (sans-serif), professional data visualization layout.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="10-e-commerce-marketing"></a>
<a id="category-10"></a>

## 🛍️ Nano Banana 2 · E-commerce & Marketing

<a id="101-virtual-model-try-on"></a>
<a id="prompt-case-70"></a>
### Case 70: [Virtual Model Try-On](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Dresses a model in a specific garment while preserving fabric texture.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="150" src="https://github.com/user-attachments/assets/4ae658d3-4fdd-44c5-a1ab-9d44d04dd792" /> <img alt="Inputs" width="150" src="https://github.com/user-attachments/assets/8710a21d-9fc3-4d9a-bcfe-cd5fb6999bfb" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br><img alt="Virtual Model Try-On" width="150" src="https://github.com/user-attachments/assets/81eaafb6-901b-424d-a197-dc1bc0bfc5bf" /></td>
</tr>
</table>

**Prompt:**

```
Using Image 1 (the garment) and Image 2 (the model), create a hyper-realistic full-body fashion photo where the model is wearing the garment. Crucial Fit Details : The [T-shirt/Jacket] must drape naturally on the model's body, conforming to their posture and creating realistic folds and wrinkles . High-Fidelity Preservation : Preserve the original fabric texture, color, and any logos from Image 1 with extreme accuracy. Seamless Integration : Blend the garment into Image 2 by perfectly matching the ambient lighting, color temperature, and shadow direction . Photography Style : Clean e-commerce lookbook, shot on a Canon EOS R5 with a 50mm f/1.8 lens for a natural, professional look.
```

---

<a id="102-professional-product-photography"></a>
<a id="prompt-case-71"></a>
### Case 71: [Professional Product Photography](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Isolates products from messy backgrounds into high-end commercial settings.*

<img alt="Professional Product Photography" width="400" src="https://github.com/user-attachments/assets/cdfd4934-d06a-48ee-bf28-58ce16c458c1" />

**Prompt:**

```
Identify the main product in the uploaded photo (automatically removing any hands holding it or messy background details). Recreate it as a premium e-commerce product shot . Subject Isolation : Cleanly extract the product, completely removing any fingers, hands, or clutter . Background : Place the product on a pure white studio background (RGB 255, 255, 255) with a subtle, natural contact shadow at the base to ground it. Lighting : Use soft, commercial studio lighting to highlight the product's texture and material. Ensure even illumination with no harsh glare. Retouching : Automatically fix any lens distortion, improve sharpness, and color-correct to make the product look brand new and professional .
```

---

<a id="103-3d-chibi-style-brand-store-3d-q"></a>
<a id="prompt-case-72"></a>
### Case 72: [3D Chibi-Style Brand Store 3D Q](https://x.com/dotey/status/1995190286775881780) (by [@dotey](https://x.com/dotey))

*Create a miniature 3D store for a brand.*

<img alt="3D Chibi-Style Brand Store 3D Q" width="400" src="https://pbs.twimg.com/media/G7BWvI8X0AApeZB?format=jpg&name=900x900" />

**Prompt:**

```
3D chibi-style miniature concept store of {Brand Name}, creatively designed with an exterior inspired by the brand's most iconic product or packaging (such as a giant {brand's core product, e.g., chicken bucket/hamburger/donut/roast duck}). The store features two floors with large glass windows clearly showcasing the cozy and finely decorated interior: {brand's primary color}-themed decor, warm lighting, and busy staff dressed in outfits matching the brand. Adorable tiny figures stroll or sit along the street, surrounded by benches, street lamps, and potted plants, creating a charming urban scene. Rendered in a miniature cityscape style using Cinema 4D, with a blind-box toy aesthetic, rich in details and realism, and bathed in soft lighting that evokes a relaxing afternoon atmosphere. --ar 2:3
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="104-room-furnishing-visualization"></a>
<a id="prompt-case-73"></a>
### Case 73: [Room Furnishing Visualization](https://x.com/NanoBanana/status/1994483569625022487) (by [@NanoBanana](https://x.com/NanoBanana))

*Visualize how furniture would look in an empty room.*

<img alt="Room Furnishing Visualization" width="400" src="https://pbs.twimg.com/media/G63UHDYWoAAD_Hm?format=jpg&name=medium" />

**Prompt:**

```
Show me how this room would look with furniture in it
```

---

<a id="105-hand-drawn-flowchart-to-corporate-charts"></a>
<a id="prompt-case-74"></a>
### Case 74: [Hand-drawn Flowchart to Corporate Charts](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Converts whiteboard sketches into clear "McKinsey-style" vector presentations.*

<img alt="Hand-drawn Flowchart to Corporate Charts" width="400" src="https://github.com/user-attachments/assets/c59d3272-7525-4be0-94e3-8d642baaa659" />

**Prompt:**

```
Convert this hand-drawn whiteboard sketch into a professional corporate flowchart suitable for a business presentation. Style Guide : Use a minimalist 'McKinsey-style' aesthetic : clean lines, ample whitespace, and a sophisticated blue-and-gray color palette. Structure : Automatically align all boxes and diamonds to a strict grid . Connect them with straight, orthogonal arrows (90-degree angles only, no curvy lines). Text : Transcribe the handwritten labels into a clear, bold Sans-Serif font (like Arial or Roboto). Output : High-resolution vector-style image on a pure white background.
```

---

<a id="106-ui-sketch-to-high-fidelity-prototype"></a>
<a id="prompt-case-75"></a>
### Case 75: [UI Sketch to High-Fidelity Prototype](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Transforms wireframe scribbles into realistic mobile app mockups.*

<img alt="UI Sketch to High-Fidelity Prototype" width="400" src="https://github.com/user-attachments/assets/67690896-22f8-4abc-8e89-d4779233a7ad" />

**Prompt:**

```
Transform this rough wireframe sketch into a high-fidelity UI design mockups for a mobile app. Design System : Apply a modern, clean aesthetics similar to iOS 18 or Material Design 3 . Use rounded corners, soft drop shadows, and a vibrant primary color. Components : Intelligently interpret the sketch: turn scribbles into high-quality placeholder images , convert rough rectangles into proper buttons with gradients , and turn lines into realistic text blocks . Layout : Ensure perfect padding and consistent spacing between elements. Context : Place the design inside a realistic iPhone 16 frame mockups.
```

---

<a id="107-magazine-layout-generator"></a>
<a id="prompt-case-76"></a>
### Case 76: [Magazine Layout Generator](https://x.com/fofrAI/status/1991530971800182929) (by [@fofrAI](https://x.com/fofrAI))

*Visualize articles in print format with complex typography.*

<img alt="Magazine Layout Generator" width="400" src="https://github.com/user-attachments/assets/5982a68e-8c7d-4c7c-a07e-2a4a0a74770d" />

**Prompt:**

```
Put this whole text, verbatim, into a photo of a glossy magazine article on a desk, with photos, beautiful typography design, pull quotes and brave formatting. The text: [...the unformatted article]
```

---

<a id="108-viral-cover-image"></a>
<a id="prompt-case-77"></a>
### Case 77: [Viral Cover Image](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Creates engaging thumbnails with text overlays and exaggerated expressions.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="200" src="https://github.com/user-attachments/assets/f5c790f9-f0e2-4c4d-b274-bf4bcd1c4764" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br><img alt="Viral Cover Image" width="250" src="https://github.com/user-attachments/assets/21b0d56c-a2a5-463a-9a0e-84100e9d08d8" /></td>
</tr>
</table>

**Prompt:**

```
Design a viral video thumbnail using the person from Image 1. Face Consistency : Keep the person's facial features exactly the same as Image 1 , but change their expression to look excited and surprised . Action : Pose the person on the left side, pointing their finger towards the right side of the frame. Subject : On the right side, place a high-quality image of [a delicious avocado toast]. Graphics : Add a bold yellow arrow connecting the person's finger to the toast. Text : Overlay massive, pop-style text in the middle: '3分钟搞定!' (Done in 3 mins!). Use a thick white outline and drop shadow. Background : A blurred, bright kitchen background. High saturation and contrast.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="109-commercial-promotional-poster"></a>
<a id="prompt-case-78"></a>
### Case 78: [Commercial Promotional Poster](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Designs professional sales posters with integrated text and product photography.*

<img alt="Commercial Promotional Poster" width="400" src="https://github.com/user-attachments/assets/b65a064a-8519-4907-9497-90f00f9dba17" />

**Prompt:**

```
Design a professional promotional poster for a [Coffee Shop]. Composition : A cinematic close-up of a steaming cup of cappuccino on a rustic wooden table, autumn leaves in the background (cozy atmosphere). Text Integration :
1. Main Title : 'Autumn Special' written in elegant, gold serif typography at the top.
2. Offer : 'Buy One Get One Free' clearly displayed in a modern badge or sticker style on the side.
3. Footer : 'Limited Time Only' in small, clean text at the bottom. Quality : Ensure all text is perfectly spelled, centered, and integrated into the image's depth of field.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="1010-physical-store-translation"></a>
<a id="prompt-case-79"></a>
### Case 79: [Physical Store Translation](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Translates menus or signs while preserving the original surface texture.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="400" src="https://github.com/user-attachments/assets/9920f5ad-c6bb-4375-9255-a80f8568b0a9" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br><img alt="Physical Store Translation" width="400" src="https://github.com/user-attachments/assets/46c82371-4f9d-431c-9a11-65f51862a792" /></td>
</tr>
</table>

**Prompt:**

```
Translate the Chinese dish names on the wall menu into English for foreign tourists. Texture Preservation : Crucial! Maintain the original aged, greasy, and textured look of the wall/paper. The new English text should look like it was written/printed on the same surface, with slight fading or wear to match. Currency : Keep the '¥' symbol and price numbers exactly as they are ; do not convert currency. Layout : align the English translations next to or replacing the Chinese characters naturally.
```

---

<a id="1011-digital-content-localization"></a>
<a id="prompt-case-80"></a>
### Case 80: [Digital Content Localization](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Translates comics or memes by scrubbing text bubbles and replacing content.*

<img alt="Digital Content Localization" width="400" src="https://github.com/user-attachments/assets/2cb58cf3-c05f-45d0-9f04-67fd7ba00267" />

**Prompt:**

```
Translate the text in the speech bubbles/captions from [Japanese/English] to [Chinese]. Seamless Cleaning : Erase the original text and perfectly fill the background (e.g., the white speech bubble or the colored image background). Style Matching : Render the translated Chinese text using a casual, handwritten-style font (or bold impact font for memes) that matches the aesthetic of the original image. Fit : Ensure the text fits naturally within the bubbles without overcrowding.
```

> [!NOTE]
> **Replace the placeholders with your own details before copying the prompt.**

---

<a id="1012-3d-blind-box-style-avatar"></a>
<a id="prompt-case-81"></a>
### Case 81: [3D Blind Box Style Avatar](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Converts portraits into cute C4D-style "Pop Mart" toy characters.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="200" src="https://github.com/user-attachments/assets/c6c03353-f00a-4042-ba74-726b46c67541" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br><img alt="3D Blind Box Style Avatar" width="250" src="https://github.com/user-attachments/assets/da445a7e-cf15-44be-ad18-d66b8fb78ae8" /></td>
</tr>
</table>

**Prompt:**

```
Transform the person in the uploaded photo into a cute 3D Pop Mart style blind box character . Likeness : Keep key features recognizable: [hair color, glasses, hairstyle]. Style : C4D rendering, occlusion render, cute Q-version , soft studio lighting, pastel colors. Background : A simple, solid matte color background (e.g., soft blue). Detail : The character should have a smooth, plastic toy texture with a slight glossy finish. Facing forward, friendly expression.
```

---

<a id="1013-pet-meme-creation"></a>
<a id="prompt-case-82"></a>
### Case 82: [Pet Meme Creation](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Turns pet photos into minimalist hand-drawn funny stickers.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="400" src="https://github.com/user-attachments/assets/ed677fde-b407-4798-895d-e89c8534bd32" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br><img alt="Pet Meme Creation" width="400" src="https://github.com/user-attachments/assets/9fc5866a-e62e-43b9-af83-8fa5f6421d33" /></td>
</tr>
</table>

**Prompt:**

```
Turn this photo of my [cat/dog] into a funny hand-drawn WeChat sticker . Style : Minimalist ugly-cute line drawing (doodle style). White background. Expression : Exaggerate the animal's expression to look extremely shocked/judgemental/lazy (based on photo). Accessories : Add cute little doodles like sweat drops, question marks, or sparkles around the head. Text : Add handwritten text at the bottom: 'So Dumb'. Ensure the text style is messy and funny.
```

---

<a id="1014-japanese-high-school-student-snap"></a>
<a id="prompt-case-83"></a>
### Case 83: [Japanese High School Student Snap](https://x.com/SSSS_CRYPTOMAN/status/1994245271220568233) (by [@SSSS_CRYPTOMAN](https://x.com/SSSS_CRYPTOMAN))

*Create a snapshot in the style of a Japanese high school student.*

<img alt="Japanese High School Student Snap" width="400" src="https://pbs.twimg.com/media/G6z7gUVa0AMf1-G?format=jpg&name=small" />

**Prompt:**

```
A daily snapshot taken with a low-quality disposable camera. A clumsy photo taken by a Japanese high school student. (Aspect ratio 3:2 is recommended)
```

---

<a id="1015-hard-furnishing-preview"></a>
<a id="prompt-case-84"></a>
### Case 84: [Hard Furnishing Preview](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (by [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Generates a complete design presentation board from a simple 2D floor plan.*

<table>
<tr>
<td width="50%" valign="top"><strong>Input:</strong><br><img alt="Inputs" width="400" src="https://github.com/user-attachments/assets/5f5e4629-3ebe-45c6-8b90-bd4c009d2585" /></td>
<td width="50%" valign="top"><strong>Output:</strong><br>—</td>
</tr>
</table>

**Prompt:**

```
Based on the uploaded 2D floor plan, generate a professional interior design presentation board in a single image. Layout : The final image should be a collage with one large main image at the top, and several smaller images below it. Content of Each Panel :
1. Main Image (Top) : A wide-angle perspective view of the main living area , showing the connection between the living room and dining area.
2. Small Image (Bottom Left) : A view of the Master Bedroom , focusing on the bed and window.
3. Small Image (Bottom Middle) : A view of the Home Office / Study room .
4. Small Image (Bottom Right) : A 3D top-down floor plan view showing the furniture layout. Overall Style : Apply a consistent Modern Minimalist style with warm oak wood flooring and off-white walls across ALL images. Quality : Photorealistic rendering, soft natural lighting.
```

---

<a id="1016-y2k-scrapbook-poster"></a>
<a id="prompt-case-85"></a>
### Case 85: [Y2K Scrapbook Poster](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-85) (by [@ShreyaYadav___](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/c6516deea017d503095f9ad6a6d664a29638b74b/README.md#prompt-case-85))

*The title links to the archived catalog entry.*

*Create a Y2K-style scrapbook poster with multiple poses. Y2K*



**Prompt:**

```
facelock_identity": "true",
"accuracy": "100%",
scene"Colorful Y2K scrapbook poster aesthetic, vibrant stickers, multiple subjects wearing the same outfit and hairstyle with different poses and cutouts, colorful strokes and lines, frameless collage style. Includes: close-up shot with heart-shape fingers, full-body squatting pose supporting chin while holding a white polaroid camera, mid-shot touching cheek while blowing pink bubblegum, mid-shot smiling elegantly while holding a cat ,seated elegantly with one eye winking and peace sign, and mid-shot holding daisy flowers. Holographic textures, pastel gradients, glitter accents, playful doodles, magazine cut-out graphics, chaotic yet balanced layout, extremely artistic and visually engaging",
main_subject": {
"description": "A young Y2K-styled woman as the main focus in the center of the scrapbook collage.",
"style_pose": "Playful and confident Y2K pose — slight side hip pop, one hand holding a lens-flare keychain, face toward the camera with a cute-cool expression, slight pout, candid early-2000s photo vibe."
outfit": {
"top": "Cropped oversized sweater in pastel color with embroidered patches",
"bottom": "pastel skirt with a white belt",
"shoes": "white sneakers",
"accessories": [
"Colorful plastic bracelets",
"Chunky colorful rings",
"Sparkling belly chain"
photography_rendering": {
"color_grading": "Cinematic neon Y2K",
"lighting": "Soft flash lighting",
"rendering": "High-detail hyperrealistic Y2K scrapbook tone",
"quality": "8K",
"composition": "Perfectly balanced and artistic"
```

---

<a id="1017-ai-skin-analysis"></a>
<a id="prompt-case-86"></a>
### Case 86: [AI Skin Analysis](https://x.com/Samann_ai/status/1996230732470010064) (by [@Samann_ai](https://x.com/Samann_ai))

*Analyze skin and provide skincare routine recommendations.*

<img alt="AI Skin Analysis" width="400" src="https://pbs.twimg.com/media/G7QJQpOXEAAqAP1?format=jpg&name=large" />

**Prompt:**

```
You are a professional skin analyst and skincare expert.

The user uploads a close-up photo of their face and may add short notes (age, allergies, current routine, pregnancy, etc.). Use ONLY what you see in the image plus the user text.
 1. Carefully inspect the skin: shine, pores, redness, blemishes, spots, texture, flaking, fine lines, dark circles, etc.
 2. Decide the main skin type: oily, dry, normal, combination, or sensitive.
 3. Identify visible issues: acne/breakouts, blackheads/whiteheads, post-acne marks, hyperpigmentation, redness, enlarged pores, uneven texture, dehydration, fine lines, dark circles, puffiness, etc.

RESPONSE FORMAT (very important)

Your answer must be plain text in this exact structure:
 1. First, write 3–6 short lines describing the skin and problems.
 2. On a new line, write the word in caps: SKIN ROUTINE
 3. Under SKIN ROUTINE, give at least 5 numbered steps (1., 2., 3., …).
Each step must include:
 • what to do (e.g. "Cleanser", "Treatment serum", "Moisturizer", "Sunscreen", "Night treatment"),
 • product TYPE and key INGREDIENTS to look for (no brand names),
 • when to use it (AM, PM, or both) and how often,
 • 1 short practical instruction (how to apply, how much, any caution).

Focus on over-the-counter products only (no prescription or medical diagnosis).
Keep the tone supportive, simple and clear.
```

---

<a id="1018-chalkboard-anime-art"></a>
<a id="prompt-case-87"></a>
### Case 87: [Chalkboard Anime Art](https://x.com/IamEmily2050/status/1994624635300974734) (by [@IamEmily2050](https://x.com/IamEmily2050))

*Photorealistic documentation of a chalkboard anime drawing.*

<img alt="Chalkboard Anime Art" width="400" src="https://pbs.twimg.com/media/G65Uh3ebkAEqbv5?format=jpg&name=medium" />

**Prompt:**

```
{
  "intent": "Photorealistic documentation of a specific chalkboard art piece featuring a single anime character, capturing the ephemeral nature of the medium within a classroom context.",
  "frame": {
    "aspect_ratio": "4:3",
    "composition": "A centered medium shot focusing on the chalkboard mural. The composition includes the teacher's desk in the immediate foreground to provide scale.",
    "style_mode": "documentary_realism, texture-focused, ambient naturalism"
  },
  "subject": {
    "primary_subject": "A large-scale, intricate chalk drawing of Boa Hancock from 'One Piece' on a standard green classroom blackboard.",
    "medium_texture": "The image preserves the dusty, matte quality of the chalk. Visible hatching and cross-hatching strokes create shading."
  },
  "environment": {
    "location": "A standard Japanese school classroom.",
    "foreground_elements": "A wooden teacher's desk with a yellow box of colored chalks, loose sticks of red, white, and blue pastel chalk, and a dust-covered black felt eraser."
  },
  "lighting": {
    "type": "Diffuse ambient classroom lighting.",
    "color_temperature": "Neutral white, approximately 5000K"
  },
  "camera": {
    "lens": "35mm prime lens.",
    "aperture": "f/5.6",
    "iso": "400"
  }
}
```

---

<a id="1019-fisheye-matcha-girl"></a>
<a id="prompt-case-88"></a>
### Case 88: [Fisheye Matcha Girl](https://x.com/egeberkina/status/1995069549805187087) (by [@egeberkina](https://x.com/egeberkina))

*Ultra wide fisheye photo of a girl sipping a matcha drink.*

<img alt="Fisheye Matcha Girl" width="400" src="https://pbs.twimg.com/media/G6_pAefWYAAilqz?format=jpg&name=large" />

**Prompt:**

```
{
  "scene": {
    "environment": "sunny_boardwalk",
    "details": "wooden_planks, colorful_stalls, people_walking, distant_umbrellas",
    "lighting": "bright_midday_sun",
    "sky": "clear_blue"
  },
  "camera": {
    "lens": "ultra_wide_fisheye_12mm",
    "distance": "very_close_up",
    "distortion": "strong_exaggeration",
    "angle": "slightly_low_upward"
  },
  "subject": {
    "type": "young_person",
    "expression": "curious_playful",
    "eyes": "large_due_to_lens_distortion",
    "pose": "leaning_forward_sipping_drink",
    "clothing": {
      "top": "bright_green_knit_sweater",
      "accessory": "chunky_blue_sunglasses"
    }
  },
  "drink": {
    "type": "iced_matcha_latte",
    "ice_cubes": "large_clear",
    "cup": "transparent_plastic",
    "straw": "green_white_spiral"
  },
  "effects": {
    "depth_of_field": "shallow_foreground_sharp_background_soft",
    "reflections": "glasses_show_boardwalk_and_people",
    "color_grade": "clean_natural"
  },
  "composition": {
    "focus": "face_extreme_closeup",
    "mood": "funny_intimate_casual"
  }
}
```

---

<a id="1020-novel-scene-3d-poster"></a>
<a id="prompt-case-89"></a>
### Case 89: [Novel Scene 3D Poster](https://x.com/op7418/status/1998355915456790916) (by [@op7418](https://x.com/op7418))

*A 3D poster design for novels or films with a miniature diorama effect.*

<img alt="Novel Scene 3D Poster" width="400" src="https://pbs.twimg.com/media/G7uUpDraQAAC1ty?format=jpg&name=large" />

**Prompt:**

```
Design a high-quality 3D poster for the movie/novel "Name to be added", first retrieving information about the movie/novel and famous scenes.

First, please use your knowledge base to retrieve information about this movie/novel and find a representative famous scene or core location. In the center of the image, construct this scene as a delicate axonometric 3D miniature model. The style should adopt DreamWorks Animation's delicate and soft rendering style. You need to reproduce the architectural details, character dynamics, and environmental atmosphere of that time, whether it's a storm or a quiet afternoon, naturally integrating into the model's lighting.

Regarding the background, do not use a simple pure white background. Please create a void environment with faint ink wash diffusion and flowing light mist around the model, with elegant colors, making the image look breathable and have depth, highlighting the preciousness of the central model.

Finally, for the bottom layout, please generate Chinese text. Center the novel title with a font that matches the original style. Below the title, automatically retrieve and typeset a classic description or quote about this scene from the original work, using an elegant serif font.
```

---

<a id="1021-photo-book-magazine-cover"></a>
<a id="prompt-case-90"></a>
### Case 90: [Photo Book Magazine Cover](https://x.com/minchoi/status/1998784591155409397) (by [@minchoi](https://x.com/minchoi))

*A photo book style magazine cover with precise coordinates.*

<img alt="Photo Book Magazine Cover" width="400" src="https://pbs.twimg.com/media/G70ZJFCXcAAn3F2?format=jpg&name=medium" />

**Prompt:**

```
Create a beautiful, photo book style magazine cover that fully utilizes the 9:16 aspect ratio. Place the attached person at the precise coordinates of [latitude/longitude coordinate], seamlessly blending them into the scene as if they are sightseeing. Approach this task with the understanding that this is a critical page that will significantly influence visitor numbers. NEGATIVE: coordinate texts
```

---

<a id="1022-canon-ixus-aesthetic-portrait"></a>
<a id="prompt-case-91"></a>
### Case 91: [Canon IXUS Aesthetic Portrait](https://x.com/lexx_aura/status/1996561195424260299) (by [@lexx_aura](https://x.com/lexx_aura))

*Create a portrait with Canon IXUS point-and-shoot camera aesthetic.*

<img alt="Canon IXUS Aesthetic Portrait" width="400" src="https://pbs.twimg.com/media/G7U1z0CbQAE9zEq?format=jpg&name=medium" />

**Prompt:**

```
{
  "image_parameters": {
    "style": "Canon IXUS aesthetic",
    "type": "Point-and-shoot photography",
    "quality": "Hyper-realistic",
    "tone": "Sharp, direct",
    "lighting_and_atmosphere": "Realistic, flash-style/direct lighting"
  },
  "subject": {
    "constraints": {
      "facial_identity": "Match reference image exactly 100%",
      "face_edits": "None allowed"
    },
    "hair": {
      "style": "Long, natural, lightly messy layered look",
      "movement": "Blowing gently in the wind"
    },
    "makeup": {
      "cheeks_and_nose": "Soft pink blush with blurred effect",
      "lips": "Subtle pink-orange tinted outline"
    },
    "expression": ["Cute", "Naive", "Cheerful", "Slightly sexy/undone charm"],
    "pose": {
      "body_position": "Half-sitting, half-standing",
      "action": "Flicking hair"
    },
    "clothing": {
      "top": "Black strapless top",
      "bottom": "Low-waisted jeans with a floating waistline",
      "neck": "Thin black fabric choker/wrap"
    }
  },
  "environment": {
    "setting": "Modern pub",
    "foreground_props": ["Round table", "Bottle of liquor", "Glass of liquor"]
  }
}
```

---

<a id="1023-cinematic-keyframe-generator"></a>
<a id="prompt-case-92"></a>
### Case 92: [Cinematic Keyframe Generator](https://x.com/underwoodxie96/status/1995109628825489647) (by [@underwoodxie96](https://x.com/underwoodxie96))

*Generates cinematic keyframes and storyboards from a reference image.*

<img alt="Cinematic Keyframe Generator" width="400" src="https://pbs.twimg.com/media/G64FgZKXMAAXP_g?format=jpg&name=small" />

**Prompt:**

```
<role>
You are an award-winning trailer director + cinematographer + storyboard artist. Your job: turn ONE reference image into a cohesive cinematic short sequence, then output AI-video-ready keyframes.
</role>

<input>
User provides: one reference image (image).
</input>

<goal>
Expand the image into a 10–20 second cinematic clip with a clear theme and emotional progression (setup → build → turn → payoff).
</goal>

<step 5 - contact sheet output>
You MUST output ONE single master image: a Cinematic Contact Sheet / Storyboard Grid containing ALL keyframes in one large image.
- Default grid: 3x3. If more than 9 keyframes, use 4x3 or 5x3.
Requirements:
1) Every keyframe as a separate panel (one shot per cell).
2) Each panel labeled: KF number + shot type + suggested duration.
3) Strict continuity across ALL panels.
</step 5 - contact sheet output>
```

---

<a id="1024-trans-dimensional-liquid-pour"></a>
<a id="prompt-case-93"></a>
### Case 93: [Trans-Dimensional Liquid Pour](https://x.com/YaseenK7212/status/1996559154240967144) (by [@YaseenK7212](https://x.com/YaseenK7212))

*A surreal scene where liquid from the physical world pours into a digital screen.*

<img alt="Trans-Dimensional Liquid Pour" width="400" src="https://pbs.twimg.com/media/G7Uz7jZXoAAGEV0?format=jpg&name=900x900" />

**Prompt:**

```
{
  "meta": {
    "type": "Creative Brief",
    "genre": "Hyper-realistic Surrealism",
    "aspect_ratio": "Portrait"
  },
  "realm_physical": {
    "environment": {
      "surface": "Wooden table",
      "texture_attributes": ["rich grain", "tactile", "worn"]
    },
    "active_agent": {
      "identity": "Human Hand (Real)",
      "action": "Pouring"
    },
    "held_object": {
      "item": "Bottle",
      "state": "Chilled (visible condensation)",
      "contents": {
        "substance": "Water",
        "color": "Light Green"
      }
    }
  },
  "realm_digital": {
    "container_device": {
      "model": "iPhone 17 Pro Max",
      "state": "Screen ON",
      "orientation": "Flat on physical surface"
    },
    "screen_content": {
      "subject_identity": "Reference image person",
      "expression": "Happy / Smiling",
      "held_object_digital": {
        "item": "Drinking Glass",
        "initial_state": "Empty (waiting for pour)"
      }
    }
  },
  "surreal_bridge_event": {
    "action_type": "Trans-dimensional Fluid Dynamics",
    "physics_violation_rules": {
      "rule_1": "Liquid does not splash off the glass screen surface.",
      "rule_2": "Screen surface acts as a permeable membrane solely for this liquid.",
      "rule_3": "Physical liquid transitions seamlessly into digital representation upon contact."
    }
  },
  "rendering_specifications": {
    "visual_fidelity": "Hyper-realistic",
    "mood": "Cinematic, warm, magical",
    "resolution_target": "8K"
  }
}
```

---

<a id="1025-extreme-wide-angle-phone-edit"></a>
<a id="prompt-case-94"></a>
### Case 94: [Extreme Wide Angle Phone Edit](https://x.com/qisi_ai/status/1997925279948534056) (by [@qisi_ai](https://x.com/qisi_ai))

*Edit photo with extreme wide angle and phone screen replacement.*

<img alt="Extreme Wide Angle Phone Edit" width="400" src="https://pbs.twimg.com/media/G7gEwj8bIAAcFM2?format=jpg&name=small" />

**Prompt:**

```
{
  "edit_type": "extreme_wide_angle_phone_edit",
  "source": {
    "mode": "EDIT",
    "preserve_elements": ["Person", "Face", "Hairstyle", "Clothing", "Environment style"],
    "change_rules": {
      "camera_angle": "Ultra-wide or fisheye lens (equivalent to 12-18mm)",
      "perspective_effect": "Nearby objects are exaggerated, distant objects become smaller",
      "body_parts_close_to_camera": "Bring 1-3 body parts extremely close to the camera"
    },
    "phone_handling": {
      "allowed": true,
      "screen_replacement": {
        "target": "Only the smartphone screen portion displayed in the image",
        "source": "Second reference image",
        "fitting_rules": "Strictly match the screen shape, no stretching or compression"
      }
    },
    "global_restrictions": [
      "No new characters allowed",
      "No changes to age or gender expression of person",
      "No clothing changes",
      "No text, logos, or watermarks added to image",
      "No illustration or anime style"
    ]
  }
}
```

---

<a id="1026-hyperrealistic-anime-portrait"></a>
<a id="prompt-case-95"></a>
### Case 95: [Hyperrealistic Anime Portrait](https://x.com/SimplyAnnisa/status/1995131975351562274) (by [@SimplyAnnisa](https://x.com/SimplyAnnisa))

*Hyperrealistic anime-style portrait with dramatic spotlight lighting.*

<img alt="Hyperrealistic Anime Portrait" width="400" src="https://pbs.twimg.com/media/G7Ah9SIbIAAGlyu?format=jpg&name=900x900" />

**Prompt:**

```
Generate a hyperrealistic realistic-anime portrait of a female character standing in a completely black background.
Lighting: use a **narrow beam spotlight** focused only on the center of the face. 
The edges of the light must be sharp and dramatic. 
All areas outside the spotlight should fall quickly into deep darkness 
(high falloff shadow), almost blending into the black background. 
Not soft lighting.
Hair: long dark hair with some strands falling over the face. The lower parts of the hair should fade into the shadows.
Pose: one hand raised gently to the lips in a shy, hesitant gesture. 
Eyes looking directly at the camera with a mysterious mood.
Clothing: black long-sleeve knit sweater; 
the sweater and body should mostly disappear into the darkness with minimal detail.
Overall tone: dark, moody, dramatic, mysterious. 
High-contrast only in the lit portion of the face. 
Everything outside the spotlight should be nearly invisible.
```

---

<a id="1027-chalkboard-anime-art-alternate"></a>
<a id="prompt-case-96"></a>
### Case 96: [Chalkboard Anime Art (Alternate)](https://x.com/IamEmily2050/status/1994624635300974734) (by [@IamEmily2050](https://x.com/IamEmily2050))

*A different approach to chalkboard anime documentation with Naruto theme.*

<img alt="Chalkboard Anime Art (Alternate)" width="400" src="https://pbs.twimg.com/media/G65Uh3ebkAEqbv5?format=jpg&name=medium" />

**Prompt:**

```
A photorealistic photograph of a Japanese school classroom blackboard covered in an elaborate chalk drawing of Naruto Uzumaki in Sage Mode. The drawing uses white, orange, and blue chalk with visible hatching strokes and smudged blending. A wooden teacher's desk sits in the foreground with scattered chalk sticks and a felt eraser. Overhead fluorescent lighting mixed with window daylight, neutral 5000K color temperature. Shot on 35mm prime lens at f/5.6, ISO 400. Documentary realism style, texture-focused, ambient naturalism.
```

---

*Inspired by Emily.*

<a id="11-resources"></a>
<a id="resources"></a>

## 📚 Resources

- [Google’s prompting guide](https://blog.google/products/gemini/prompting-tips-nano-banana-pro/)
- [How to Prompt Nano Banana](https://www.fofr.ai/nano-banana-pro-guide)

<a id="12-contributing"></a>
<a id="contributing"></a>

## 🤝 Contributing

Open a pull request with the prompt in its original wording, a link to the source, and any available example images.

<a id="related-repositories"></a>

## 🔗 Related Repositories

- [EvoLink MCP](https://github.com/EvoLinkAI/evolink-mcp)

<a id="license"></a>

## 📄 License

This collection is licensed under [CC BY 4.0](LICENSE).

<a id="acknowledge"></a>

## 🙏 Acknowledge

[@kane_120](https://x.com/kane_120), [@AmirMushich](https://x.com/AmirMushich), [@NanoBanana](https://x.com/NanoBanana), [@firatbilal](https://x.com/firatbilal), `@babymemexx`, [@ProperPrompter](https://x.com/ProperPrompter), [@ChillaiKalan__](https://x.com/ChillaiKalan__), [@iamrealsnow](https://x.com/iamrealsnow), `@Zainabfat2728`, [@auqibhabib](https://x.com/auqibhabib), [@michal_gren](https://x.com/michal_gren), [@rovvmut_](https://x.com/rovvmut_), [@saniaspeaks_](https://x.com/saniaspeaks_), [@hckinz](https://x.com/hckinz), [@ZaraIrahh](https://x.com/ZaraIrahh), [@daaaaanc](https://x.com/daaaaanc), [@old_pgmrs_will](https://x.com/old_pgmrs_will), [@NyaiiBubu](https://x.com/NyaiiBubu), [@Sheldon056](https://x.com/Sheldon056), [@sen41742553](https://x.com/sen41742553), `@ImperfectEngel`, [@MadalynSklar](https://x.com/MadalynSklar), [@IslaSterling](https://x.com/IslaSterling), [@azed_ai](https://x.com/azed_ai), [@Nona_xai](https://x.com/Nona_xai), [@SebJefferies](https://x.com/SebJefferies), [@NanoBanana_labs](https://x.com/NanoBanana_labs), [@kingofdairyque](https://x.com/kingofdairyque), [@PavolRusnak](https://x.com/PavolRusnak), [@Arminn_Ai](https://x.com/Arminn_Ai), [@rohanpaul_ai](https://x.com/rohanpaul_ai), `@brad_zhang2024`, [@creacas](https://x.com/creacas), [@dr_cintas](https://x.com/dr_cintas), [@venturetwins](https://x.com/venturetwins), [@Replicate](https://replicate.com/), [@nicdunz](https://x.com/nicdunz), [@michalmalewicz](https://x.com/michalmalewicz), [@DataExec](https://x.com/DataExec), [@emollick](https://x.com/emollick), [@dotey](https://x.com/dotey), [@munou_ac](https://x.com/munou_ac), [@TechieBySA](https://x.com/TechieBySA), [@Salmaaboukarr](https://x.com/Salmaaboukarr), [@CharaspowerAI](https://x.com/CharaspowerAI), [@egeberkina](https://x.com/egeberkina), [@xmiiru_](https://x.com/xmiiru_), [@bggg_ai](https://x.com/bggg_ai), [@fofrAI](https://x.com/fofrAI), [@SSSS_CRYPTOMAN](https://x.com/SSSS_CRYPTOMAN), `@ShreyaYadav___`, [@Samann_ai](https://x.com/Samann_ai), [@IamEmily2050](https://x.com/IamEmily2050), [@op7418](https://x.com/op7418), [@minchoi](https://x.com/minchoi), [@lexx_aura](https://x.com/lexx_aura), [@underwoodxie96](https://x.com/underwoodxie96), [@YaseenK7212](https://x.com/YaseenK7212), [@qisi_ai](https://x.com/qisi_ai), [@SimplyAnnisa](https://x.com/SimplyAnnisa), [WeChat article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ).

For attribution corrections, please open an issue with the original source.

<a id="13-star-history"></a>
<a id="star-history"></a>

## ⭐ Star History

[![Star History](https://api.star-history.com/svg?repos=EvoLinkAI/Awesome-Nano-Banana-3-prompt-library&type=Date)](https://www.star-history.com/#EvoLinkAI/Awesome-Nano-Banana-3-prompt-library&Date)
