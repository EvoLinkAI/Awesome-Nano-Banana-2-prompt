# Nano Banana 2 · 照片編輯與修復

[返回畫廊](../../../README_zh-TW.md#category-9)

- [櫥窗裡的卡通倒影](#prompt-case-62)
- [街頭 3D LED 大螢幕](#prompt-case-63)
- [智慧延伸畫面](#prompt-case-64)
- [移除背景路人](#prompt-case-65)
- [模擬人臉偵測的監視器畫面](#prompt-case-66)
- [概念視覺化資訊圖](#prompt-case-67)
- [兒童蠟筆旅行日記](#prompt-case-68)
- [財務桑基圖](#prompt-case-69)

<a id="prompt-case-62"></a>
### 案例 62: [櫥窗裡的卡通倒影](https://x.com/xmiiru_/status/1997182817235583293) (作者 [@xmiiru_](https://x.com/xmiiru_))

*在櫥窗旁拍人像，讓玻璃映出卡通版本的本人。*

<img alt="櫥窗裡的卡通倒影" width="400" src="https://pbs.twimg.com/media/G7drMCfXkAAN3w0?format=jpg&name=large" />

**提示詞:**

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
### 案例 63: [街頭 3D LED 大螢幕](https://x.com/dotey/status/1997574511705657772) (作者 [@dotey](https://x.com/dotey))

*在城市場景中放入大型 L 形 3D LED 螢幕。*

<img alt="街頭 3D LED 大螢幕" width="400" src="https://pbs.twimg.com/media/G7jPBxmXwAA7igN?format=jpg&name=small" />

**提示詞:**

```
An enormous L-shaped glasses-free 3D LED screen situated prominently at a bustling urban intersection, designed in an iconic architectural style reminiscent of Shinjuku in Tokyo or Taikoo Li in Chengdu. The screen displays a captivating glasses-free 3D animation featuring [scene description]. The characters and objects possess striking depth and appear to break through the screen's boundaries, extending outward or floating vividly in mid-air. Under realistic daylight conditions, these elements cast lifelike shadows onto the screen's surface and surrounding buildings. Rich in intricate detail and vibrant colors, the animation seamlessly integrates with the urban setting and the bright sky overhead.

----
scene description: 
[An adorable giant kitten playfully paws at passing pedestrians, its fluffy paws and curious face extending realistically into the space around the screen.]
```

> [!NOTE]
> **複製提示詞前，請將預留欄位換成你要使用的內容。**

---

<a id="prompt-case-64"></a>
### 案例 64: [智慧延伸畫面](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (作者 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*生成與原圖相符的景物來延伸畫面、改變長寬比。*

<img alt="智慧延伸畫面" width="400" src="https://github.com/user-attachments/assets/cc8c4e87-fe0f-4b8a-a610-a6d55ed0294c" />

**提示詞:**

```
Zoom out and expand this image to a 16:9 aspect ratio (computer wallpaper size). Context Awareness : Seamlessly extend the scenery on both left and right sides. Match the original lighting, weather, and texture perfectly. Logical Completion : If there are cut-off objects (like a shoulder, a tree branch, or a building edge) on the borders, complete them naturally based on logical inference. Do not distort the original center image.
```

---

<a id="prompt-case-65"></a>
### 案例 65: [移除背景路人](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (作者 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*移除背景中的路人，並補上符合場景的紋理。*

<img alt="移除背景路人" width="400" src="https://github.com/user-attachments/assets/bade2fb0-f7d8-4435-91d4-ad0b41819c9b" />

**提示詞:**

```
Remove all the tourists/people in the background behind the main subject. Intelligent Fill : Replace them with realistic background elements that logically fit the scene (e.g., extend the cobblestone pavement, empty park benches, or grass textures). Consistency : Ensure no blurry artifacts or 'smudges' remain. The filled area must have the same grain, focus depth, and lighting as the rest of the photo.
```

---

<a id="prompt-case-66"></a>
### 案例 66: [模擬人臉偵測的監視器畫面](https://x.com/egeberkina/status/1994804061024010628) (作者 [@egeberkina](https://x.com/egeberkina))

*產生高角度監視器畫面，並呈現人臉偵測。*

<img alt="模擬人臉偵測的監視器畫面" width="400" src="https://pbs.twimg.com/media/G673aBCWUAAFUGn?format=jpg&name=900x900" />

**提示詞:**

```
Create a high angle CCTV surveillance shot using the uploaded image as the source. Detect every visible person in the image and automatically draw a white rectangular bounding box around each face. For the most prominent person, add a large zoom in inset: a sharp, enhanced close-up of their face displayed in a floating rectangular frame connected with a thin white line.Keep the main image slightly noisy and security camera like (soft grain, slight distortion, muted colors), while the zoom in face box should be clearer, brighter, and more detailed. No text, no timestamps, no overlays except the boxes and connecting line. Maintain the original scene layout, angle, and environment of the uploaded image.
```

---

<a id="prompt-case-67"></a>
### 案例 67: [概念視覺化資訊圖](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (作者 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*把文字概念轉成易懂的教學向量插圖。*

<img alt="概念視覺化資訊圖" width="400" src="https://github.com/user-attachments/assets/bfaee21b-d6da-4345-9340-e786ce07dbed" />

**提示詞:**

```
Create an educational infographic explaining [Photosynthesis] . Visual Elements : Illustrate the key components: The Sun, a green Plant, Water (H2O) entering roots, Carbon Dioxide (CO2) entering leaves, and Oxygen (O2) being released. Style : Clean, flat vector illustration suitable for a high school science textbook. Use arrows to show the flow of energy and matter. Labels : Label each element clearly in English .
```

> [!NOTE]
> **複製提示詞前，請將預留欄位換成你要使用的內容。**

---

<a id="prompt-case-68"></a>
### 案例 68: [兒童蠟筆旅行日記](https://x.com/dotey/status/1994908289813880915) (作者 [@dotey](https://x.com/dotey))

*為城市繪製像孩童用蠟筆畫的旅行日記插圖。*

<img alt="兒童蠟筆旅行日記" width="400" src="https://pbs.twimg.com/media/G69WHFDW4AAv0TK?format=jpg&name=medium" />

**提示詞:**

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
> **複製提示詞前，請將預留欄位換成你要使用的內容。**

---

<a id="prompt-case-69"></a>
### 案例 69: [財務桑基圖](https://x.com/bggg_ai/status/1996211865207316751) (作者 [@bggg_ai](https://x.com/bggg_ai))

*製作專業的財務桑基圖。*

<img alt="財務桑基圖" width="400" src="https://pbs.twimg.com/media/G7P3UgNaYAAd1HN?format=jpg&name=medium" />

**提示詞:**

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
> **複製提示詞前，請將預留欄位換成你要使用的內容。**

---
