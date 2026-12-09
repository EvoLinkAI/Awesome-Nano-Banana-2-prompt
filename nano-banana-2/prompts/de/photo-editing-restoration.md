# Nano Banana 2 · Bildbearbeitung und Restaurierung

[Zurück zur Galerie](../../../README_de.md#category-9)

- [Comic-Spiegelbild im Schaufenster](#prompt-case-62)
- [3D-LED-Anzeige im Stadtraum](#prompt-case-63)
- [Intelligente Bilderweiterung](#prompt-case-64)
- [Personen aus dem Hintergrund entfernen](#prompt-case-65)
- [Überwachungskamera mit Gesichtserkennung simulieren](#prompt-case-66)
- [Infografik zur Veranschaulichung von Konzepten](#prompt-case-67)
- [Kinder-Reisetagebuch mit Wachsmalstiften](#prompt-case-68)
- [Sankey-Diagramm für Finanzdaten](#prompt-case-69)

<a id="prompt-case-62"></a>
### Fall 62: [Comic-Spiegelbild im Schaufenster](https://x.com/xmiiru_/status/1997182817235583293) (von [@xmiiru_](https://x.com/xmiiru_))

*Erstellt ein Foto einer Person neben einem Schaufenster, das ihr Comic-Spiegelbild zeigt.*

<img alt="Comic-Spiegelbild im Schaufenster" width="400" src="https://pbs.twimg.com/media/G7drMCfXkAAN3w0?format=jpg&name=large" />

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

<a id="prompt-case-63"></a>
### Fall 63: [3D-LED-Anzeige im Stadtraum](https://x.com/dotey/status/1997574511705657772) (von [@dotey](https://x.com/dotey))

*Erstellt eine Stadtszene mit einer großen L-förmigen 3D-LED-Anzeige.*

<img alt="3D-LED-Anzeige im Stadtraum" width="400" src="https://pbs.twimg.com/media/G7jPBxmXwAA7igN?format=jpg&name=small" />

**Prompt:**

```
An enormous L-shaped glasses-free 3D LED screen situated prominently at a bustling urban intersection, designed in an iconic architectural style reminiscent of Shinjuku in Tokyo or Taikoo Li in Chengdu. The screen displays a captivating glasses-free 3D animation featuring [scene description]. The characters and objects possess striking depth and appear to break through the screen's boundaries, extending outward or floating vividly in mid-air. Under realistic daylight conditions, these elements cast lifelike shadows onto the screen's surface and surrounding buildings. Rich in intricate detail and vibrant colors, the animation seamlessly integrates with the urban setting and the bright sky overhead.

----
scene description: 
[An adorable giant kitten playfully paws at passing pedestrians, its fluffy paws and curious face extending realistically into the space around the screen.]
```

> [!NOTE]
> **Ersetze die Platzhalter durch deine eigenen Angaben, bevor du den Prompt kopierst.**

---

<a id="prompt-case-64"></a>
### Fall 64: [Intelligente Bilderweiterung](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (von [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Ändert das Seitenverhältnis durch Ergänzen passender Umgebungsdetails.*

<img alt="Intelligente Bilderweiterung" width="400" src="https://github.com/user-attachments/assets/cc8c4e87-fe0f-4b8a-a610-a6d55ed0294c" />

**Prompt:**

```
Zoom out and expand this image to a 16:9 aspect ratio (computer wallpaper size). Context Awareness : Seamlessly extend the scenery on both left and right sides. Match the original lighting, weather, and texture perfectly. Logical Completion : If there are cut-off objects (like a shoulder, a tree branch, or a building edge) on the borders, complete them naturally based on logical inference. Do not distort the original center image.
```

---

<a id="prompt-case-65"></a>
### Fall 65: [Personen aus dem Hintergrund entfernen](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (von [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Entfernt unerwünschte Personen und füllt die Lücken mit plausiblen Texturen.*

<img alt="Personen aus dem Hintergrund entfernen" width="400" src="https://github.com/user-attachments/assets/bade2fb0-f7d8-4435-91d4-ad0b41819c9b" />

**Prompt:**

```
Remove all the tourists/people in the background behind the main subject. Intelligent Fill : Replace them with realistic background elements that logically fit the scene (e.g., extend the cobblestone pavement, empty park benches, or grass textures). Consistency : Ensure no blurry artifacts or 'smudges' remain. The filled area must have the same grain, focus depth, and lighting as the rest of the photo.
```

---

<a id="prompt-case-66"></a>
### Fall 66: [Überwachungskamera mit Gesichtserkennung simulieren](https://x.com/egeberkina/status/1994804061024010628) (von [@egeberkina](https://x.com/egeberkina))

*Erstellt eine Überwachungsaufnahme aus erhöhter Perspektive mit Gesichtserkennung.*

<img alt="Überwachungskamera mit Gesichtserkennung simulieren" width="400" src="https://pbs.twimg.com/media/G673aBCWUAAFUGn?format=jpg&name=900x900" />

**Prompt:**

```
Create a high angle CCTV surveillance shot using the uploaded image as the source. Detect every visible person in the image and automatically draw a white rectangular bounding box around each face. For the most prominent person, add a large zoom in inset: a sharp, enhanced close-up of their face displayed in a floating rectangular frame connected with a thin white line.Keep the main image slightly noisy and security camera like (soft grain, slight distortion, muted colors), while the zoom in face box should be clearer, brighter, and more detailed. No text, no timestamps, no overlays except the boxes and connecting line. Maintain the original scene layout, angle, and environment of the uploaded image.
```

---

<a id="prompt-case-67"></a>
### Fall 67: [Infografik zur Veranschaulichung von Konzepten](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ) (von [@WeChat Article](https://mp.weixin.qq.com/s/lrYNbs4rGs3KOqewoZ6aNQ))

*Wandelt Textkonzepte in verständliche Vektorgrafiken um.*

<img alt="Infografik zur Veranschaulichung von Konzepten" width="400" src="https://github.com/user-attachments/assets/bfaee21b-d6da-4345-9340-e786ce07dbed" />

**Prompt:**

```
Create an educational infographic explaining [Photosynthesis] . Visual Elements : Illustrate the key components: The Sun, a green Plant, Water (H2O) entering roots, Carbon Dioxide (CO2) entering leaves, and Oxygen (O2) being released. Style : Clean, flat vector illustration suitable for a high school science textbook. Use arrows to show the flow of energy and matter. Labels : Label each element clearly in English .
```

> [!NOTE]
> **Ersetze die Platzhalter durch deine eigenen Angaben, bevor du den Prompt kopierst.**

---

<a id="prompt-case-68"></a>
### Fall 68: [Kinder-Reisetagebuch mit Wachsmalstiften](https://x.com/dotey/status/1994908289813880915) (von [@dotey](https://x.com/dotey))

*Erstellt eine Stadtillustration im Stil eines kindlichen Reisetagebuchs.*

<img alt="Kinder-Reisetagebuch mit Wachsmalstiften" width="400" src="https://pbs.twimg.com/media/G69WHFDW4AAv0TK?format=jpg&name=medium" />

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
> **Ersetze die Platzhalter durch deine eigenen Angaben, bevor du den Prompt kopierst.**

---

<a id="prompt-case-69"></a>
### Fall 69: [Sankey-Diagramm für Finanzdaten](https://x.com/bggg_ai/status/1996211865207316751) (von [@bggg_ai](https://x.com/bggg_ai))

*Visualisiert Finanzdaten in einem professionellen Sankey-Diagramm.*

<img alt="Sankey-Diagramm für Finanzdaten" width="400" src="https://pbs.twimg.com/media/G7P3UgNaYAAd1HN?format=jpg&name=medium" />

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
> **Ersetze die Platzhalter durch deine eigenen Angaben, bevor du den Prompt kopierst.**

---
