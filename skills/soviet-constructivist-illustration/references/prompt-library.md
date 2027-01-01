# 提示词库 · 苏联画风

四段式：**媒介 + 技法 + 审美 + 氛围 + 负向**。缺一段模型就往通用解漂。

`[方括号]` 是变量位，其余照抄。负向词至少留 6 个。

---

## 1. 通用参数默认值

| 参数 | 默认 | 备选 |
|---|---|---|
| 画幅 | `3:4`（海报）／`16:9`（横幅） | `1:1` `9:16` `4:3` `21:9` |
| 分辨率 | `2K` | `1K` 快测／`4K` 终稿 |
| 种子 | 固定 | 成组出图时**必须固定** |

---

## 2. 四段式配方（骨架）

```
[媒介] Soviet Russian Constructivist poster, silkscreen print on aged cream paper, 1920s.
[技法] flat vector shapes, hard-edged, strong 35-degree diagonal axis, photomontage of a [主体]
       cut against geometric planes, bold heavy geometric sans-serif headline block, 45-degree
       halftone dot shading, four-colour palette: vermilion red, ink black, cream paper, mustard yellow.
[审美] Russian avant-garde in the manner of Rodchenko and El Lissitzky; De Stijl grid discipline;
       zero ornament; every element load-bearing.
[氛围] revolutionary momentum, industrial optimism, 1919 street poster.
[负向] 3d render, gradient, drop shadow, rounded corners, glossy, neon, photorealistic skin,
       modern corporate poster, swiss minimalism.
```

**为什么这样写**：`媒介` 决定质感（印刷 vs 绘画）；`技法` 是可控的物理参数（色数、角度、层次）；
`审美` 给流派锚点防跑偏；`氛围` 给情绪。模型对「技法」最敏感，所以把数字和角度写死在那里。

---

## 3. 三分支完整模板

### 3.1 A 俄国构成主义

```
Soviet Russian Constructivist poster, silkscreen print on aged cream paper, 1920s.
Hard-edged flat vector shapes with no volume and no light source, strong 35-degree diagonal axis
running corner to corner, photomontage of a [主体] hard-cut against overlapping geometric planes,
bold heavy geometric sans-serif headline lettering treated as a solid graphic block, 45-degree
halftone dot shading, four-colour palette: vermilion red, ink black, cream paper, mustard yellow,
asymmetric composition with large empty paper areas.
Russian avant-garde graphic language in the manner of El Lissitzky and Alexander Rodchenko;
De Stijl grid discipline; zero decorative ornament; every element load-bearing.
Revolutionary momentum and industrial optimism, 1919 city street poster.
Negative: 3d render, gradient, drop shadow, rounded corners, glossy, neon, purple gradient,
glow, oil painting, realistic skin, soft chiaroscuro, modern corporate poster, swiss minimalism,
no stars, no hammer and sickle, no national emblem, no flag, no insignia badge, no art deco,
no symmetry, no ornament, no filigree.
```

变量位：主体（如 `a female worker holding a bundle of wheat`）、轴角度（30/35/45）、色板（按 style-bible）。

> **通用追加（贴在负向段尾部）**：`ink misregistration, paper grain, visible halftone dots` —— 不加这层，
> 图会"太干净"，那正是 AI 味的主要来源。真实 1920s 印刷有套印误差，1950s 油画有笔触与画布纹。

### 3.2 B 社会主义现实主义

```
Soviet Socialist Realist oil painting, late 1940s.
Heroic [主体：工人 / 集体农庄女工 / 年轻运动员] group, athletic build, rounded monumental forms,
determined upward gaze, dramatic single hard key light from the upper left, clear hard-edged shadow,
warm saturated palette of vermilion red, cobalt blue, gold ochre and cream, the group arranged as a
single shallow frieze across the lower two thirds of a portrait frame, one continuous scene with no
split panels, no diptych and no duplicated figures.
Academic realist painting in the manner of Isaak Brodsky and Alexander Deineka;
optimistic post-war collective realism; smooth confident brushwork; no abstraction.
Collective optimism and civic grandeur, a state museum canvas of 1948.
Negative: flat vector, geometric shapes, flat graphic shadow, vector-style hard shadow, poster
layout, sans-serif block, graphic design, 3d render, neon, cyberpunk, anime, muted desaturated
palette, gore, grunge, modern electronics, contemporary typography.
```

**注意**：B 支一定要写 `oil painting` + `academic realism`，且负向里必须排除平面设计词，
否则模型给你海报而不是绘画。

### 3.3 C 宣传海报 · 太空时代

```
Soviet space-race propaganda poster, 1962, offset screen print on slightly yellowed paper.
[主体：火箭 / 宇航员 / 卫星] simplified into a flat geometric silhouette, starburst rays and
orbit lines radiating behind it, 45-degree halftone dot shading for all shading, limited palette of
vermilion red, deep indigo, cream, mustard yellow and ink black, bold diagonal composition with a
wide band of heavy geometric sans-serif headline lettering at the top, circular badge motif in one
corner, flat colour shapes with no light source and no perspective.
Eastern Bloc space-age graphic design, optimistic pre-Apollo visual language, screen-printed
public-information poster.
Fulsome technological optimism, the confidence of 1962.
The result is a flat full-bleed graphic poster filling the entire frame — no wall, no brick texture,
no surrounding environment, no mockup, single continuous image.
Negative: photorealistic, NASA logo, SpaceX, starfield photograph, chrome reflections, glossy 3d,
lens flare, modern electronics, american flag, flat pastel palette, no wall mockup, no brick texture,
no split panels, no diptych, no duplicated composition, single continuous image.
```

### 3.4 变体：战争时期海报（1941–45）

```
Soviet wartime propaganda poster, 1942, lithograph on paper.
[主体] rendered as a monumental simplified figure, stark high-contrast lighting, heavy black
outlines, limited palette of vermilion red, ink black, cream and grey, dynamic upward diagonal
composition, large blocky headline typography.
Alexander Deineka and Irakli Toidze wartime graphic language; emotionally charged but readable at
street distance; heroic and urgent.
Collective resistance and sacrifice, 1942.
Negative: modern electronics, contemporary typography, glossy 3d, neon, gore, photorealistic gore.
```

---

## 4. 成组出图的一致性做法

同一套要成组（角色设定表、背景组、关键帧组）时：

1. **先出一张风格锚**：确认后固定它的种子、画幅、色板描述，之后不再改。
2. **后续全部图生图**：把锚点图作为 `input_urls` 传入，提示词写
   `keep the exact colour palette, composition axis angle and grain texture of the reference; replace only [X]`。
3. **色板复述**：每条提示词**结尾**再复述一次色板（重复比前置更稳）。
4. **角色描述逐字复制**：五视图（正面／四分之三侧／侧面／背面／表情表）用同一段描述，一个字都不改。
5. **发色与服装色逐张比对**：角色组最常漂的就是这两项，出完要单独核对。

---

## 5. 常见塌陷与对应改法

| 现象 | 改法 |
|---|---|
| 出了通用几何海报 | 补 `no volume, no light source` + 具体轴角度 + 色数与颜色名；负向加 `generic geometric poster, swiss minimalism` |
| B 支出了海报 | 删掉全部 `flat / geometric / poster`；补 `oil painting, academic realism, rounded monumental figures` |
| A 支出了写实 | 补 `flat vector print, no volume, hard-edged shapes`；负向加 `oil painting, realistic skin` |
| 出现渐变／发光／投影 | 负向词不足或权重不够；把 `flat` 提到句首并加 `gradient, airbrush, glow, drop shadow` |
| 色板被忽略 | 提示词结尾复述色板；降低总长度（太长会稀释约束） |
| 西里尔字母拼错 | 不是失败。改留白占位，后期加字 |
| 年代错位 | 负向加 `no modern electronics, no contemporary typography` |
| 主体被裁断 | 补 `full subject visible, wide margin on all sides, generous empty space` |
| **画面被切成上下两幅／同一构图重复出现** | 实测教训：竖幅里写 `horizontal composition` 会诱发双联画。改为 `single shallow frieze across the lower two thirds, one continuous scene, no split panels, no diptych` |
| **海报被渲染成"贴在砖墙上的实物"** | 实测教训：`pasted on a city wall` 会被字面执行成 mockup。改为 `flat full-bleed graphic poster filling the entire frame, no wall, no surrounding environment, no mockup` |
| **标题位置出现空白矩形色块** | 实测教训：AI 把 `headline lettering treated as a solid graphic block` 画成了空白色块。改为 `bold heavy geometric sans-serif headline lettering, visible letterforms`，或干脆留白后期加 |

---

## 6. 安全与合规替换

| 想做 | 改成 |
|---|---|
| 政治口号 / 阶级斗争题材 | 工业、航天、体育、儿童教育、基建主题 |
| 复刻某张具体名作 | 只写类型与手法（`Russian avant-garde poster language, 1920s`），不写作品名 |
| 真实历史人物形象 | 概括化的人物类型（`a determined female welder`），不给真人相貌 |
| 敌方／敌人形象 | 中性对手（`a rival machine`, `a threatening storm`），不做仇恨符号 |

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 空白红幅标题区构成主义（实测：原基线 3.0 C 级 → 增补后 4.5 A 级）

正向提示词（千问增补）：

```text
Soviet Russian Constructivist graphic poster in the style of El Lissitzky and Alexander Rodchenko, silkscreen print on warm cream paper, 1920s. Strong 35-degree diagonal load-bearing axis from bottom-left to top-right built from overlapping flat geometric rectangles, bars and circles in strict four-color spot palette only: vermilion red, carbon black, warm cream paper, mustard yellow. A stylized heroic factory worker figure and a simplified geometric rocket built only from flat triangles and trapezoids arranged along the diagonal beam, flat unmodulated color shapes with no volumetric shading. In the upper-left quarter, one large empty solid vermilion-red rectangular block of pure flat geometry left completely blank for later typography
```

负向提示词（千问增补）：

```text
star, five-pointed star, stars, emblem, flag, lettering, text, letters, Cyrillic text, Russian words, Latin letters, typography, headline, words, glyphs, alphabet, gradient sky, purple gradient, flame glow, 3d rendering, bevel, drop shadow, gradient shading
```

- 改善点：把 headline 文字诉求改成「左上四分之一一块纯朱红空白矩形块供后期排版」，同时负向排除五角星、徽记与文字字母，实测伪西里尔字与五角星全部消失。
- 已知小瑕疵：标题区目前是纯几何色块，正式海报文字仍需后期排版加上；为 n=1 单样本实测记录。
- 画幅提示：实测 size=1024*1024；海报若要竖版，请优先改 API 的 size 参数，并相应调整 35 度对角轴与左上红块位置描述。
