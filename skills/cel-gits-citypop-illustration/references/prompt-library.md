# 提示词库 · 赛璐璐 × 攻壳机动队 × City Pop

## 分型选择表

| 想要什么 | 选 | 年代锚点词（必须写） |
|---|---|---|
| 平面角色、原画、背景美术、设定稿 | **A** | `1990s Japanese TV animation background art` |
| 冷调都市夜景、硬光、工业场景 | **B** | `1995 anime film cyberpunk` |
| 唱片封面、日落、铬金属、暖冷对位 | **C** | `1980s Japanese city pop album cover` |

三支不要混写。混写实测结果 = 现代霓虹插画（平涂率 5.3%）。

---

## 模板 A · 赛璐璐原画

```
cel-animation key art, hand-painted production cel, opaque gouache on paper,
two discrete shadow steps, hard shadow terminator line, flat opaque color fills, no gradient shading

1990s Japanese TV animation background art, muted practical lighting, limited palette of five colors,
shadows are cool blue-violet only inside the shadow shapes, the base local color of every surface
stays its own color, equal areas of warm lit surfaces and cool shadow blocks

quiet damp late afternoon, a girl seen from behind on a rooftop with a water tank,
restraint and nostalgia, no drama

hard requirements:
- small hard-edged highlight chips, each smaller than a fingernail, no mirror-like sheen
- flat two tone skin with a hard shadow boundary, no soft airbrush shading
- crisp terminator line, two discrete shadow steps, no third step
- keep the base local color of walls, tank and rooftop unchanged, do not tint the whole scene blue
- background: flat solid pale sky, distant low-detail city silhouette, large flat color areas
- no smooth gradient blending, no pure black shadow, no grey shadow, no glow, no lens flare
- no stars, no national emblem, no flag, no logo, no modern typeface

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

**角色版（改这几处）**：`anime character cel sheet, hand-painted animation cel, one character only` ＋
`flat two tone skin, one hard shadow shape` ＋ `background: flat solid light warm grey, no gradient, no vignette, no props`

---

## 模板 B · 攻壳机动队都市夜景

```
hand-painted anime background art, gouache on board, dense industrial city street at night,
single hard light source, deep shadow blocks, thin ink line over painted flats

1995 anime film cyberpunk backstreet, dim fluorescent and neon signage, wet asphalt reflections,
shadows are cool blue-violet only inside the shadow shapes, walls and shutters keep their own local
brown grey and olive colors, muted desaturated base with exactly one saturated accent,
low information density background, large flat color areas, simplified shapes, no fine clutter

humid crowded surveillance atmosphere, quiet menace, industrial clutter kept flat and simple

hard requirements:
- shadow blocks hard edged, value compressed into three steps
- exactly one saturated accent color, on a single neon sign, everything else stays desaturated
- do not tint the whole scene blue, keep local colors of walls, pipes and shutters
- all signs are plain colored rectangles, no writing, no characters, no letters, no kana, no kanji, no symbols
- no smooth gradient sky, no neon glow bloom, no modern game CG rendering
- no lens flare, no depth of field blur, no modern typography, no hologram UI
- background: flat solid wet asphalt tone, no gradient, no vignette
- no stars, no national emblem, no flag, no logo

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

**工业背景版（改这几处）**：`industrial structure interior, pipes and catwalks, single hard overhead light` ＋
`oil refinery pipes, grating, riveted steel, no people` ＋ `background: flat solid concrete tone`

---

## 模板 C · City Pop 封面

```
1980s Japanese city pop album cover, screen print and airbrush illustration,
hard edge color areas for chrome and highlights, smooth gradient reserved for sky and sea only

sunset over a coastal highway, a sedan driving away, warm orange and pink against dusk blue and cyan,
chrome trim with seven step metallic ramps, a solid geometric color area as the title block,
the title block is a blank geometric shape with no letterforms, no characters, no writing, no symbols

light nostalgic air, cruising feeling, glossy 1980s pop sleeve energy

hard requirements:
- sky and sea may use a smooth gradient, everything else uses flat color areas
- chrome with a secondary bounce light along the lower edge, no flat plastic grey
- small hard-edged highlight chips on the car body, no mirror-like sheen
- background: flat solid sunset sky, no vignette
- no smooth gradient on the car, no smooth gradient on the road
- no stars, no national emblem, no flag, no logo, no readable text, no characters, no writing

ink misregistration, paper grain, visible halftone dots, slight color bleed
```

**更硬的变体（实测平涂率 17.4 → 43.4）**：把天空换成
`the sky is three flat horizontal bands, no gradient anywhere in the picture`，
并写 `six small hard-edged highlight chips on the chrome trim of the car window, each one separated`。

**铬金属特写版**：
```
1980s Japanese product illustration, airbrush on illustration board,
chrome and holographic hard edge color areas, screen print look
a chrome cylinder object with a holographic label, seven step metallic ramp from white through
silver grey to near black, holographic areas as hard edge blocks of magenta cyan gold and violet
- chrome ramp: white, pale silver, mid grey, dark grey, near black, five to seven visible steps
- secondary bounce light along the lower edge of the chrome, no flat plastic grey
- holographic areas are hard edge color blocks, no smooth rainbow gradient
- background: flat solid pale yellow, no gradient, no vignette
```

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
| 高光要出得来（写数量+位置） | `exactly four small hard-edged highlight chips on the water tank rim and the metal edges, each one clearly separated` |
| 只有一个饱和色 | `exactly one saturated accent color, everything else stays desaturated` |
| 背景独立字段 | `background: flat solid #F4F0E6, no gradient, no vignette` |
| 背景低密度 | `low information density background, large flat color areas, simplified shapes, no fine clutter` |
| 平面皮肤 | `flat two tone skin with a hard shadow boundary, no soft airbrush shading` |
| 铬金属不塑料 | `secondary bounce light along the lower edge, no flat plastic grey` |
| 纸感 | `ink misregistration, paper grain, visible halftone dots, slight color bleed` |

---

## 调用方式

```bash
# req.json
{"requests":[{"prompt":"<上面四段式全文>","aspect_ratio":"16:9","resolution":"2K","output_file":"a.jpg"}]}

image-gen-tool generate_image --args-file req.json
image-gen-tool get_asset_url <node_id>   # → download_url
```

单批 ≤ 8 张。比例词会往更极端读（`half the canvas` 实测过冲），下调一档并加
`restrained, subdued, earthy`。不要写 `haze`（会被字面执行，把彩度压到 15% 以下）。
