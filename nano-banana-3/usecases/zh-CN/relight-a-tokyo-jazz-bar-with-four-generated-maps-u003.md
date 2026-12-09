<a id="case-23"></a>
### 案例 23: [东京爵士吧的底图与四种贴图](https://x.com/m4lkxx/status/2130493992408437166) ( 作者 [@m4lkxx](https://x.com/m4lkxx))

[返回案例画廊](../../README_zh-CN.md#case-23)

**作者公开底图、反照率、法线、深度与粗糙度五条提示词。Neon 制作 WebGL 浏览器，视频展示组合后的重打光过程。**

[作者补充来源 1](https://x.com/m4lkxx/status/2130493995222454618)

类型: Integration | 日期: 2026-12-09

[播放完整视频 1](https://video.twimg.com/amplify_video/2130492111992561664/vid/avc1/640x360/TGGvp5EM1LfFFysW.mp4)

<a href="https://video.twimg.com/amplify_video/2130492111992561664/vid/avc1/640x360/TGGvp5EM1LfFFysW.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2130492111992561664/img/Aj1UHooDq7YsPtXo.jpg" alt="东京爵士吧的底图与四种贴图"></a>

## 原始提示词

### 指令 1

```
Wide 16:9 straight-on eye-level interior photograph of an intimate vintage Tokyo jazz bar counter, peeling plaster and exposed brick wall, antique mirror, chrome espresso machine, copper kettle, brass lamp, floating shelf with whiskey decanters and fern, turntable, two bentwood barstools in front. Soft flat overcast daylight, minimal shadows, no glowing lights.
```

### 指令 2

```text
Using the attached image as exact 1-to-1 pixel reference, produce a flat unlit diffuse albedo texture map. Remove all directional lighting, shadows, and reflections while keeping every object and texture in the exact same pixel position.
```

### 指令 3

```text
Convert the attached image into a high-precision tangent-space surface normal map in standard RGB encoding. Exact 1-to-1 pixel alignment, full 3D object curvature and fine micro-surface relief.
```

### 指令 4

```text
Convert the attached image into a smooth continuous grayscale depth map with exact 1-to-1 pixel alignment. Pure white for closest foreground objects, mid-gray for midground, dark gray for the back wall. Crisp silhouettes, no textures or lighting.
```

### 指令 5

```text
Convert the attached image into a grayscale PBR roughness map with exact 1-to-1 pixel alignment. Pure black for mirror glass, chrome, brass, copper, and glass bottles; mid-gray for varnished wood; pure white for rough matte plaster, brick, fabric, and leaves.
```
