# 圣诞元素 · 提示词库

> 5 套可直接抄用的完整提示词。四段式结构：**媒介与技法 / 审美与年代锚点 / 氛围 / 硬性要求 + 负向**，尾部**纸感三件套**，背景写成**独立字段**。

## 通用结构模板

```
媒介与技法：<cel-shaded / flat opaque fills / hard-edged shadows / no gradient shading>
审美与年代锚点：<年代 + 地域 + 品类，含一个具体参照>
氛围：<时间 + 天气/室内 + 光线倾向>
硬性要求：<数量 + 位置 + 形状，一条一句>
负向：no smooth gradient, no soft glow bloom, no photorealistic rendering, ...
纸感三件套：paper texture, visible brush strokes, warm off-white paper.
background: flat solid #xxxxxx, no gradient, no vignette.
```

**三条不能省**：
1. `no gradient` 必须在负向里，且**要反写**（要柔就写 `deliberately smooth gradient shading`）。
2. `background:` 必须独立成行，塞进 negative 无效。
3. 硬性要求里写**数量 + 位置**，不要写形容词。

---

## P1 · 圣诞主视觉（赛璐璐 + 手书）

```
cel-shaded anime illustration of a single decorated christmas tree in a dark room,
flat opaque color fills, hard-edged shadows, clean linework, no gradient shading.
mid-2000s Japanese game key visual, crisp cel animation craft.
cozy Christmas Eve night, deep blue-violet shadows, warm window light from the left.
The christmas tree has three distinct hard-edged tiers, slightly asymmetric with uneven tier spacing.
Exactly seven round ornaments, each with one small hard-edged highlight dot.
A gold five-point star sits on top.
String lights around the tree use three solid-color halo circles per bulb:
outer halo solid circle, inner halo solid circle, and a small solid core dot — never a radial gradient.
no smooth gradient, no soft glow bloom, no photorealistic rendering, no 3D render,
no photorealistic snow, no modern flat-vector corporate style.
paper texture, visible brush strokes, warm off-white paper.
background: flat solid #2E5D46, no gradient, no vignette.
```

## P2 · 手书贺卡封面

```
hand-lettered greeting card illustration, ink brush calligraphy on textured paper,
gouache flat color.
1970s Japanese letterpress holiday card, restrained composition, one-line brush economy.
quiet winter morning, muted paper background, restrained festive accents.
The large chinese brush title 圣诞快乐 is brushed by hand with visible brush strokes and ink texture,
placed in the upper area and occupying about one quarter of the card width.
One square vermilion seal stamp sits in the lower right corner.
Exactly three small ornaments hang in the upper right corner of the card.
No more than four decorative elements on the whole card.
The left half of the card is empty paper.
no gradient, no drop shadow, no 3D bevel, no emboss, no vector clipart look,
no fake decorative symbols, no modern minimal sans-serif typography.
paper texture, visible brush strokes, warm off-white paper.
background: flat solid #F3EAD8, no gradient, no vignette.
```

## P3 · 角色立绘（圣诞 outfit）

```
cel-shaded anime character illustration of one young woman in a winter scarf standing on a snowy street,
flat opaque color fills, two-step hard-edged shading, clean line art.
Japanese anime game character art, crisp cel craft, mid-2000s.
Christmas Eve street, snow falling, warm streetlamp glow from the upper left.
The shadow side of her face and coat is tinted cool violet while the original red and cream hues are kept.
Highlights are small hard dots no larger than one twelfth of her face width, on her cheek, nose tip and hair.
The scarf has two lit edges and one shaded fold.
Exactly four flat six-point snowflakes fall in the foreground.
no smooth gradient, no airbrush, no soft rim light, no bloom, no 3D render, no photorealistic skin.
paper texture, visible brush strokes, warm off-white paper.
background: flat solid #2E5D46, no gradient, no vignette, no props.
```

## P4 · 复古圣诞卡（限色印刷）

```
vintage screen-printed holiday card, limited spot-color palette, bold ink outline,
flat fills with halftone shading.
1960s Scandinavian printed christmas card, three-color separation, slightly misregistered edges.
frosty window morning, simple and graphic.
Exactly four colors used: deep red, pine green, warm cream, gold.
The pine tree is a stack of three flat triangles with hard edges and no gradients.
Gold accents are flat shapes, not metallic reflections.
Halftone dot texture appears only inside the shadow shapes.
The printed registration is slightly off so the red layer sits a little high against the green.
no gradient, no glossy reflection, no photorealistic lighting, no modern minimalism, no drop shadow.
paper texture, visible brush strokes, warm off-white paper.
background: flat solid #F5EAD8, no gradient, no vignette.
```

## P5 · 反向对照（现代插画对照组）

```
deliberately smooth gradient shading, soft airbrushed volumetric light, glossy reflective surfaces,
photorealistic snowflakes, no flat opaque color fills, soft glowing bokeh,
dreamy atmospheric haze, polished modern digital painting of a christmas tree scene.
```

**用途**：专门用来测判别指标。如果这版反而画出了硬边色块，说明正向提示词没写透。
**注意**：这版**没有** `paper texture` 和 `background:` 独立字段——对照组要干净，否则两边都跑到同一个区间。

---

## 参数变体速查

| 想改什么 | 加/改哪句 |
|---|---|
| 树要不对称 | `slightly asymmetric, uneven tier spacing` |
| 挂件数量 | `exactly seven round ornaments` |
| 高光位置 | `each with one small hard-edged highlight dot in the upper left` |
| 高光大小 | `no larger than one twelfth of the face width` |
| 缎带折面 | `the ribbon is faceted: two lit edges and two shaded folds` |
| 灯串光晕 | `three solid-color halo circles per bulb, never a radial gradient` |
| 天空硬边 | `the sky is a flat single color band with no gradient at all` |
| 暗部冷紫 | `shadow side tinted cool violet #4A3F63 with the original hue kept` |
| 局部暖 | `the rest of the room stays cold blue and does not receive warm light` |
| 元素上限 | `no more than four decorative elements on the whole card` |
| 雪花形状 | `flat white six-point polygon` |
| 伪字压制 | `all signs are plain colored rectangles, no writing, no kana` |

## 顺序建议

1. 先只写「一个主体 + 背景」，跑通形状。
2. 加分层与数量。
3. 加光晕 / 高光细节。
4. 最后加纸感三件套和手写标题。

一次加太多，返修时定位不到是哪一项出的问题。
