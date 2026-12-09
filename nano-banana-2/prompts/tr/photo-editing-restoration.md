# Nano Banana 2 · Fotoğraf Düzenleme ve Restorasyon

[Galeriye dön](../../../README_tr.md#category-9)

- [Mağaza Vitrininde Çizgi Karakter Yansıması](#prompt-case-62)
- [Şehirde 3B LED Ekran](#prompt-case-63)
- [Akıllı Görüntü Genişletme](#prompt-case-64)
- [Kalabalığı Arka Plandan Kaldırma](#prompt-case-65)
- [Yüz Algılamalı Güvenlik Kamerası Simülasyonu](#prompt-case-66)
- [Kavramları Anlatan İnfografik](#prompt-case-67)
- [Pastel Boyayla Çocuk Gezi Günlüğü](#prompt-case-68)
- [Finansal Sankey Diyagramı](#prompt-case-69)

<a id="prompt-case-62"></a>
### Örnek 62: [Mağaza Vitrininde Çizgi Karakter Yansıması](https://x.com/xmiiru_/status/1997182817235583293) (yazan [@xmiiru_](https://x.com/xmiiru_))

*Yanında durduğu vitrinde çizgi karaktere dönüşmüş hâli görünen bir kişinin fotoğrafını oluşturur.*

<img alt="Mağaza Vitrininde Çizgi Karakter Yansıması" width="400" src="https://pbs.twimg.com/media/G7drMCfXkAAN3w0?format=jpg&name=large" />

**İstem:**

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

<a id="prompt-case-63"></a>
### Örnek 63: [Şehirde 3B LED Ekran](https://x.com/dotey/status/1997574511705657772) (yazan [@dotey](https://x.com/dotey))

*Büyük, L biçiminde 3B LED ekranın yer aldığı bir şehir sahnesi oluşturur.*

<img alt="Şehirde 3B LED Ekran" width="400" src="https://pbs.twimg.com/media/G7jPBxmXwAA7igN?format=jpg&name=small" />

**İstem:**

```
An enormous L-shaped glasses-free 3D LED screen situated prominently at a bustling urban intersection, designed in an iconic architectural style reminiscent of Shinjuku in Tokyo or Taikoo Li in Chengdu. The screen displays a captivating glasses-free 3D animation featuring [scene description]. The characters and objects possess striking depth and appear to break through the screen's boundaries, extending outward or floating vividly in mid-air. Under realistic daylight conditions, these elements cast lifelike shadows onto the screen's surface and surrounding buildings. Rich in intricate detail and vibrant colors, the animation seamlessly integrates with the urban setting and the bright sky overhead.

----
scene description: 
[An adorable giant kitten playfully paws at passing pedestrians, its fluffy paws and curious face extending realistically into the space around the screen.]
```

> [!NOTE]
> **İstemi kopyalamadan önce yer tutucuları kendi bilgilerinizle değiştirin.**

---

<a id="prompt-case-64"></a>
### Örnek 64: [Akıllı Görüntü Genişletme](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (yazan [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Çevreyle uyumlu alanlar üreterek görüntünün en boy oranını değiştirir.*

<img alt="Akıllı Görüntü Genişletme" width="400" src="https://github.com/user-attachments/assets/cc8c4e87-fe0f-4b8a-a610-a6d55ed0294c" />

**İstem:**

```
Zoom out and expand this image to a 16:9 aspect ratio (computer wallpaper size). Context Awareness : Seamlessly extend the scenery on both left and right sides. Match the original lighting, weather, and texture perfectly. Logical Completion : If there are cut-off objects (like a shoulder, a tree branch, or a building edge) on the borders, complete them naturally based on logical inference. Do not distort the original center image.
```

---

<a id="prompt-case-65"></a>
### Örnek 65: [Kalabalığı Arka Plandan Kaldırma](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (yazan [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*İstenmeyen kişileri arka plandan siler ve boşlukları uygun dokularla doldurur.*

<img alt="Kalabalığı Arka Plandan Kaldırma" width="400" src="https://github.com/user-attachments/assets/bade2fb0-f7d8-4435-91d4-ad0b41819c9b" />

**İstem:**

```
Remove all the tourists/people in the background behind the main subject. Intelligent Fill : Replace them with realistic background elements that logically fit the scene (e.g., extend the cobblestone pavement, empty park benches, or grass textures). Consistency : Ensure no blurry artifacts or 'smudges' remain. The filled area must have the same grain, focus depth, and lighting as the rest of the photo.
```

---

<a id="prompt-case-66"></a>
### Örnek 66: [Yüz Algılamalı Güvenlik Kamerası Simülasyonu](https://x.com/egeberkina/status/1994804061024010628) (yazan [@egeberkina](https://x.com/egeberkina))

*Yüz algılamalı ve yüksek açıdan çekilmiş bir güvenlik kamerası görüntüsü oluşturur.*

<img alt="Yüz Algılamalı Güvenlik Kamerası Simülasyonu" width="400" src="https://pbs.twimg.com/media/G673aBCWUAAFUGn?format=jpg&name=900x900" />

**İstem:**

```
Create a high angle CCTV surveillance shot using the uploaded image as the source. Detect every visible person in the image and automatically draw a white rectangular bounding box around each face. For the most prominent person, add a large zoom in inset: a sharp, enhanced close-up of their face displayed in a floating rectangular frame connected with a thin white line.Keep the main image slightly noisy and security camera like (soft grain, slight distortion, muted colors), while the zoom in face box should be clearer, brighter, and more detailed. No text, no timestamps, no overlays except the boxes and connecting line. Maintain the original scene layout, angle, and environment of the uploaded image.
```

---

<a id="prompt-case-67"></a>
### Örnek 67: [Kavramları Anlatan İnfografik](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (yazan [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Metinle anlatılan kavramları anlaşılır, eğitici vektör çizimlerine dönüştürür.*

<img alt="Kavramları Anlatan İnfografik" width="400" src="https://github.com/user-attachments/assets/bfaee21b-d6da-4345-9340-e786ce07dbed" />

**İstem:**

```
Create an educational infographic explaining [Photosynthesis] . Visual Elements : Illustrate the key components: The Sun, a green Plant, Water (H2O) entering roots, Carbon Dioxide (CO2) entering leaves, and Oxygen (O2) being released. Style : Clean, flat vector illustration suitable for a high school science textbook. Use arrows to show the flow of energy and matter. Labels : Label each element clearly in English .
```

> [!NOTE]
> **İstemi kopyalamadan önce yer tutucuları kendi bilgilerinizle değiştirin.**

---

<a id="prompt-case-68"></a>
### Örnek 68: [Pastel Boyayla Çocuk Gezi Günlüğü](https://x.com/dotey/status/1994908289813880915) (yazan [@dotey](https://x.com/dotey))

*Bir şehir için çocukların çizdiği gezi günlüğü tarzında illüstrasyon oluşturur.*

<img alt="Pastel Boyayla Çocuk Gezi Günlüğü" width="400" src="https://pbs.twimg.com/media/G69WHFDW4AAv0TK?format=jpg&name=medium" />

**İstem:**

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
> **İstemi kopyalamadan önce yer tutucuları kendi bilgilerinizle değiştirin.**

---

<a id="prompt-case-69"></a>
### Örnek 69: [Finansal Sankey Diyagramı](https://x.com/bggg_ai/status/1996211865207316751) (yazan [@bggg_ai](https://x.com/bggg_ai))

*Finans verilerini profesyonel bir Sankey diyagramıyla görselleştirir.*

<img alt="Finansal Sankey Diyagramı" width="400" src="https://pbs.twimg.com/media/G7P3UgNaYAAd1HN?format=jpg&name=medium" />

**İstem:**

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
> **İstemi kopyalamadan önce yer tutucuları kendi bilgilerinizle değiştirin.**

---
