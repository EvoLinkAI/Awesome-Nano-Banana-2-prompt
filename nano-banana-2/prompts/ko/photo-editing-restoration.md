# Nano Banana 2 · 사진 편집과 복원

[갤러리로 돌아가기](../../../README_ko.md#category-9)

- [쇼윈도에 비친 만화 캐릭터](#prompt-case-62)
- [도심의 3D LED 전광판](#prompt-case-63)
- [자연스러운 이미지 확장](#prompt-case-64)
- [배경의 사람 자연스럽게 지우기](#prompt-case-65)
- [얼굴 감지 CCTV 시뮬레이션](#prompt-case-66)
- [개념 설명 인포그래픽](#prompt-case-67)
- [아이의 크레용 여행 일기](#prompt-case-68)
- [재무 생키 다이어그램](#prompt-case-69)

<a id="prompt-case-62"></a>
### 사례 62: [쇼윈도에 비친 만화 캐릭터](https://x.com/xmiiru_/status/1997182817235583293) (작성자 [@xmiiru_](https://x.com/xmiiru_))

*상점 창 옆에 선 사람의 모습이 유리에 만화처럼 비치는 사진을 만든다.*

<img alt="쇼윈도에 비친 만화 캐릭터" width="400" src="https://pbs.twimg.com/media/G7drMCfXkAAN3w0?format=jpg&name=large" />

**프롬프트:**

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
### 사례 63: [도심의 3D LED 전광판](https://x.com/dotey/status/1997574511705657772) (작성자 [@dotey](https://x.com/dotey))

*도심에 대형 L자형 3D LED 전광판이 있는 장면을 만든다.*

<img alt="도심의 3D LED 전광판" width="400" src="https://pbs.twimg.com/media/G7jPBxmXwAA7igN?format=jpg&name=small" />

**프롬프트:**

```
An enormous L-shaped glasses-free 3D LED screen situated prominently at a bustling urban intersection, designed in an iconic architectural style reminiscent of Shinjuku in Tokyo or Taikoo Li in Chengdu. The screen displays a captivating glasses-free 3D animation featuring [scene description]. The characters and objects possess striking depth and appear to break through the screen's boundaries, extending outward or floating vividly in mid-air. Under realistic daylight conditions, these elements cast lifelike shadows onto the screen's surface and surrounding buildings. Rich in intricate detail and vibrant colors, the animation seamlessly integrates with the urban setting and the bright sky overhead.

----
scene description: 
[An adorable giant kitten playfully paws at passing pedestrians, its fluffy paws and curious face extending realistically into the space around the screen.]
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-64"></a>
### 사례 64: [자연스러운 이미지 확장](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*원본과 어울리는 풍경을 생성해 이미지 바깥 영역을 넓히고 가로세로 비율을 바꾼다.*

<img alt="자연스러운 이미지 확장" width="400" src="https://github.com/user-attachments/assets/cc8c4e87-fe0f-4b8a-a610-a6d55ed0294c" />

**프롬프트:**

```
Zoom out and expand this image to a 16:9 aspect ratio (computer wallpaper size). Context Awareness : Seamlessly extend the scenery on both left and right sides. Match the original lighting, weather, and texture perfectly. Logical Completion : If there are cut-off objects (like a shoulder, a tree branch, or a building edge) on the borders, complete them naturally based on logical inference. Do not distort the original center image.
```

---

<a id="prompt-case-65"></a>
### 사례 65: [배경의 사람 자연스럽게 지우기](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*배경에 들어온 사람을 제거하고 주변과 어울리는 질감으로 빈자리를 채운다.*

<img alt="배경의 사람 자연스럽게 지우기" width="400" src="https://github.com/user-attachments/assets/bade2fb0-f7d8-4435-91d4-ad0b41819c9b" />

**프롬프트:**

```
Remove all the tourists/people in the background behind the main subject. Intelligent Fill : Replace them with realistic background elements that logically fit the scene (e.g., extend the cobblestone pavement, empty park benches, or grass textures). Consistency : Ensure no blurry artifacts or 'smudges' remain. The filled area must have the same grain, focus depth, and lighting as the rest of the photo.
```

---

<a id="prompt-case-66"></a>
### 사례 66: [얼굴 감지 CCTV 시뮬레이션](https://x.com/egeberkina/status/1994804061024010628) (작성자 [@egeberkina](https://x.com/egeberkina))

*위에서 내려다본 CCTV 화면에 얼굴 감지 표시를 더한다.*

<img alt="얼굴 감지 CCTV 시뮬레이션" width="400" src="https://pbs.twimg.com/media/G673aBCWUAAFUGn?format=jpg&name=900x900" />

**프롬프트:**

```
Create a high angle CCTV surveillance shot using the uploaded image as the source. Detect every visible person in the image and automatically draw a white rectangular bounding box around each face. For the most prominent person, add a large zoom in inset: a sharp, enhanced close-up of their face displayed in a floating rectangular frame connected with a thin white line.Keep the main image slightly noisy and security camera like (soft grain, slight distortion, muted colors), while the zoom in face box should be clearer, brighter, and more detailed. No text, no timestamps, no overlays except the boxes and connecting line. Maintain the original scene layout, angle, and environment of the uploaded image.
```

---

<a id="prompt-case-67"></a>
### 사례 67: [개념 설명 인포그래픽](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (작성자 [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*글로 설명된 개념을 이해하기 쉬운 교육용 벡터 일러스트로 바꾼다.*

<img alt="개념 설명 인포그래픽" width="400" src="https://github.com/user-attachments/assets/bfaee21b-d6da-4345-9340-e786ce07dbed" />

**프롬프트:**

```
Create an educational infographic explaining [Photosynthesis] . Visual Elements : Illustrate the key components: The Sun, a green Plant, Water (H2O) entering roots, Carbon Dioxide (CO2) entering leaves, and Oxygen (O2) being released. Style : Clean, flat vector illustration suitable for a high school science textbook. Use arrows to show the flow of energy and matter. Labels : Label each element clearly in English .
```

> [!NOTE]
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-68"></a>
### 사례 68: [아이의 크레용 여행 일기](https://x.com/dotey/status/1994908289813880915) (작성자 [@dotey](https://x.com/dotey))

*도시의 풍경을 아이가 크레용으로 그린 여행 일기처럼 표현한다.*

<img alt="아이의 크레용 여행 일기" width="400" src="https://pbs.twimg.com/media/G69WHFDW4AAv0TK?format=jpg&name=medium" />

**프롬프트:**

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
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---

<a id="prompt-case-69"></a>
### 사례 69: [재무 생키 다이어그램](https://x.com/bggg_ai/status/1996211865207316751) (작성자 [@bggg_ai](https://x.com/bggg_ai))

*자금의 흐름을 보여 주는 전문적인 생키 다이어그램을 만든다.*

<img alt="재무 생키 다이어그램" width="400" src="https://pbs.twimg.com/media/G7P3UgNaYAAd1HN?format=jpg&name=medium" />

**프롬프트:**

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
> **프롬프트를 복사하기 전에 자리표시자를 실제로 사용할 내용으로 바꾸세요.**

---
