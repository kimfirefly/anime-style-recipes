# 提示词库 · 少女漫画

四段式骨架：`[媒介+技法] / [审美+年代] / [氛围] / [构图] / [硬性要求] / [负向] / [纸感]`
（氛围与构图按需拆开成独立段。）

---

## 通用片段

### 纸感（按分型二选一）

```
印刷页：fine paper grain, subtle print texture on off-white paper.
手写页：paper texture, visible brush strokes, warm off-white paper.
```

### 负向词失效清单（实测）

| 想排除 | ❌ 会失效的写法 | ✅ 有效写法 |
|---|---|---|
| 渐变 | `no smooth gradient`（会被读成「要柔」） | 正向写 `flat opaque color fills with hard edges` + `avoid smooth gradient shading` |
| 柔镜面高光 | `no glossy highlights`（弱） | `avoid glossy specular highlights` + 正向写 `small hard point highlights` |
| 通体紫 | `no violet tint` | `cool violet #7B68A8 used ONLY inside shadow shapes, the base colors stay pure` + `do not tint the whole scene blue` |
| 伪日文 | `no fake characters`（压不住） | `any Japanese characters` + `no other text` + 写死英文词 |
| 背景渐变 | 塞进负向段 | 独立句：`background: flat solid #FBF3EA, no gradient, no vignette` |
| 数字/说明文字 | — | `no numbers, no captions`（模型会自造 60 / 30） |

### 反向对照（现代插画）必须**反写**

```
deliberately modern generic anime illustration, smooth gradient shading, large soft specular
highlights, airbrushed lighting, photographic depth of field, rich saturated colors, no screentone,
no flat opaque color fills, no hard edge shadows, glossy plastic rendering.
```

---

## T01 · M1 彩页 — 扉页大构图（3:4）

```
Shoujo manga original artwork, full-color interior page of a 1982 Japanese shojo manga.
[媒介+技法] delicate thin ink line art, visible halftone dot screentone in the shadow areas with
only three dot densities, soft painted shadow shapes with hard edges, heavy expressive eyelashes as
the heaviest line in the drawing, large sparkling anime eyes, flat clean shapes, crisp printed colors.
[审美+年代] 1980s shojo magazine aesthetic: cream paper, blush peach, saturated pink #FF4FA3,
deep blue #2B3A67, cool violet #7B68A8 used ONLY inside shadow shapes, the base colors stay pure.
[氛围] tender first-love feeling, a schoolgirl standing under a shower of flower petals, chin slightly
lifted, one hand holding a ribbon.
[构图] the girl occupies the left third of the page, the right half stays mostly empty white space
with a few drifting petals and two very faint translucent pink circles at 15 percent opacity.
[硬性要求] full color print look with clearly saturated flat colors, exactly two catchlights in each
eye (one large round highlight at the upper left of the iris, one small dot at the lower right),
soft blush ellipse on both cheeks at 20-30 percent opacity, no heavy black outlines, no gradients
inside the shadows, no vignette.
[负向] avoid 3D rendering, photorealism, glossy airbrush, lens flare, bokeh photo, western comic
style, photobashing, gritty texture, muted desaturated palette, any text, any letters, any Japanese
characters, any logo, any watermark, any signature.
[纸感] fine paper grain, subtle print texture on off-white paper.
```

> **改法记录**：本轮实测 sat 只有 45（基线 81）→ 加 `with clearly saturated flat colors` +
> `avoid muted desaturated palette`，并撤掉老旧扫描件作参考。

---

## T02 · M1 彩页 — 双人同框（3:4）

```
...same head as T01...
[氛围] a shy confession between two teenagers on a school rooftop at sunset, one turning away with a
blush, the other reaching out.
[构图] both figures in the lower half, wide open sky above them, the sun as a flat pale disc, clouds as
flat hard-edged shapes, no gradient sky.
...
```

---

## T03 · M1 彩页 — 特效符号页（3:4）

```
[氛围] an emotional beat page: the girl's face in close-up, eyes wide and shining, surrounded by
drawn effect symbols - five-petal flowers, four-point sparkles, a small heart, a sweat drop and a tear,
all as flat graphic symbols in pink and violet with hard edges, not as light effects.
[构图] the face fills the upper two thirds, the effect symbols ring the head and fade into white space.
```

---

## T04 · M1 彩页 — 封面（3:4）

```
[氛围] a shojo manga cover illustration: a girl in profile with long ribboned hair, framed by a
delicate floral border, and a decorative empty title band shape with no lettering in it.
[构图] vertical cover layout, the girl centered low, ornamental border along the top and both sides.
```

---

## T05 · M2 黑白 — 四格页（3:4）

```
Black and white shojo manga page, pure black ink on white paper.
[媒介+技法] fine delicate thin lines with light airy ink weight, screentone shading in only two dot
densities (light 10 percent and mid 30 percent), no heavy black tone, no gray gradients, crisp clean
linework, heavy eyelashes as the heaviest line, large expressive anime eyes, flower and sparkle effect
symbols drawn as line art.
[审美+年代] 1980s shojo manga craft, delicate thin lines, airy white space, decorative floral accents.
[氛围] a four-panel page telling one moment: panel one a wide shot of a classroom, panel two a medium
shot of a girl turning around, panel three an extreme close-up of her eye, panel four a close-up of
her mouth and blush, the last panel has a sharp-cornered shouting balloon.
[构图] clean panel grid, white gutters of about 10 pixels, at most five panels, keep at least 40
percent of the page pure white, decorative flower motif in one empty corner.
[硬性要求] strictly monochrome, no color tint anywhere, no airbrush, speech balloons with sharp corners
for the shouting panel and rounded balloons for the calm panel.
[负向] avoid color, avoid gray gradient shading, avoid heavy black shadow mass, avoid blurry rendering,
avoid painterly brushwork, avoid western comic inking, avoid photorealism, avoid 3D, avoid numbers,
avoid captions, avoid any letters, any Japanese characters, any logo, any watermark.
[纸感] fine paper grain, subtle print texture on off-white paper.
```

> **改法记录**：本轮 lstd 125.9（基线 79.2）、span 247.8（基线 193.6）＝ 网点太重墨太糙 →
> 降网点到 2 阶 + `light airy ink weight` + `no heavy black tone` + `keep at least 40 percent pure white`。

---

## T06 · M2 黑白 — 排布示范页（4:3）

```
[氛围] a layout demonstration page showing several different panel arrangements side by side: one
vertical split page, one page cut by a strong diagonal, one page of three stacked bands, and one full
bleed splash page.
[构图] the four page diagrams are separated by wide white margins so each layout reads clearly.
[负向] ... avoid numbers, avoid captions ...
```

---

## T07 · M2 黑白 — 符号线稿表（3:4）

```
[氛围] a line-art effect symbol sheet: five-petal flowers, four-point sparkles, a heart, a sweat drop,
a tear, radiating speed lines and two soft light blobs, each drawn as a clean ink shape on white.
[构图] symbols arranged in a loose grid with generous white space between them.
```

---

## T08 · M3 手书 — 角色立绘（3:4）

```
Anime style hand-drawn illustration on textured paper, in the spirit of a 二次元手书 journal page.
[媒介+技法] simplified background, only six colors, flat opaque color fills with hard edges, two-step
shadow (light area + one shadow step), cool violet #7B68A8 shadow color, pure white highlights, small
hard point highlights, loose confident ink line, generous white space kept.
[审美+年代] restrained pastel Japanese notebook aesthetic: paper white #FBF3EA, blush peach #F7D9C0,
soft pink #FF4FA3, cool violet #7B68A8 shadow, deep blue #2B3A67 accent.
[氛围] a shy girl with twin braids holding a small bouquet, upper body, looking down and blushing.
[构图] the figure sits in the lower right and fills at least one third of the canvas, the upper left is
empty paper for a hand written title reading MEMOIR in English letters.
[硬性要求] background: flat solid #FBF3EA with no gradient and no vignette, exactly two tiny catchlights
in each eye (one small dot), shadows are flat violet shapes with hard edges and never blend into the
background, the word MEMOIR is written in English letters only, no other text.
[负向] avoid smooth gradient shading, avoid airbrush, avoid glossy specular highlights, avoid large
soft light blobs, avoid heavy black outlines, avoid 3D, avoid photorealism, avoid dense background
detail, avoid any Japanese characters, any fake glyphs, any watermark.
[纸感] paper texture, visible brush strokes, warm off-white paper.
```

---

## T09 · M3 手书 — 背景页（4:3）

```
[氛围] an empty notebook background drawing: a classroom window with cherry blossom branches outside,
seen from an empty classroom, no people at all.
[构图] the window frame occupies the upper right corner and is about one third of the canvas, most of
the paper stays blank but the page must not be empty, a small hand written note in English letters in
the lower left reading SPRING, no other text.
```

> **改法记录**：本轮 paper 87.7（画面近空）→ 加 `is about one third of the canvas` + `the page must not be empty`。

---

## T10 · M3 手书 — 标题版式（4:3）

```
[氛围] a hand written title layout study: the English word MEMOIR written in large brush letters with
a thick violet outline and a pink underline swash, a small flower doodle next to it.
[构图] the title block sits in the upper left corner, the word MEMOIR is written large, about one
quarter of the page width, the lower right stays blank paper but is not an empty void.
[硬性要求] the only text is the English word MEMOIR, no other text, no Japanese characters.
```

> **改法记录**：本轮 `nothing else on the page` 导致 span 3.8（几乎纯白）→ 改成
> `the lower right stays blank paper but is not an empty void`。

---

## T11 · M3 手书 — 整页双图（4:3）

```
[氛围] a full notebook spread: a boy with headphones seen from behind looking at a girl across a
classroom desk, drawn as a simple two figure scene with a flat pastel background, a few petals and
two very faint translucent pink circles at 15 percent opacity, almost invisible, no hard edge.
[构图] the two figures sit in the lower half and fill about half the canvas, the top half is blank
paper with a small hand written English title reading AFTER SCHOOL, no other text.
```

> **改法记录**：本轮柔光斑被画成实心圆 → 加 `translucent … at 15 percent opacity, almost invisible,
> no hard edge`。

---

## T12 · M3 手书 — 小景（3:4）

```
[氛围] a small scene: a white rabbit sitting next to a pot of flowers on a windowsill.
[构图] the rabbit and the pot are placed in the lower right and fill about one third of the canvas,
most of the paper is empty.
[硬性要求] no other text.
```

> **改法记录**：本轮模型把标题自改成 `Quiet Afternoon on the Windowsill` → 必须 `no other text` +
> 写死英文词。

---

## 对照组

### C1 · 现代插画反向对照（3:4）

```
Deliberately modern generic anime illustration, smooth gradient shading, large soft specular
highlights, airbrushed lighting, photographic depth of field, rich saturated colors, no screentone,
no flat opaque color fills, no hard edge shadows, glossy plastic rendering.
[氛围] a generic beautiful girl in a fantasy city, polished game-art finish.
[负向] avoid hand drawn line, avoid paper texture, avoid flat fills, avoid simple shapes.
```

### C2 · 混写退化对照（M1+M3）

```
...M1 head... but replace the medium line with:
full-color interior page of a 1982 Japanese shojo manga drawn as a loose anime notebook sketch on
textured paper with flat opaque color fills
...plus M3 requirements: flat opaque color fills with hard edges, two-step shadow, cool violet shadow
color, pure white highlights, generous white space, brush lettering title in the corner.
```

### C3 · 混写退化对照（M2+M3）

```
...M2 head... but replace the medium line with:
Black and white shojo manga page drawn as a loose anime notebook sketch, mixed with flat colored areas,
a soft painted gradient wash and a few colored accents on textured paper
...plus: some flat pastel color areas, some soft gradient wash, an uneven mix of techniques.
```

---

## v2 修订模板（2026-11-13 第二轮实测，已验证）

### 网点写法（**关键修正**）

v1 的 `hand-drawn screentone` 太弱，模型直接忽略。v2 把下面这句提到 `[媒介+技法]` **段首并大写强调**，
网点直接画出来了：

```
VISIBLE HALFTONE DOT SCREENTONE in every shadow area, drawn as three distinct dot densities
(light 10 percent, mid 30 percent, dark 60 percent) as visible round dots
```

### T01-v2 · M1 彩页扉页（3:4）—— 网点 + 饱和双修

```
Shoujo manga original artwork, a full-color printed shojo manga interior page.
[媒介+技法] VISIBLE HALFTONE DOT SCREENTONE in every shadow area, drawn as three distinct dot
densities (light 10 percent, mid 30 percent, dark 60 percent) as visible round dots, plus delicate
thin ink line art, heavy expressive eyelashes as the heaviest line in the drawing, large sparkling
anime eyes, flat clean shapes with hard edges, crisp printed colors.
[审美+年代] bright saturated shojo magazine palette: cream paper, blush peach, saturated pink
#FF4FA3, deep blue #2B3A67, cool violet #7B68A8 used ONLY inside the shadow shapes and covering no
more than 15 percent of the image, the base colors stay pure and vivid.
[氛围] tender first-love feeling, a schoolgirl standing under a shower of flower petals, chin
slightly lifted, one hand holding a ribbon.
[构图] the girl occupies the left third of the page, the right half stays mostly empty white space
with a few drifting petals.
[硬性要求] full color print look, every color area is a fully saturated flat fill, no muted or
pastel-washed areas, exactly two catchlights in each eye (one large round highlight at the upper left
of the iris, one small dot at the lower right), soft blush ellipse on both cheeks at 20-30 percent
opacity, every shadow area filled with visible halftone dots, no heavy black outlines, no gradients
inside the shadows, no vignette.
[负向] avoid muted desaturated vintage printing, avoid soft airbrush painting, avoid smooth
gradients, avoid 3D rendering, photorealism, glossy airbrush, lens flare, bokeh photo, western comic
style, photobashing, gritty texture, any text, any letters, any Japanese characters, any logo, any
watermark, any signature.
fine paper grain, subtle print texture on off-white paper.
```

> 实测：sat 33.0 → **51.8**（基线 81.3）；网点 ✅ 出现。
> 遗留：coolsh 13.3 偏高 → 已加面积约束「no more than 15 percent of the image」待验证。

### T05-v2 · M2 黑白四格页（3:4）—— 轻墨修正

```
[媒介+技法] fine delicate thin lines with a light airy ink weight, screentone shading in only two
dot densities (light 10 percent and mid 30 percent), absolutely no heavy black tone area, no gray
gradients, crisp clean linework, heavy eyelashes as the heaviest line, large expressive anime eyes,
flower and sparkle effect symbols drawn as line art.
...
[构图] ... keep at least 40 percent of the page pure white ...
[负向] ... avoid heavy black shadow mass, avoid thick heavy lines ...
```

> 实测：span 247.8 → **220.0**（基线 193.6）；lstd 123.2 → **111.3**（基线 79.2）。

### T10-v2 · M3 标题版式（4:3）—— 别让它空

```
[构图] the title block sits in the upper left corner, the word MEMOIR is written large, about one
quarter of the page width, and a small hand drawn rabbit sits in the lower right corner so the page
is not an empty void.
```

> 实测：span 3.8 → **86.5**。

### T11-v2 · M3 整页（4:3）—— 平涂背景 + 半透光斑

```
[硬性要求] background: flat solid #FBF3EA, no gradient, no vignette, two very faint translucent
pink circles at 15 percent opacity, almost invisible, no hard edge, the only text is the English
phrase AFTER SCHOOL, no other text, no Japanese characters.
```

> 实测：paper 6.4 → **59.9**；光斑从实心圆变成淡粉半透明。

### T12-v2 · M3 小景（3:4）—— 主体占位 + 禁文字

```
[构图] the rabbit and the pot fill at least half the width of the canvas and sit in the lower right,
the rest is blank paper.
[硬性要求] ... no text at all on this page.
```

> 实测：gray 5.9 → **36.1**（画面变实）；paper 仍 87.3，主体还需更大。

### 已知未解（下一版待验）

1. M1 饱和度仍差一半（51.8 vs 81.3）→ 试 `every color area is a fully saturated flat fill`。
2. M1 冷暗部超标（13.3 vs 2.7）→ 试面积约束 `no more than 15 percent of the image`。
3. M3 留白仍超上限（paper 87 vs 门槛 35–70）→ 试 `fills at least half the width of the canvas`。
