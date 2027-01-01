# 提示词库 · 重返金银岛（苏联 1988 动画《金银岛》）

> 四段式：**媒介 + 技法 + 审美 + 氛围**，再加负向词。
> 四段缺一段，模型就会往通用解漂。

---

## 1. 四段式怎么填

| 段 | 写什么 | 本片的固定值 |
|---|---|---|
| 媒介 | 什么年代、什么国家的什么动画 | `1980s Soviet animated television film, hand-drawn cel animation` |
| 技法 | 线、填色、阴影、肌理 | `bold uniform-weight black outlines, flat saturated cel shading, hard-edged two-tone shadows, dense short cross-hatching strokes` |
| 审美 | 造型与色彩的具体规格 | `grotesque caricature proportions, oversized bulbous nose, tiny half-closed eyes, four-colour palette: vermilion red, rust brown, mustard gold, bright cyan` |
| 氛围 | 年代感、质感、画幅 | `4:3 television frame, heavy film grain, rough printmaking texture, 1980s Eastern European television movie` |

**硬性要求**：色数写死（4–5 个色名）、画幅写 4:3、负向词 ≥ 8 条。

---

## 2. 分型模板

### 2.1 A 型 · 角色造型

```
1980s Soviet animated television film, hand-drawn cel animation key art,
bold uniform-weight black outlines, flat saturated colour blocks,
hard-edged two-tone shadows, shadows in a darker version of the same hue,
dense short cross-hatching strokes on skin and wooden surfaces,
grotesque caricature character design, oversized bulbous nose, tiny half-closed eyes,
exaggerated wide chin, large toothy grin, pale cream skin, big white gloves,
four-colour palette: vermilion red, rust brown, mustard gold, bright cyan, on cream paper,
4:3 television frame, heavy film grain, rough printmaking texture
```

**主体句插在"caricature character design"之后**：
"a tall doctor in a dark green frock coat with a white ruffled shirt, holding a black bottle in one gloved hand"

### 2.2 B 型 · 场景与道具

```
1980s Soviet hand-painted animation background, cel-painted sky with soft painted clouds,
stylised interior of a wooden ship cabin, exaggerated simplified perspective,
thick black ink outlines, flat saturated colour blocks,
dense hatching strokes rendering wood grain and plank shadows,
sparse graphic props, big foreground object framing the shot,
4:3 television frame, aged print texture, heavy film grain
```

### 2.3 C 型 · 夸张透视镜头

```
1980s Soviet animation establishing shot, extreme foreground perspective,
a huge ship's prow filling one third of the frame, tiny crewmen in the middle distance,
bold black outlines, flat saturated colour blocks, hard-edged two-tone shadows,
four-colour palette: vermilion red, rust brown, mustard gold, bright cyan,
4:3 television frame, heavy film grain
```

### 2.4 D 型 · 线稿底本

```
black ink line drawing, 1980s Soviet animation model sheet,
uniform weight contour lines, no shading, no colour,
cross-hatching only on clothing folds and wooden surfaces,
grotesque caricature proportions with huge nose and small eyes,
white paper, clean scan
```

### 2.5 风格锚图（先出这一张）

```
1980s Soviet animated television film, hand-drawn cel animation,
a single character standing on a wooden deck, full body,
bold uniform-weight black outlines, flat saturated colour blocks,
hard-edged two-tone shadows, dense short cross-hatching strokes,
grotesque caricature proportions, oversized bulbous nose, tiny half-closed eyes,
pale cream skin, four-colour palette: vermilion red, rust brown, mustard gold, bright cyan,
4:3 television frame, heavy film grain
```

---

## 3. 负向词库（每条提示词至少 8 条）

**禁日漫化**
```
no anime, no japanese shoujo style, no big sparkling anime eyes,
no moe, no chibi, no clean vector art, no modern digital painting
```

**禁平滑**
```
no soft gradient shading, no airbrush, no glossy specular highlight,
no rim light, no bloom, no smooth plastic surface
```

**禁海报化**（防止滑向苏联构成主义）
```
no propaganda poster, no constructivist geometry, no photomontage,
no photorealistic rendering, no 3d render
```

**禁伪文字与字幕**
```
no subtitles, no captions, no watermark, no lettering, no signage text, no logo
```

**禁现代**
```
no modern clothing, no contemporary technology, no sneakers, no wristwatch
```

**加强排线（肌理不足时追加）**
```
no perfectly clean solid fills, no vector-like flat shapes, no smooth airbrush background
```

---

## 4. 一致性做法（成组出图时）

1. **固定种子** —— 同一角色组用同一个 seed。
2. **先出一张风格锚**，后续全部图生图承接构图（`reference_images` 带锚图）。
3. **角色描述逐字复制**，一个字都不改。只换姿势与表情。
4. **背景组单独立锚**（B 型），不要和人物一起生成 —— 混着生成会互相污染。
5. **参考图用法**：`reference_images` 里按顺序引用为 **图1、图2**，
   正文里明确写"参考 图1 的线条与配色"。
   **参考图必须无字幕无水印**，带字幕的图会让模型学着画字幕。

---

## 5. 一致性补丁（实测复盘沉淀）

- **荒诞解剖不足**（出图变成正常脸）：
  `anatomically exaggerated bulbous nose, tiny half-closed eyes, exaggerated wide chin,
  a mouth twice as wide as a normal face`
- **排线不见**：
  `dense short cross-hatching strokes, every wooden surface covered in visible hatching`
- **阴影没有（模型给环境光柔影甚至无影）**：
  `the figure has a clearly visible flat shadow on one entire side, dark and solid,
  occupying at least one quarter of the visible figure`
- **高光太软**：
  `small hard-edged highlight shapes on the forehead and nose bridge, no soft gloss`
