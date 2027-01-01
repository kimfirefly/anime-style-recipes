# 提示词库

全部模板均为 **2026-11-06 本机实测通过版**。直接用，不要自由发挥骨架。

---

## 通用骨架

```
[画风锁定词] + [媒介材质] + [笔墨质感词×5] + [构图留白词] + [主体元素] + [排除句]
```

### 笔墨质感词（五词，缺一不可）

```
ink wash
brush stroke texture
ink gradient from deep black to pale gray
rice paper texture with natural fibers
ink bleeding and diffusion effect
```

绢本线把 `rice paper texture with natural fibers` 换成 `silk weave texture visible`。

### 构图留白词

```
vast empty space
generous negative space
large empty area as part of the painting
asymmetrical composition
subject placed in the lower third
```

### 排除句（放末尾）

```
No saturated color, no modern objects, no text, no calligraphy, no signature,
no seal stamp, no border, no frame.
```

按需增删：工笔线加 `no photo, no plastic`；青绿线加 `no smooth vector lines`；手书线加 `no latin letters, no pinyin, no nonsense glyphs`。

---

## A · 文人画山水

```
Traditional Chinese literati ink landscape painting, Yuan-Ming dynasty style, sparse restrained
composition in the spirit of Ni Zan. One low bare hill and three thin trees at the lower left,
vast empty paper as mist and water filling most of the frame, generous negative space, subtle
hemp-fiber texture strokes on the rocks, dry brush flying-white strokes, ink gradient from deep
black to pale gray, wet ink wash bleeding into raw xuan rice paper with visible fibers, desaturated
near-monochrome palette, calligraphic brush energy, solitary contemplative mood, vertical hanging
scroll composition. No saturated color, no modern objects, no text, no calligraphy, no signature,
no seal stamp, no border, no frame.
```

**变体**
- 横卷：结尾 `horizontal scroll composition`，`aspect_ratio: 21:9`
- 浅绛（带一点色）：`subtle light ochre and pale indigo accents`（不要超过两色）
- 雪景：加 `snow-covered landscape, pale grey washes`

---

## B · 工笔花鸟

```
Traditional Chinese gongbi meticulous bird-and-flower painting on silk, Song dynasty imperial
academy style in the spirit of Emperor Huizong. A pair of long-tailed birds perched on a gnarled plum
branch, fine double-outlined brushwork defining every feather, layered mineral pigments in azurite
blue and malachite green, subtle gold accent on the branch, silk weave texture visible, meticulous
detail on petals, restrained composition with the branch entering from the upper right, empty silk
space on the left. No modern objects, no photo, no plastic, no text, no calligraphy, no signature,
no seal stamp, no border, no frame.
```

**变体**
- 牡丹：`opulent peony blossoms in layered pink and pale gold mineral pigment`
- 斗方：`aspect_ratio: 1:1`
- 无金：`omit gold accents, mineral colours only`（把 `subtle gold accent` 换成这个）

---

## C · 水墨人物

```
Traditional Chinese ink wash figure painting, expressive freehand brushwork, a lone ancient scholar
seen from behind standing on a riverbank, face not visible, flowing robe drawn with a few confident
dry brush strokes, two thin bamboo leaves in the corner, vast empty space around the figure, ink
gradient from deep black to pale gray, wet wash bleeding into raw xuan rice paper with visible fibers,
desaturated near-monochrome palette, contemplative misty mood, vertical hanging scroll composition.
No saturated color, no modern objects, no text, no calligraphy, no signature, no seal stamp, no
border, no frame.
```

**变体**
- 仕女：`a court lady seen in three-quarter back view, hair in a high bun, wide sleeves`
- 高士携琴：`a scholar seen from behind carrying a qin instrument, standing beside a pine`
- 骑象（借用宋画意象）：`a rider seen from behind on an elephant crossing a river`

---

## D · 青绿山水

```
Traditional Chinese blue-green landscape painting, Song dynasty style in the spirit of the Thousand
Li of Rivers and Mountains. Layered mountain ranges in mineral azurite blue and malachite green,
slightly more blue than green, gold leaf outlining the mountain contours, intricate ink texture
strokes with varying brush weight, white cloud mist leaving large negative space between peaks, a
narrow river winding through the cliffs, classical elegant composition, horizontal scroll layout.
No modern objects, no photo, no plastic, no smooth vector lines, no text, no calligraphy, no
signature, no seal stamp, no border, no frame.
```

**变体**
- 降艳：`muted mineral tones, aged pigment, subtle faded colours`
- 加人：`two tiny figures in pale robes crossing a bridge, very small in scale`
- 霞光：`soft ochre sunset glow behind the peaks, still desaturated`

---

## E · 二次元 × 国画

```
Anime style illustration blended with traditional Chinese ink wash painting. A young girl in flowing
hanfu standing on a wooden bridge, cel shaded with soft flat colour blocks, clean thin anime linework
on the face, brushy ink wash rendering for the background mountains and drifting mist, visible xuan
rice paper grain over the whole image, sparse composition with the figure small and low, large empty
paper as sky, muted desaturated palette of ink grey, pale indigo and one touch of vermilion on the
sash. No saturated colour, no modern objects, no text, no signature, no seal stamp, no border, no frame.
```

**变体**
- 男角色：`a young swordsman in a pale grey robe, hair tied up, long sleeves trailing in the wind`
- 改脸型：`classical Chinese facial features, willow eyebrows, small cherry lips, restrained expression`
- 拉二次元：`strong clean anime linework, flat cel shading, minimal detail in the face`

---

## F · 手书标题

```
Anime style hand-lettered title card. A single vertical column of bold Chinese brush calligraphy
characters in the upper right, drawn with confident centre-tip strokes and ink splash texture,
overlapping a soft ink-wash painted landscape of misty mountains and a small pavilion in pale indigo
and warm grey, a red-orange traditional seal stamp next to the lettering, visible xuan rice paper
grain, clean anime illustration in the background but hand-painted brush lettering in front, cel shaded
background with flat colour blocks, muted desaturated palette. The Chinese characters must be genuine
legible Chinese characters, correctly formed. No latin letters, no pinyin, no nonsense glyphs, no
watermark, no border, no frame.
```

**指定文字**（实测"雲山墨客"四字全对）：

```
Chinese brush calligraphy on warm xuan rice paper. Exactly four large characters reading top to
bottom in ONE vertical column: 雲山墨客. The four characters must be genuine, correct, legible
traditional Chinese characters in a bold semi-cursive style. Confident centre-tip brush strokes with
strong pressure variation, ink drying from deep black to dry grey, dry brush flying-white texture, a
few natural ink splatters, one small square vermilion seal stamp below the column, generous blank
paper on the left side, vertical composition on cream paper. No latin letters, no pinyin, no random
fake glyphs, no extra characters, no watermark, no border, no frame.
```

> 字数控制在 **2–6 个大字**。字数越多越容易出错，且字号变小后笔画细节崩。

**纯书法（无插画）**：

```
Chinese brush calligraphy on warm xuan rice paper. Two large vertical columns of bold semi-cursive
Chinese characters written with confident centre-tip brush strokes, visible brush-tip pressure
variation, ink drying from deep black to dry grey, one small square vermilion seal stamp below the
left column, subtle ink splatter and dry brush texture in the background, strong asymmetrical layout
with generous blank paper on the left, elegant literary poster composition. The characters must be
genuine legible Chinese characters, correctly formed, in vertical columns read from right to left.
No latin letters, no pinyin, no nonsense glyphs, no watermark, no border, no frame.
```

---

## 图生图（真迹做参考）

```
input_urls: [<真迹 URL>]
```

本地文件先换 URL：

```bash
image-gen-tool upload_temp_url /path/to/reference.jpg
```

提示词首句加：

```
... in the same brushwork and paper tone as the reference image.
```

**必须同时重新声明目标风格**。实测：以董其昌山水册（绢本淡设色）做参考，出图继承了绢本质感，但也偏成淡设色而非纯水墨。

---

## 提示词纪律

| 规则 | 原因 |
|---|---|
| 画风锁定词放最前 | 位置影响权重；不写画风词，AI 默认理解成写实风景照 |
| 正向词砍到只剩结构 | 水墨是减法艺术；写得多 AI 就塞得多 |
| 不要混写皴法 | 三种混写会让 AI 懵，线条质感崩 |
| 矿物色词按比例排序 | `azurite blue` 在 `malachite green` 前 → 蓝权重更高 |
| 不要写具体在世艺术家姓名 | 版权风险；写画种与朝代 |
| 排除句永远在末尾 | 这是"不出现印章题款边框"的唯一保障 |
