# 提示词库 · 木偶戏 × 二次元手书

---

## 分型选择表

| 想要什么 | 选 | 年代锚点词（必须写） |
|---|---|---|
| 提线木偶角色立绘 / 单人 | **M1** | `1990s Japanese TV animation character cel` |
| 剧场台口 / 幕布 / 后台 / 观众席 | **M2** | `1990s Japanese TV animation background art` |
| 皮影剪影 / 背光屏 | **M3** | `pierced leather shadow puppet` |

三支不要混写。混写实测结果 = 现代霓虹插画（平涂率 5.3%）。

---

## 模板 M1 · 提线木偶角色

```
cel-animation key art, hand-painted production cel, opaque gouache on paper,
two discrete shadow steps, hard shadow terminator line, flat opaque color fills, no gradient shading

1990s Japanese TV animation background art, muted practical lighting, limited palette of five colors,
shadows are cool blue-violet only inside the shadow shapes, the base local color of every surface
stays its own color, equal areas of warm lit surfaces and cool shadow blocks

a hand-painted wooden marionette of a girl, full figure hanging in mid air,
thin cotton strings running from her wrists, shoulders and head up out of the top of the frame,
carved wooden limbs with visible pegged joints, a simple cloth dress in dusty rose,
painted wooden face with a small closed mouth and dark dot eyes, stiff straight wooden posture

a quiet rehearsal in an empty theatre, dust in the light, restraint and melancholy

hard requirements:
- small hard-edged highlight chips, each smaller than a fingernail, no mirror-like sheen
- flat two tone skin with a hard shadow boundary, no soft airbrush shading
- crisp terminator line, two discrete shadow steps, no third step
- keep the base local color of wood and cloth unchanged, do not tint the whole scene blue
- exactly one saturated accent color, everything else stays desaturated
- background: flat solid #EFE9DE, no gradient, no vignette
- no smooth gradient blending, no pure black shadow, no grey shadow, no glow, no lens flare
- all signs are plain colored rectangles, no writing, no characters, no letters, no kana, no kanji
- no stars, no national emblem, no flag, no logo, no modern typeface

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

> ⚠️ 这套模板本轮实测成立（`m1-puppet-girl` / `m1-puppet-boy`），但注意：**主体里写
> `in an empty theatre` 时模型仍会画满背景**。要纯色背景就把那句改成
> `in an empty studio` 或 `against a plain paper backdrop`。

### 变体 · 关节特写

把主体段换成：

```
an extreme close up of the shoulder joint of a wooden marionette,
a round pegged wooden joint where the upper arm meets the shoulder, chipped paint showing bare wood,
one cotton string tied in a small knot and running out of frame,
carved wood grain, worn lacquer, tiny cracks

raking side light from a theatre lamp, quiet and tactile
```

### 变体 · 线与控制杆

```
a close up of the strings of a marionette,
four thin cotton strings running vertically, one string branching into two,
they pass over the pale wooden head of the puppet below,
the cross-shaped wooden control bar is barely visible at the very top edge,
strong backlight, the strings catch a thin hard highlight
```

### 变体 · 彩绘面部

```
the painted wooden face of a marionette seen from the front,
carved wood, round cheeks, small painted red lips, thin black brows painted on,
chipped paint at the hairline, visible wood grain, no hair

warm lamp light from the left, gentle and slightly uncanny
```

### 变体 · 角色设定稿

```
an anime character design sheet of a wooden marionette,
three views of the same puppet on one sheet, front view, side view and back view,
flat cel painted on cream paper, thin ink line over flat gouache,
small hand written annotation marks that are illegible scribbles, no readable letters

a designer working page, clean and practical
```
+ 追加：`the sheet shows exactly three views of the same puppet, spaced evenly in a row`

---

## 模板 M2 · 剧场背景美术

```
cel-animation background art, hand-painted production cel, opaque gouache on board,
flat opaque color fields, two discrete shadow steps, hard shadow terminator line, no gradient shading

1990s Japanese TV animation background art, muted practical lighting, limited palette of five colors,
shadows are cool blue-violet only inside the shadow shapes, the base local color of every surface
stays its own color

the interior of a small old marionette theatre seen from the audience,
a decorated proscenium arch, heavy velvet curtain in deep red drawn partly open,
warm lamp light spilling from the stage, dark empty seating in the foreground,
low information density background, large flat color areas, simplified shapes, no fine clutter

before the performance, dust in the light, quiet anticipation

hard requirements:
- exactly one saturated accent color, on the curtain, everything else stays desaturated
- keep the base local color of wood, cloth and curtain unchanged, do not tint the whole scene blue
- background: flat solid pale warm tone, no gradient, no vignette
- no smooth gradient blending, no pure black shadow, no grey shadow, no glow, no lens flare
- all signs are plain colored rectangles, no writing, no characters, no letters, no kana, no kanji
- no stars, no national emblem, no flag, no logo

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

### 变体 · 提线师（台口上方）

```
a puppeteer standing behind the puppet stage seen from the audience,
only the upper body and hands are visible above the stage lip,
both hands gripping a cross-shaped wooden control bar with many strings running down,
the puppeteer wears a dark coat, face partly in shadow,
a single hard stage light from the front

the working theatre, quiet concentration
```
+ 追加：`exactly two hands grip the control bar, strings run down between and around the fingers`

### 变体 · 舞台地面与影

```
the bare wooden stage floor of a puppet theatre seen from a low angle,
long sharp shadows of a marionette and of many thin strings falling across the planks,
the shadow of the puppet lies stretched and distorted on the floor,
the edge of the stage lip in the foreground

a single hard overhead spotlight, stark and theatrical
```

### 变体 · 后台

```
behind the stage of a marionette theatre,
ropes and pulleys hanging in the dark, a ladder, folded cloth flats leaning against the wall,
one bare bulb throwing a small pool of light, the rest in deep cool shadow,
low information density, large flat color areas, simplified shapes, no fine clutter

the hidden machinery of the theatre, quiet and dusty
```

### 变体 · 观众席

```
the audience of a small puppet theatre seen from behind the rows,
rows of simple wooden benches with a few seated silhouettes of children and adults,
the lit stage opening visible in the distance at the front,
the audience area in cool shadow, the stage opening warm

a small evening performance, warm and intimate
```

---

## 模板 M3 · 皮影剪影

```
cel-animation key art, hand-painted production cel, opaque gouache on paper,
flat opaque color fills, hard edges only, no gradient shading

1990s Japanese TV animation background art, limited palette of four colors,
a shadow puppet theatre, a flat screen lit from behind by one lamp,
a pierced leather shadow puppet of a slender figure with an elaborate headdress,
seen only as a crisp dark silhouette on the warm glowing screen,
the puppeteer's two hands visible at the bottom edge holding small bamboo rods

a shadow play at night, warm and mysterious

hard requirements:
- the puppet is a flat silhouette with cut-out ornament, no interior shading, no gradient
- the screen glow is a flat warm color area, no gradient, no vignette
- no smooth gradient blending, no glow bloom, no lens flare, no depth of field blur
- no writing, no characters, no letters, no kana, no kanji, no symbols
- no stars, no national emblem, no flag, no logo

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

### 变体 · 杖头木偶

```
a rod puppet of a court figure with a painted wooden face and a tall headdress,
two thin bamboo rods attached to the neck and to one arm, held from below,
the figure is held above a small stage, the rods clearly visible,
flat cel painted, carved wood and cloth

a folk stage, warm and ceremonial
```

---

## 模板 X · 现代对照组（负向反写）

做「手书 vs 现代」对照时，**负向词要反过来写**。否则模型仍按赛璐璐画，差异出不来。

```
modern digital anime illustration, smooth airbrush rendering, soft gradient shading,
volumetric glow, glossy specular sheen on the skin, cinematic rim light

a wooden marionette of a girl hanging in mid air by thin strings,
soft painterly rendering, 3D influenced cel shading, glossy digital finish, bloom on the highlights

a polished digital art poster, dreamy and weightless

hard requirements:
- deliberately smooth gradient shading and large soft glossy highlights
- background: soft warm vignette gradient, bloom, glowing edges
- no flat opaque color fills, no hard terminator line, no paper texture, no halftone dots

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

> 本轮 `m1-modern-compare` 实测验证成立：出来是柔渐变 + 大镜面高光 + 发光边缘，
> 与 M1 的硬边阴影 + 小硬点高光 + 纸纹构成有效对照。

---

## 负向词库（按需组合，别整段照抄）

```
【禁渐变与柔光】
no smooth gradient blending, no soft airbrush shading, no specular sheen, no volumetric glow

【禁灰暗部】
no pure black shadow, no grey shadow, no muddy shadow

【禁现代渲染】
no modern game CG rendering, no lens flare, no depth of field blur, no bloom, no bokeh

【禁伪文字】← 最常漏
all signs are plain colored rectangles, no writing, no characters, no letters, no kana, no kanji, no symbols
the title block is a blank geometric shape with no letterforms, no characters, no writing

【禁标志】
no stars, no national emblem, no flag, no logo, no modern typeface, no barcode

【禁镜面高光】
no mirror-like sheen, no large soft specular, no large bright area

【禁背景过曝】
no vignette, no bloom on the background, no gradient in the background
```

---

## 常用句式速查

| 想要 | 直接抄这句 |
|---|---|
| 阴影硬转折 | `hard shadow terminator line, two discrete shadow steps, no third step` |
| 冷暗部不污染固有色 | `shadows are cool blue-violet only inside the shadow shapes, the base local color of every surface stays its own color` |
| 冷暖对位 | `equal areas of warm lit surfaces and cool shadow blocks` |
| 高光小硬点 | `small hard-edged highlight chips, each smaller than a fingernail` |
| 高光要出得来 | `exactly four small hard-edged highlight chips on the puppet's shoulder and the wooden joints, each one clearly separated` |
| 只有一个饱和色 | `exactly one saturated accent color, everything else stays desaturated` |
| 背景独立字段 | `background: flat solid #EFE9DE, no gradient, no vignette` |
| 背景低密度 | `low information density background, large flat color areas, simplified shapes, no fine clutter` |
| 平面皮肤 | `flat two tone skin with a hard shadow boundary, no soft airbrush shading` |
| **点名木偶** | `hand-painted wooden marionette` + `carved wooden limbs with visible pegged joints` |
| **写全线** | `thin cotton strings running from her wrists, shoulders and head up out of the top of the frame` |
| **木偶是僵的** | `stiff straight wooden posture` |
| **操纵杆** | `cross-shaped wooden control bar with many strings running down` |
| **皮影别变剪纸** | `pierced leather shadow puppet` + `seen only as a crisp dark silhouette on the backlit screen` |
| 纸感 | `ink misregistration, paper grain, visible halftone dots, slight color bleed` |

---

## 调用方式

```bash
# req.json
{"requests":[{"prompt":"<上面四段式全文>","aspect_ratio":"16:9","resolution":"2K","output_file":"a.jpg"}]}

image-gen-tool generate_image --args-file req.json
# 成功后：image-gen-tool get_asset_url <node_id>   → download_url
```

单批 ≤ 8 张。比例词会往更极端读（`half the canvas` 实测过冲），下调一档并加
`restrained, subdued, earthy`。不要写 `haze`（会被字面执行，把彩度压到 15% 以下）。
