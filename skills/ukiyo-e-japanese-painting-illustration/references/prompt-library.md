# 提示词库 · 浮世绘 / 日本画

> 负向词**整段复制**，不要删。删一条就可能翻车。
> 校准实测：同一句描述，**加排除句后暖纸底从 5.3% 升到 45.3%**，白边从 70.3% 降到 0.09%。

---

## A 型 · 纯浮世绘

```
ukiyo-e Japanese woodblock print, printed rather than painted,
warm ochre and muted grey-brown dominant palette with small indigo blue accents,
flat colour areas held by a fine continuous black keyblock outline,
one flat colour per area, no gradients, no cast shadows,
high viewpoint with no linear perspective, visible washi paper texture,
indigo blue and vermilion red as the only chromatic accents,
minimal detail density, hand-drawn cel animation still
```

**负向（必抄）**：
```
no cast shadows, no drop shadows, no linear perspective, no photographic lighting,
no 3D render, no glossy highlights, no airbrush gradient, no bloom,
no neon saturation, no western comic shading, no halftone dots,
no painterly brushwork, no soft rendering, no modern CGI, no text, no watermark
```

## B 型 · 浮世绘 x 二次元手书

```
anime cel illustration in a traditional ukiyo-e influenced palette,
modern anime character proportions, contemporary face design,
hand-drawn animation still, flat colour areas with a single hard shadow tone,
indigo blue shadows, warm washi paper texture background,
vermilion red accent on one small detail only,
high viewpoint, strong diagonal composition, minimal background detail
```

**负向（必抄）**：
```
no cast shadow gradients, no soft shadow, no historical costume,
no antique styling on the face, no 3D render, no glossy highlights,
no airbrush, no bloom, no western comic halftone, no busy background,
no text, no watermark
```

## C 型 · 日本画传统（琳派 / 狩野派 / 雪舟）

```
Japanese nihonga painting style, gold leaf ground,
flat decorative colour shapes, bold stylised outlines, no perspective, no cast shadows,
ornamental pattern blocks, strong flat silhouette shapes,
sumi ink contour lines, mineral pigment colours, silk texture
```

**负向（必抄）**：
```
no cast shadows, no linear perspective, no photographic realism, no oil painting,
no western academic shading, no glossy 3D, no text, no watermark
```

## D 型 · 浮世绘线稿（只画骨架）

用于练线条、起稿、分镜线稿。

```
sumi ink line drawing in the manner of an ukiyo-e keyblock,
continuous confident brush contour, sparse structural lines,
black ink on cream paper, no shading, no colour, no background
```

## E 型 · 和风背景美术（无角色）

```
Japanese traditional background art for anime, ukiyo-e influenced,
flat painted colour fields, warm washi paper texture, ochre and grey-brown dominant,
small indigo blue accents,
one hand-wiped bokashi gradient in the sky, no characters, no people,
high viewpoint, strong diagonal architecture, minimal detail
```

## 按画派微调（追加在对应分型后面）

| 画派 | 追加关键词 |
|---|---|
| 北斎 | `dynamic curling wave forms, sharp claw-like foam, triangular mountain masses` |
| 広重 | `vast flat colour fields, a single hand-wiped bokashi gradient, small distant figures` |
| 歌麿 | `refined minimal face, thin arched brows, small round mouth, elaborate coiffure` |
| 写楽 | `extreme frozen expression, angled brows, compressed mouth, theatrical pose` |
| 豊国 | `actor portrait, dramatic foreshortened pose, bold gesture, narrative props` |
| 国芳 | `dense warrior scene, packed composition, dynamic contour lines, fierce energy` |
| 芳年 | `meiji era shin-hanga, early linear perspective, modelled light, western influence` |
| 琳派 | `gold leaf ground, flat decorative motifs, stylised bird and flower shapes` |
| 狩野派 | `folding screen composition, serpentine movement across panels, gold ground` |
| 雪舟 | `single confident brush stroke, dry brush flying white, spare composition` |

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 纯高视点俯视平行屋顶（实测：原基线 3.0 C 级 → 增补后 4.0 B 级）

正向提示词（千问增补）：

```text
ukiyo style flat decorative color illustration inspired by Japanese Edo woodblock color palettes, flat graphic print aesthetic, warm ochre and muted grey-brown dominant palette with limited indigo blue accents. Subject viewed straight from above at a high bird's-eye angle: a cluster of flat solid-color house rooftops arranged parallel to the picture edges and three simple flat-bottomed boats on completely flat uniform blue-grey water, no perspective vanishing point, parallel horizontal lines. Solid opaque uniform color inside every outline, zero ink-wash mottling, fine continuous uniform black contour lines of equal width around each shape. No text, no kanji, no signature, no stamp, no border frame.
```

负向提示词（千问增补）：

```text
cartouche, title box, text, kanji, characters, writing, calligraphy, signature, stamp, hanko, red seal, vermilion seal, seal imprint, vanishing point, one-point perspective, converging street, watercolor wash, ink blending, mottled sky gradient, soft brush shading
```

- 改善点：主体换成纯高视点垂直俯视、与画面边平行的屋顶群加平底船，负向禁画框题签印章与一点透视消失点，实测题签印章与一点透视全部消失（比单加 no text 更稳）。
- 已知小瑕疵：俯视构图下人物不再作为主体出现，若需带人物特写请沿用上方原模板；结果为 n=1 单样本。
- 画幅提示：实测在 size 1024*1024 正方形下完成；若要横卷或竖幅构图，请改 API 的 size 参数并核对平行水平线描述。
