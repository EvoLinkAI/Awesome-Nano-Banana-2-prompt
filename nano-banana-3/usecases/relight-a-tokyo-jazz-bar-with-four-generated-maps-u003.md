<a id="case-23"></a>
### Case 23: [Relight a Tokyo jazz bar with four generated maps](https://evolink.ai/nano-banana-3-prompts) ( by [@m4lkxx](https://x.com/m4lkxx))

[Original post](https://x.com/m4lkxx/status/2130493992408437166)

[Back to Gallery](../README.md#case-23)

**The author publishes five prompts for a base image, albedo, normals, depth and roughness. Neon builds the WebGL viewer. The video shows the combined result.**

[Additional creator source 1](https://x.com/m4lkxx/status/2130493995222454618)

Type: Integration | Date: 2026-12-09

[Watch full video 1](https://video.twimg.com/amplify_video/2130492111992561664/vid/avc1/640x360/TGGvp5EM1LfFFysW.mp4)

<a href="https://evolink.ai/nano-banana-3-prompts"><img src="https://pbs.twimg.com/amplify_video_thumb/2130492111992561664/img/Aj1UHooDq7YsPtXo.jpg" alt="Relight a Tokyo jazz bar with four generated maps"></a>

## Original prompt

### Prompt 1

```
Wide 16:9 straight-on eye-level interior photograph of an intimate vintage Tokyo jazz bar counter, peeling plaster and exposed brick wall, antique mirror, chrome espresso machine, copper kettle, brass lamp, floating shelf with whiskey decanters and fern, turntable, two bentwood barstools in front. Soft flat overcast daylight, minimal shadows, no glowing lights.
```

### Prompt 2

```text
Using the attached image as exact 1-to-1 pixel reference, produce a flat unlit diffuse albedo texture map. Remove all directional lighting, shadows, and reflections while keeping every object and texture in the exact same pixel position.
```

### Prompt 3

```text
Convert the attached image into a high-precision tangent-space surface normal map in standard RGB encoding. Exact 1-to-1 pixel alignment, full 3D object curvature and fine micro-surface relief.
```

### Prompt 4

```text
Convert the attached image into a smooth continuous grayscale depth map with exact 1-to-1 pixel alignment. Pure white for closest foreground objects, mid-gray for midground, dark gray for the back wall. Crisp silhouettes, no textures or lighting.
```

### Prompt 5

```text
Convert the attached image into a grayscale PBR roughness map with exact 1-to-1 pixel alignment. Pure black for mirror glass, chrome, brass, copper, and glass bottles; mid-gray for varnished wood; pure white for rough matte plaster, brick, fabric, and leaves.
```
