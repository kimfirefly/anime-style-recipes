# 提示词库 · 梵高 / 印象派 / 二次元转译

> 结构固定为 **四段式**：媒介 + 技法 + 审美 + 氛围 + 负向词。
> **所有模板都已实测回测**（2026-11-07，8 张样张），下方标了 v1 翻车点的已修正版本。
> 通用尾巴 `ink misregistration, paper grain, visible halftone dots` 所有模板都已包含，不再重复标注。

---

## 使用规则（先读这三条）

1. **一版一支。** 每条模板属于固定分支，不要拼接。
2. **主体句写死。** `a young woman in a grey coat standing beside a canal` 这种具体描述，
   比 `a girl` 稳定得多。数量也写死：`three identical small boats`。
3. **比例用数字。** `sparse vivid accents` 不如 `vivid accents on 15 percent of the canvas` 稳。

---

# A 支 · 梵高 / 厚涂写实

## A-1 单色相统治（向日葵）

```
oil painting of a still life of sunflowers in a rough earthenware vase on a wooden table,
thick impasto with visible parallel brushstrokes along a single -28 degree load-bearing axis,
saturated chrome yellow accents covering at least half the canvas,
high chroma yellow blocks scattered over a muted olive brown underpainting,
deep blue-violet shadows instead of black, visible canvas weave showing through the paint,
warm glowing daylight
```
```
no smooth gradient blending, no pure black shadow, no grey shadow, no airbrush,
no flat vector fill, no 3d render, no frame, no stars, no national emblem, no smooth surface
```
**目标区间**：边缘 45–58% / 彩度 ≥ 55% / 高彩区 ≥ 60% / 冷暗部 ≤ 5%

## A-2 冷暗部夜景（奥维尔）

```
oil painting of an orchard under a deep cobalt blue night sky,
thick impasto with visible directional brushstrokes along one -28 degree axis,
restrained muted cobalt blue and ultramarine accents on about a third of the canvas,
the rest a muted earth underpainting of ochre and deep green,
cold blue-violet shadows falling across the lower third instead of black,
subdued earthy palette, visible canvas weave, luminous night atmosphere
```
```
no smooth gradient blending, no pure black shadow, no grey shadow, no airbrush,
no flat vector fill, no 3d render, no frame, no stars, no national emblem
```
**目标区间**：冷暗部 18–28% / 暗部 12–20% / 彩度 40–50%
> ⚠️ v1 实测彩度 61.7 / 高彩 74.6 / 冷暗 38.8 —— **全线过冲**。
> 修正：比例词下调（`a third` 而非 `a quarter`）+ 加 `restrained, subdued, earthy` + 冷暗部改写成位置而非占比。

## A-3 厚涂笔触特写

```
extreme close-up macro of thick oil impasto on canvas,
directional parallel ridges of paint running at -28 degrees,
ridge height clearly visible, canvas weave showing through the paint,
chrome yellow dragged over blue underpainting,
heavy loaded brush leaving a raised crest at each stroke end,
full frame of paint edge to edge, no canvas edge, no border, no stretcher
```
```
no flat digital fill, no smooth surface, no 3d render, no photorealistic
```
**目标区间**：堆叠起伏 ≥ 60 / 边缘密度 ≥ 60%
> ⚠️ v1 实测右侧与下侧露出画布木边，`no frame` 没拦住。
> 特写类必须写 `full frame of paint edge to edge, no canvas edge, no border, no stretcher`。

## A-4 梵高自画像（人物）

```
oil portrait of a young man in a blue smock resting his chin on his hand,
thick impasto with visible parallel brushstrokes along a single -28 degree axis,
saturated cobalt blue and ochre accents across the clothing and background,
high chroma colour blocks over a muted earth underpainting,
cold blue-violet shadows on the face instead of black,
visible canvas weave, direct gaze, plain flat background
```
```
no smooth gradient blending, no pure black shadow, no grey shadow, no airbrush,
no 3d render, no frame, no stars, no national emblem
```

---

# B 支 · 印象派 / 断色写实

## B-1 断色并置（街景）

```
impressionist oil painting of a tree-lined boulevard in spring,
broken colour made of small separate unmixed brushstrokes,
soft low contrast palette, warm light on the sunlit tree trunks and pavement,
only sparse vivid colour accents on 12 percent of the canvas,
cool blue-violet shadows falling across the lower third instead of black or grey,
restrained, outdoors natural light, everyday modern street scene, visible canvas grain
```
```
no smooth gradient blending, no airbrush, no photorealistic, no 3d render,
no stock photo look, no frame, no heavy black outline, no saturated rainbow colours
```
**目标区间**：边缘 25–37% / 彩度 22–34% / 高彩区 ≤ 18% / 暗部 ≤ 5%
> ⚠️ v1 实测彩度 14.9（过低）、冷暗部 26.2（过高）、熵 0.74（过高）。
> 根因：`haze covering most of the frame` 被字面执行成灰雾。**删掉 haze**，改 `soft low contrast palette`。

## B-2 点彩（秀拉 / 新印象派）

```
neo-impressionist pointillist oil painting of a harbour at dusk,
separate pure colour dots of equal size, high hue diversity across the whole canvas,
no blended transitions anywhere, three value zones only,
light blue and rose and ochre dots, a dark foreground anchor in the lower third,
visible canvas grain
```
```
no smooth gradient, no airbrush, no blur, no monochrome, no frame
```
**目标区间**：色相熵 ≥ 0.75 / 边缘 45–60%
> ⚠️ v1 实测亮部 62.3、暗部 0.0 —— AI 给的是"亮底 + 彩点"。
> 必须加 `a dark foreground anchor in the lower third` 才有明度对比。

## B-3 睡莲水面（莫奈）

```
impressionist oil painting of a pond covered with water lilies,
broken colour made of small separate unmixed brushstrokes,
low saturation pale green and grey blue haze covering most of the frame,
only sparse vivid accents of pink and white lily flowers,
coloured shadows in blue and violet instead of black or grey,
soft overhead natural light, no horizon line, visible canvas grain
```
```
no smooth gradient blending, no airbrush, no 3d render, no frame,
no heavy black outline, no saturated rainbow colours
```

---

# C 支 · 二次元 / 赛璐璐转译

## C-1 梵高斜势转译（ hillside 背景）

```
anime background painting of a hillside town at dusk, hand painted,
cel shading with flat colour blocks,
one diagonal load-bearing axis at -28 degrees,
cold blue-violet shadow blocks instead of black, warm lit windows,
equal areas of warm lit surfaces and cool shadow blocks,
one thin highlight band per surface, 12fps animation feel, visible paper grain
```
```
no 3d render, no photorealistic, no heavy line art, no black outline,
no soft airbrush, no smooth gradient, no pure black shadow, no grey shadow
```
**目标区间**：亮部 20–30% / 冷暗部 5–15% / 边缘 28–40% / 起伏 ≥ 40
> ⚠️ v1 实测冷暗部 54.1、亮部 3.7 —— 冷暗部指令完全压过暖亮部，整张太冷。
> 修正：加 `equal areas of warm lit surfaces and cool shadow blocks`。

## C-2 赛璐璐角色（手绘上色）

```
anime character illustration of a girl in a yellow raincoat standing under a streetlight,
hand painted with flat cel colour blocks and a single thin highlight band per surface,
one diagonal load-bearing axis at -28 degrees,
cold blue-violet shadow blocks instead of black, warm rim light on the coat,
visible paper grain, quiet rainy night, hand drawn line of varying weight
```
```
no 3d render, no photorealistic, no soft airbrush, no smooth gradient,
no pure black shadow, no grey shadow, no flat vector fill
```

## C-3 吉卜力式水彩背景

```
anime background painting of a sunlit garden with a bench and tall grass, hand painted,
flat colour blocks with soft warm light on the grass,
cool blue-violet shadows across the grass and under the bench, about 15 percent of the frame,
one diagonal load-bearing axis at -28 degrees, visible paper grain, quiet afternoon mood
```
```
no 3d render, no photorealistic, no heavy line art, no soft airbrush,
no smooth gradient, no pure black shadow
```

## C-4 墨线版（对比用）

```
anime character illustration, hand drawn with a single confident ink line of varying weight,
flat cel colour fills inside the line, cold blue-violet shadow blocks,
one thin white highlight band, visible paper grain
```
```
no 3d render, no photorealistic, no soft airbrush, no smooth gradient,
no uniform thin outline, no pure black shadow
```

---

# 变体与微调

| 想改什么 | 改哪一句 |
|---|---|
| 提高厚度 | `thick impasto` → `extremely heavy impasto, deep ridges` |
| 降低厚度 | 去掉 `impasto`，加 `thin scumbled paint` |
| 雾更浓 | `low saturation haze` → `very low saturation pale haze, almost monochrome` |
| 刺点更少 | `15 percent` → `8 percent` |
| 夜景更冷 | `cold blue-violet shadows` → `deep ultramarine shadows, colder and darker` |
| 笔触更碎 | `small separate unmixed brushstrokes` → `tiny stippled dabs of pure colour` |
| 笔触更有方向 | 加 `all strokes follow the -28 degree axis, no other stroke direction` |
| 纸感更强 | 加 `cold pressed textured paper, tooth visible` |
| 印刷感 | 加 `visible halftone dots, offset print misregistration` |

---

# 已知无效的写法（别用）

| 写法 | 为什么无效 |
|---|---|
| `artistic` / `masterpiece` / `award winning` | 几乎不改变输出，只拉向商业插画感 |
| `impressionist`（不加技法词） | 触发柔焦渐变 + 黑灰阴影的默认印象派 |
| `high quality` / `8k` | 对画面风格几乎无影响 |
| `no modern` | 几乎无效，要写具体：`no 3d render, no vector art` |
| `oil painting`（单独） | 会给厚涂但不给你断色或承重轴 |
| 同时出现 `impressionist` 与 `van Gogh` | 两不像的通用厚涂插画 |

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 向日葵厚涂措辞修正（实测：原基线 3.5 B 级 → 增补后 4.5 A 级）

正向提示词（千问增补）：

```text
Van Gogh post-impressionist still life oil painting of sunflowers in a rough earthenware jug on a wooden table. Thick directional impasto brushstrokes with visible raised paint ridges all over the canvas: a warm saturated ochre-yellow painted wall behind the jug and bright chrome-yellow sunflower petals together cover about 45 percent of the canvas. Wall and tabletop brushstrokes run along a consistent diagonal direction, sunflower petals radiate with short thick parallel strokes, blue-violet accents in the cast shadow and table shadow. Matte oil paint texture with distinct separate brush strokes, unblended directional marks on wall and jug
```

负向提示词（千问增补）：

```text
floating square paint swatches, square yellow confetti, geometric square tiles on wall, color chart squares, glossy specular highlight on ceramic jug, smooth airbrushed ceramic shading, blurred petals, photorealistic, 3d render, picture frame, text
```

- 改善点：把容易被理解成色票的 yellow blocks 改为 painted areas 表述并规定墙面与花瓣合计约占 45%，墙面与桌面统一斜向厚涂笔触，实测漂浮黄色色票消失、笔触方向更连贯。
- 已知小瑕疵：仍可能有个别高光过亮的陶罐边缘，负向里保留了 glossy specular highlight 排除；n=1 单样本对照口径。
- 画幅提示：实测在 1024×1024 正方形下出图；若需改 3:4 / 4:3 等画幅，请改 API 的 size 参数，不建议只在提示词里写比例数字。
