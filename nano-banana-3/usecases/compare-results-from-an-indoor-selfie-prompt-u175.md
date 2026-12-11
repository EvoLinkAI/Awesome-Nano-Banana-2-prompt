<a id="case-32"></a>
### Case 32: [Compare results from an indoor selfie prompt](https://evolink.ai/nano-banana-3-prompts) ( by [@Bhavani_00007](https://x.com/Bhavani_00007))

[Original post](https://x.com/Bhavani_00007/status/2130355094504046741)

[Back to Gallery](../README.md#case-32)

**The creator publishes JSON for the shared instruction. The source does not explicitly label each output by model.**

[Additional creator source 1](https://x.com/Bhavani_00007/status/2130355404710482193)

Type: Evaluation | Date: 2026-12-08

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pbs.twimg.com/media/HZCJ4eOaQAAp5M5.jpg" alt="Compare results from an indoor selfie prompt"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pbs.twimg.com/media/HZCJ7i-aIAAdier.jpg" alt="Compare results from an indoor selfie prompt"></a>

## Original prompt

```
{
  "meta": {
    "image_quality": "High",
    "image_type": "Photo",
    "resolution_estimation": "Approximately 900x1600"
  },
  "global_context": {
    "scene_description": "A close-up selfie of a young woman indoors in a bedroom setting. She is sitting upright in the foreground facing the camera with a neutral to slightly inquisitive expression, dressed nicely and modestly in a tailored emerald green long-sleeve dress with a high crew neckline that provides full coverage. Behind her is a bed with pillows and a blanket, a desk with stacked books or notebooks, and a wall decorated with string lights emitting a warm glow. The room appears casual and lived-in.",
    "time_of_day": "Night (inferred from artificial lighting and warm indoor ambiance)",
    "weather_atmosphere": "Indoor",
    "lighting": {
      "source": "Artificial",
      "direction": "Front-facing and slightly overhead",
      "quality": "Soft",
      "color_temp": "Warm"
    }
  },
  "color_palette": {
    "dominant_hex_estimates": ["#CFA08C", "#A67C6B", "#E3C7B8", "#1E5631", "#6A5A54", "#B8AFA8"],
    "accent_colors": ["emerald green", "pink", "beige", "brown", "gray"],
    "contrast_level": "Medium"
  },
  "composition": {
    "camera_angle": "Eye-level",
    "framing": "Medium close-up",
    "depth_of_field": "Shallow",
    "focal_point": "The woman's face"
  },
  "objects": [
    {
      "id": "obj_001",
      "label": "woman",
      "category": "Person",
      "location": "Center foreground",
      "prominence": "Foreground",
      "visual_attributes": {
        "color": "Light skin tone with pink undertones",
        "texture": "Smooth skin with slight natural texture and redness on cheeks",
        "material": "Biological",
        "state": "Natural",
        "dimensions_relative": "Dominant in frame"
      },
      "micro_details": [
        "Subtle redness on both cheeks",
        "Defined eyebrows with individual hair strands visible",
        "Long eyelashes enhanced with mascara",
        "Slight shine on nose and forehead from lighting",
        "Lips slightly parted with natural pink tone",
        "Small shadow under lower lip",
        "Fine baby hairs visible near hairline",
        "Delicate gold necklace worn over the high neckline"
      ],
      "pose_or_orientation": "Sitting upright, facing directly forward at eye level",
      "text_content": null
    },
    {
      "id": "obj_002",
      "label": "dress",
      "category": "Clothing",
      "location": "Lower center foreground",
      "prominence": "Foreground",
      "visual_attributes": {
        "color": "Emerald green",
        "texture": "Soft matte woven cotton-blend fabric",
        "material": "Fabric",
        "state": "Neat, modest, and well-tailored",
        "dimensions_relative": "Fully covering shoulders, chest, and arms"
      },
      "micro_details": [
        "High, modest crew neckline with full coverage",
        "Structured long sleeves",
        "Clean stitching along the collar and shoulders",
        "Natural soft fabric folds"
      ],
      "pose_or_orientation": "Worn by the woman",
      "text_content": null
    }
  ]
}
```
