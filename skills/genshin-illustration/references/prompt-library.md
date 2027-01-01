# 提示词库

## 四段式结构（不要打乱顺序）

```
[1 媒介+技法]  [2 审美+年代锚点]  [3 氛围/内容]  [4 硬性要求 + negative]
```

**顺序有讲究**：模型对前段的权重最高。先说"怎么画"再说"画什么"，
先说"不要什么"会显著削弱前段的正向描述。

### 段 1 · 媒介 + 技法（最关键）
必须点名：赛璐璐 / flat opaque color fills / hard edges / 2-step shading /
small hard highlight dots / cool purple shadows。
"anime style" 太泛，模型会给现代插画。

### 段 2 · 审美 + 年代锚点
`modern commercial anime`（要现代插画时用）vs `game splash illustration`（要原神时用）。
年代锚点：`80s anime cel`、`2020s gacha game art`。

### 段 3 · 氛围 / 内容
主体、动作、光源、装饰母题。写具体物（纸灯笼、石灯笼、竹、枫叶），
不写抽象词（"magical"、"dreamy"——见坑）。

### 段 4 · 硬性要求 + negative
硬性要求是**正向**句子：`full frame of paint edge to edge, no canvas edge, no border`。
negative 单独一行。

### 尾部 · 纸感三件套（手书专用）
`paper texture` + `visible brush strokes` + `warm off-white paper`

---

## 模板 1 · G1 原神角色立绘（实测可用）

```
anime game character splash illustration, cel-shaded, flat opaque color fills with hard edges,
2-step shading, small hard highlight dots, deep cool-purple shadows (hue 220-260),
vivid warm key colors, clean confident line art, a young woman with a red paper talisman and dark hair,
bold red and gold ornamental background, dynamic diagonal composition,
full frame of paint edge to edge, no canvas edge, no border, 4k game art
negative: no smooth gradient shading, no airbrush, no soft airbrush highlights, no pure black shadow,
no grey shadow, no photo, no 3d render, no blurry, no glossy plastic surface, no neon glow
```

## 模板 2 · G1 夜景立绘（冷暖配平版，实测可用）

```
anime game character splash illustration, cel-shaded, flat opaque color fills with hard edges,
2-step shading, small hard highlight dots, deep cool-purple shadows,
equal areas of warm lit lantern surfaces and cool shadow blocks,
a swordsman in blue and white robes standing in a night festival,
warm lantern light against deep blue night, high saturation limited palette,
full frame of paint edge to edge, no canvas edge, no border
negative: no smooth gradient shading, no airbrush, no pure black shadow, no grey shadow,
no photo, no 3d render
```

## 模板 3 · G2 场景环境

```
anime game environment background art, painterly flat color blocks, simplified shapes,
limited color palette of jade green teal and warm stone,
a chinese-style mountain city with layered pagodas and misty peaks,
atmospheric perspective with few details in the distance, hand painted game art,
edge to edge paint, no frame
negative: no hyper detailed background, no photorealistic, no smooth gradient,
no gray muddy shadow, no vignette, no text, no watermark
```

## 模板 4 · G3 二次元手书 · 角色 + 毛笔标题（实测最接近目标）

```
hand-painted anime brush illustration on warm off-white paper, gouache and ink,
visible brush strokes, flat opaque color blocks with hard edges, 2-step cel shading,
small hard highlight dots, cool purple shadows, a girl holding a paper lantern,
bold vertical chinese brush calligraphy title in deep ink black in the upper left corner,
small red seal stamp, bamboo and maple leaves, paper texture,
full frame of paint edge to edge
negative: no smooth gradient blending, no airbrush, no pure black shadow, no grey shadow,
no canvas edge, no border, no stretcher, no fake characters, no latin letters, no watermark
```

## 模板 5 · G3 竖版书法卷轴

```
vertical hanging scroll poster, hand-painted anime brush illustration on textured rice paper,
gouache flat color blocks with hard edges, cel shaded girl in hanfu standing beside a stone lantern,
one large bold chinese brush calligraphy character in deep ink, dry brush texture,
huge negative space, restrained muted palette of indigo ochre and ink black,
full frame of paint edge to edge
negative: no smooth gradient blending, no airbrush, no pure black shadow, no grey shadow,
no canvas edge, no border, no fake characters, no latin letters
```

## 模板 6 · 对照组：现代插画（负向词必须反写）

```
deliberately smooth gradient shading on the character, large soft airbrush highlights,
subtle grey blended shadows, glossy plastic rendering, no flat opaque color fills,
modern commercial anime illustration of a girl holding a paper lantern, soft painterly background
```

注意：负向词不能直接写成"no smooth gradient"，否则模型会反向理解成"要柔"。
要写成**肯定句描述错误做法**：`deliberately smooth gradient shading`、`no flat opaque color fills`。

---

## 图生图（参考图驱动）

必须显式引用：
```
reference_images: [上传的参考图 URL]
prompt: "refer to 图1 for the character design and costume, redraw as hand-painted anime brush illustration ..."
```
不写"图1"，模型会自由发挥。

## 背景独立字段

背景必须写成独立句子，不能只塞进 negative：
```
background: flat solid #F2EDE3, no gradient, no vignette
```
塞 negative 无效（实测）。

## 比例词

`half the canvas` / `a quarter of the frame` 这类占比词会被朝更极端读。
一律下调一档，并补 `restrained, subdued, earthy`。

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 角色立绘去符文负向拆分（实测：原基线 3.5 B 级 → 增补后 4.0 B 级）

正向提示词（千问增补）：

```text
anime game character splash illustration, cel-shaded, strict two-tone flat color fills with razor-sharp hard shadow boundaries on skin hair and clothing, small hard white highlight dots only on irises, a young female anime character with dark hair and a dark indigo-and-white outfit with red-and-gold trim standing in a knee-up pose occupying about 45 percent of the canvas area, cool violet shadow blocks on hair and sleeves against warm skin and hair base color, background: dense vermilion and muted gold traditional geometric cloud-pattern paper backdrop filling the frame edge to edge, flat graphic pattern
```

负向提示词（千问增补）：

```text
smooth airbrush gradient on hair or skin, glossy hair sheen bands, shiny plastic skin, neon glow, 3d render, photorealistic, text, letters, kanji, calligraphy, talisman writing, seal stamp, watermark, close-up headshot, cropped shoulders only
```

- 改善点：去掉会带字符符文的道具描述，把负向独立拆出（含 talisman writing、seal stamp 等），明确膝上半身影距与虹膜小硬点高光，实测立绘字符杂物减少、色块更干净。
- 已知小瑕疵：背景几何云纹纸底较密，人物轮廓对比依赖服装深靛色压住；属 n=1 单样本实测结果。
- 画幅提示：本次 size=1024*1024 正方形出图；立绘如需竖版 2:3 或 3:4，请直接改 API 的 size 参数并同步人物占画面比例句。
