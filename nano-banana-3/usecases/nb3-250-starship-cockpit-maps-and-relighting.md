<a id="case-250"></a>
### Case 250: [Starship Cockpit Maps and Relighting](https://evolink.ai/nano-banana-3-prompts) (by [@ALSK_ai](https://x.com/ALSK_ai))

[Original post](https://x.com/ALSK_ai/status/2130707662077898957)

[Back to Gallery](../README.md#case-250)

**The author compares Nano Banana 3 and GPT Image 2.6 on cockpit edits and maps, uses Depth Anything V2 as a depth baseline, and compares the resulting live WebGL relighting. The measurements are from the author's test.**

[Supporting source 1](https://x.com/ALSK_ai/status/2130707665504567341)

Type: Benchmark | Date: 2026-12-10

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-1.jpg" alt="Starship Cockpit Maps and Relighting"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-2.jpg" alt="Starship Cockpit Maps and Relighting"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-3.jpg" alt="Starship Cockpit Maps and Relighting"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-4.jpg" alt="Starship Cockpit Maps and Relighting"></a>

## Prompt

```
1. 法线图 Normal
Convert this exact 16:9 image into a clean, physically accurate view-space RGB surface normal map, preserving EVERY SINGLE PIXEL POSITION, silhouette, perspective line, and object geometry with 100% strict pixel-for-pixel alignment. Do not move, resize, crop, or omit any object. Flat horizontal floor facing up is bright green (RGB ~128,255,128), surfaces facing straight toward the camera are periwinkle blue-purple (RGB ~128,128,255), left walls facing right are cyan-teal, right walls facing left are pink-coral-orange, curved cylindrical energy canisters and spheres have smooth normal gradients. No lighting, no shadows, no albedo textures, no text, pure RGB normal map only.

2. 深度图 Depth
Convert this exact 16:9 image into a clean, smooth monochrome grayscale depth map, preserving EVERY SINGLE PIXEL POSITION, silhouette, perspective line, and object geometry with 100% strict pixel-for-pixel alignment. Closest foreground objects are bright white, midground walls, energy racks, and warp core smoothly transition through mid-gray, far back console is dark gray, and outer deep space through the central viewport is pure black (RGB 0,0,0). Smooth continuous depth gradients, clean sharp edges at silhouettes, pure grayscale only, no color, no lighting highlights, no textures.

3. 空架子图 Empty Shelf
Edit this exact 16:9 pixel art image while preserving EVERY OTHER PIXEL with 100% strict pixel-for-pixel alignment: REMOVE ONLY all the glowing energy core canisters and glowing crystals sitting on the four recessed side wall shelf racks (left and right walls), replacing them cleanly with empty dark recessed metallic shelf interiors matching the exact pixel art style and lighting. KEEP EVERYTHING ELSE 100% IDENTICAL AND UNMOVED.
```
