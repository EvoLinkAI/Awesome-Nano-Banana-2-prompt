<a id="case-250"></a>
### 案例 250: [星舰驾驶舱数据图重打光](https://evolink.ai/nano-banana-3-prompts) (作者 [@ALSK_ai](https://x.com/ALSK_ai))

[查看原帖](https://x.com/ALSK_ai/status/2130707662077898957)

[返回案例画廊](../../README_zh-CN.md#case-250)

**作者用同一张星舰驾驶舱图比较 Nano Banana 3、GPT Image 2.6 的编辑与数据图，并以 Depth Anything V2 作为深度图基线，最后对照 WebGL 实时重打光效果。文中测量只代表这次实测。**

[补充来源 1](https://x.com/ALSK_ai/status/2130707665504567341)

类型: Benchmark | 日期: 2026-12-10

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-1.jpg" alt="星舰驾驶舱数据图重打光"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-2.jpg" alt="星舰驾驶舱数据图重打光"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-3.jpg" alt="星舰驾驶舱数据图重打光"></a>

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130707662077898957/image-4.jpg" alt="星舰驾驶舱数据图重打光"></a>

## 提示词

```
1. 法线图 Normal
Convert this exact 16:9 image into a clean, physically accurate view-space RGB surface normal map, preserving EVERY SINGLE PIXEL POSITION, silhouette, perspective line, and object geometry with 100% strict pixel-for-pixel alignment. Do not move, resize, crop, or omit any object. Flat horizontal floor facing up is bright green (RGB ~128,255,128), surfaces facing straight toward the camera are periwinkle blue-purple (RGB ~128,128,255), left walls facing right are cyan-teal, right walls facing left are pink-coral-orange, curved cylindrical energy canisters and spheres have smooth normal gradients. No lighting, no shadows, no albedo textures, no text, pure RGB normal map only.

2. 深度图 Depth
Convert this exact 16:9 image into a clean, smooth monochrome grayscale depth map, preserving EVERY SINGLE PIXEL POSITION, silhouette, perspective line, and object geometry with 100% strict pixel-for-pixel alignment. Closest foreground objects are bright white, midground walls, energy racks, and warp core smoothly transition through mid-gray, far back console is dark gray, and outer deep space through the central viewport is pure black (RGB 0,0,0). Smooth continuous depth gradients, clean sharp edges at silhouettes, pure grayscale only, no color, no lighting highlights, no textures.

3. 空架子图 Empty Shelf
Edit this exact 16:9 pixel art image while preserving EVERY OTHER PIXEL with 100% strict pixel-for-pixel alignment: REMOVE ONLY all the glowing energy core canisters and glowing crystals sitting on the four recessed side wall shelf racks (left and right walls), replacing them cleanly with empty dark recessed metallic shelf interiors matching the exact pixel art style and lighting. KEEP EVERYTHING ELSE 100% IDENTICAL AND UNMOVED.
```
