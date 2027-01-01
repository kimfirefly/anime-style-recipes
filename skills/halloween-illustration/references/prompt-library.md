# 提示词库

四段式骨架：**媒介 + 技法 / 审美 + 年代锚点 / 氛围 / 硬性要求 + 负向**，尾部加纸感三件套。
`background:` 必须写成独立字段，不要塞进 negative。

---

## P1 · 手书万圣节封面（浅底 gouache）

```
hand-painted gouache and ink on warm off-white paper, visible brush strokes, flat opaque color fills,
kawaii spooky Japanese hand-lettered picture-book style, 1990s Japanese illustration,
gentle Halloween night, warm candlelight, friendly not gory.
One round white ghost with tiny black dot eyes holding a small ribbed jack-o-lantern with a green stem,
small hard highlight dots on the pumpkin,
shadow is ONE flat block in cool purple #7B68A8, shadow stays inside the same silhouette,
background: flat solid #F5EFE3, no gradient, no vignette.
paper texture, visible halftone dots, ink misregistration.
no photorealism, no 3d render, no smooth gradient shading, no soft airbrush, no glossy plastic,
no readable text, no letterforms, no characters, no writing, no watermark, no gore, no blood
```

---

## P2 · 赛璐璐万圣节角色（深底 cel）

```
cel-shaded anime illustration, clean flat color fills, crisp hard-edged shadow, thin even outline,
90s anime character sheet, Halloween costume, cute witch, moonlit night, warm orange key light from below.
A small chibi witch with a wide pointed hat and a tiny pumpkin basket,
small hard white highlight dots on the hat brim,
shadow in cool purple #7B68A8, one shadow region per form,
the shadow is painted INSIDE the same silhouette, it is not a separate shape behind the character,
background: flat solid #2A2426, no gradient.
paper texture, visible halftone dots, ink misregistration.
no photorealism, no 3d render, no smooth gradient shading, no soft airbrush, no glossy plastic,
no readable text, no letterforms, no characters, no writing, no watermark, no gore, no blood
```

### P2 变体：白色主体（幽灵）

白色主体的白色高光点会消失，**必须加描边**：

```
Small hard highlight marks on the ghost head drawn as short white crescents
with a thin dark outline around them so they stay visible against the white body,
the cool purple shadow is painted INSIDE the same ghost silhouette,
it is not a separate shape behind the ghost, one shadow region total
```

---

## P3 · 民俗纹样 · 亡灵节转译

```
flat gouache illustration inspired by Mexican papel picado, intricate hand-drawn border motifs,
Dia de los Muertos folk-art palette, marigold orange and magenta,
festival, warm, celebratory not frightening.
One decorated sugar skull, three marigold flowers,
a repeating border band of small cut-paper motifs, paper cutout edges, flat colors only,
background: flat solid #F5EFE3, no gradient, no vignette.
paper texture, visible halftone dots, ink misregistration.
no photorealism, no 3d render, no blood, no skull gore,
no readable text, no letterforms, no characters, no writing
```

---

## P4 · 手书场景（背景）

```
hand-painted gouache illustration on warm off-white paper, visible brush strokes, flat opaque color fills,
Japanese hand-lettered illustration style,
foggy graveyard at night, moonlit, quiet and eerie.
Three simple tombstone silhouettes in the foreground, one bare crooked tree, a pale yellow moon,
each form has ONE flat shadow block in cool purple #7B68A8,
background: flat solid #2A2426, no gradient.
paper texture, visible halftone dots, ink misregistration.
no photorealism, no 3d render, no readable text, no letterforms, no characters, no writing
```

---

## P5 · 装饰部件（题头带 / 边框）

```
hand-painted gouache and ink on warm off-white paper, visible brush strokes, flat opaque color fills,
Japanese hand-lettered picture-book style, 1990s Japanese illustration.
A decorative title band across the top of the page:
a horizontal row of alternating small bat, skull and pumpkin motifs inside a thin double-line border,
a blank empty rectangular cartouche in the centre,
plain colored shapes only, no writing,
background: flat solid #F5EFE3, no gradient, no vignette.
paper texture, visible halftone dots, ink misregistration.
no photorealism, no 3d render, no readable text, no letterforms, no characters, no writing
```

---

## P6 · 无缝纹样

```
hand-painted gouache seamless pattern on warm off-white paper, visible brush strokes, flat opaque color fills,
Japanese hand-lettered doodle style, repeating small motifs.
A seamless repeating pattern of small bats, skulls, spiders and pumpkins scattered evenly,
two color scheme only, flat colors, no gradient.
paper texture, visible halftone dots, ink misregistration.
no photorealism, no 3d render, no readable text, no letterforms, no characters, no writing
```

---

## P0 · 反向对照（现代插画对照组）

**用来验证提示词真的在起作用。负向词必须反写**，否则模型仍按赛璐璐画，差异出不来。

```
digital painting with deliberately smooth gradient shading, soft airbrush, glossy subsurface rendering,
modern game splash art, 2020s, cinematic volumetric light, high contrast.
A round jack-o-lantern character, large soft specular highlights, cinematic bloom, no flat color fills.
no flat cel shading, no hard shadow boundary, no crisp highlight dots, no paper texture, no text
```

**验收**：对照组应该明显偏「柔镜面 + 无纸感」。如果对照组也画成赛璐璐，说明负向词没生效，换说法重试。

---

## 措辞替换表

| 不要写 | 改写成 |
|---|---|
| `scary` / `spooky` / `eerie` | 具体的结构词：`silhouette`、`one flat shadow block`、`no light source` |
| `subtle highlight` | `small hard highlight dots` |
| `exactly four highlights` | `small hard white highlight dots on the upper left of every lobe`（数量不可靠，见 pitfalls #8） |
| `soft shadow` | `one flat shadow block, crisp hard-edged boundary` |
| `beautiful / high quality` | 换成具体媒介与年代锚点 |
| `text / title` | `a blank empty rectangular cartouche, plain colored shapes only` |
| `no text` | `no readable text, no letterforms, no characters, no writing`（叠写） |
