# 提示词库 · 千年紀 / EVA

> 全部模板基于 970 张参考素材的本地像素实测参数编写。
> 四支分型**只能选一支**——混写会退化成「软阴影 + 高饱和 + 现代插画」。

---

## 1. 分型选择表

| 想要的感觉 | 选哪支 | 关键锚点词 |
|---|---|---|
| 柔、暖、轻、干净、2000 年代日常 | **A 千年紀** | `2002-era Japanese TV anime cel, soft warm low-contrast` |
| 冷、硬、压迫、极端机位、机甲废墟 | **B EVA** | `1990s GAINAX TV anime cel, extreme low-angle wide shot` |
| 狂、野、夸张变形、高对比色块 | **C GAINAX 前史** | `late-1980s GAINAX hand-drawn, wild freehand line art` |
| 生活感、双色温、安静、脏紫 | **D 同期经典** | `late-1990s Japanese TV anime production still, low-contrast mid tones` |

---

## 2. A 分型模板（千年紀）

```
Japanese millennium-era TV anime cel, 2002-era aesthetic,
a single figure occupying the left third of the frame,
very thin single-weight line art, delicate rounded facial features, large soft eyes,
a distinct single shadow shape on one side of the body with a clearly visible hard edge, one-step hard-edged shadow following the form with a smooth arc terminator, visible flat shadow area covering 15 percent of the figure,
shadow hue matched to the base color with reduced saturation and value, never neutral grey,
small hard-edged specular highlights the size of a fingernail,
pastel and cream palette with muted coral, dusty rose and deep cobalt accents,
soft warm low-contrast painted background, background brighter than the character,
flat painted cel look, flat painted cel animation still, 1990s hand-painted production artwork, no photographic lighting, 4:3 film grain, delicate muted expression
```

```
negative: no soft ambient shading, no rendering without shadows, no photorealistic lighting, no heavy outline, no thick shading, no gradient background, no glossy reflections,
no neon colors, no 3d render, no modern cgi, no lens flare, no photorealistic, no chibi,
no airbrush soft shading, no text, no letters, no watermark
```

**变体 · シュガーシュ（更艳更冷）**：
`pastel and cream palette with muted mauve and cobalt blue accents, cooler overall tone, slightly higher saturation`

**变体 · 紅（更暗更重）**：
`deep near-black shadows occupying large areas, ochre and weathered gold accents, oppressive warm dark tone`

---

## 3. B 分型模板（EVA）

```
1990s Japanese GAINAX TV anime cel frame, hand-painted production artwork,
extreme low-angle wide shot, a small figure against a vast industrial environment,
hard-edged straight-line shadow blocks with geometric terminator lines,
shadow in deep muted maroon-brown, never pure black, never blue-violet,
small hard highlight blocks, desaturated grey palette with one muted maroon-brown accent,
a bright high-key cel image, most of the frame is light grey and off-white, only 20 percent of the image is in shadow, shadows are flat solid shapes not photographic darkness, flat saturated color areas with dense structural linework, high information density background,
visible pencil-and-ink production texture, slight line boil, broken lines allowed,
extreme perspective, 16mm cel look, flat painted cel animation still, 1990s hand-painted production artwork, restrained expression, narrow angular face, thin dark eyes
```

```
negative: no dark gritty realistic rendering, no heavy black shadows, no photographic lighting, no soft gradient, no bloom, no lens flare, no airbrush, no photorealistic,
no rounded cute style, no clean vector lines, no chrome reflection, no modern cgi,
no blue-violet shadow, no neon purple, no text, no letters, no watermark
```

**关键**：负向里必须写 `no blue-violet shadow`——否则 AI 默认给蓝紫，
那是通感印象不是实测（实测 B−R = −0.063，偏暖）。

**变体 · 新剧场版（更艳、线条更细、光影更电影化）**：

```
2010s Japanese anime production still, hand-painted cel artwork,
higher saturation than 1990s cel, thinner precise line work, cinematic lighting,
cold desaturated environment with one strong saturated accent, realistic mechanical detail,
no bloom, no volumetric light, no modern cgi, no photorealistic, no lens flare
```

---

## 4. C 分型模板（GAINAX 前史）

```
late-1980s to early-2000s GAINAX hand-drawn anime,
wild exaggerated freehand line art, aggressive sketchy strokes, out-of-frame deformation,
flat high-contrast color blocks colliding, minimal shading, strong contour lines,
hard-edged mechanical design with dense structural detail, dynamic unbalanced composition,
rough painted cel look, 4:3 film grain, hand-drawn production art
```

```
negative: no soft gradient, no airbrush, no clean vector art, no modern cgi, no photorealistic, no text
```

**变体 · Gunbuster（近黑 + 洋红签名色）**：

```
1988 OVA anime cel, deep near-black palette occupying 35 percent of frame,
one small saturated magenta accent color, weathered dusty teal secondary,
ecstatic exaggerated proportions, hand-painted background, film grain
```

---

## 5. D 分型模板（同期经典）

```
late-1990s Japanese TV anime production still, low-contrast mid tones,
hand-painted watercolor background, dual color temperature (warm interior against cool exterior),
restrained palette, delicate line art, cinematic framing with generous negative space,
quiet atmospheric cel animation frame
```

**变体 · 玲音（脏紫绿）**：

```
late-1990s psychological anime cel, extremely desaturated dirty grey-violet palette,
near-monochrome with muted green undertone, minimal line art, cluttered grimy background,
flat dull lighting, unsettling stillness, film grain, no text
```

---

## 6. 通用负向词库

```
# 工艺拦截
no soft gradient shading, no airbrush, no bloom, no volumetric light, no lens flare,
no glossy 3d render, no modern cgi, no photorealistic, no clean vector art,
no text, no letters, no signage, no watermark

# 分型拦截（按需追加）
# A 分型：no heavy outline, no thick shading, no neon colors, no chibi
# B 分型：no blue-violet shadow, no rounded cute style, no purple neon, no chrome reflection
# C 分型：no clean vector art, no soft pastel
# D 分型：no high saturation, no sharp action lines
```

---

## 7. 背景独立字段模板

塞进 negative 无效——模型会照做 negative 里的每一条，
`background: no clutter` 会被理解成「不要任何背景」或照字面画杂物。

| 分型 | 背景写法 |
|---|---|
| A | `background: flat softly painted warm cream and pale blue, low contrast, low detail, brighter than the figure` |
| B | `background: flat industrial grey with dense structural linework, pipes and girders, high information density, desaturated` |
| C | `background: rough painted high-contrast color blocks, simplified shapes, hand-drawn` |
| D | `background: hand-painted watercolor, soft edges, muted, negative space` |

---

## 8. 装配示例（B 分型 · EVA 场景）

```
# ① 媒介年代
1990s Japanese GAINAX TV anime cel frame, hand-painted production artwork,
# ② 造型骨架
a slim teenage girl in a red plugsuit, narrow angular face, thin dark eyes, short auburn hair,
# ③ 构图机位
extreme low-angle wide shot, the figure small in the lower right third, vast industrial hangar above,
# ④ 工艺色板
hard-edged straight-line shadow blocks with geometric terminator lines,
shadow in deep muted maroon-brown never pure black, desaturated grey palette,
small hard highlight blocks, dense structural linework in the background, 16mm cel look,
# ⑤ 负向尾巴
no soft gradient, no bloom, no blue-violet shadow, no modern cgi, no text, slight film grain
```

---

## 9. 首轮实跑校准补丁（2026-11-08）

首轮实跑（seedream-5-0-flash, 1440x1440）两张全偏，已把补丁直接并进上面模板：

| 分型 | 症状 | 补丁 |
|---|---|---|
| A | `dark_ratio 0.004`（无影，糊成现代插画） | 加 `a distinct single shadow shape... visible flat shadow area covering 15 percent of the figure` + 负向 `no soft ambient shading, no rendering without shadows` |
| B | `dark_ratio 0.798 / val 0.145`（暗黑写实） | 加 `a bright high-key cel image, most of the frame is light grey and off-white, only 20 percent of the image is in shadow` + 负向 `no dark gritty realistic rendering, no heavy black shadows` |
| A+B 通用 | 都偏现代插画 | 加 `flat painted cel animation still, 1990s hand-painted production artwork, no photographic lighting` |

**教训**：赛璐璐的两个硬特征——**阴影是独立一层**和**画面整体偏亮**——必须**显式量化**
（15 percent of the figure / only 20 percent of the image is in shadow），
只写 `hard-edged shadow` 模型会理解成「有一点点阴影就行」。


### 二轮复测（2026-11-08 补丁后）

| 分型 | 补丁前 | 补丁后 | 基线 | 判定 |
|---|---|---|---|---|
| A | val 0.953 / dark 0.004 | val 0.855 / dark 0.015 | val 0.807 / dark 0.087 | val 达标，阴影面积仍不足 |
| B | val 0.145 / dark 0.798 | val 0.596 / dark 0.265 / hi 9.7 | val 0.681 / dark 0.190 / hi 9.7 | **达标**（hi 完全命中） |

A 型追加补丁：

`the figure has a clearly visible flat shadow on one entire side, dark and solid, occupying at least one quarter of the visible figure`

负向追加：`no rim light only, no backlight only, no shadowless flat lighting`

