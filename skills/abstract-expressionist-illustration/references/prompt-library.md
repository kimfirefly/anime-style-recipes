# 抽象表现主义 / Abstract Expressionism · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through
```

```
negative: no recognizable subject, no illustrative detail, no symmetrical composition, no smooth airbrush, no crisp line art, no centered subject
```

## B. 八个变体

### B1 · 人物主体

```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
abstract expressionist action painting, spontaneous gesture, dripped and splattered paint, thick impasto ridges, no recognizable subject, all-over composition, muddy mixed colour field, visible physical motion trails, unpainted canvas showing through, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, three to five layers of visible gesture strokes, slow crossfade, drip trails, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
smooth purple and blue gradient background, soft blurry blobs, no texture, no gesture
```

出图后应当**明显不像**本画派——若看着像，说明模型没吃到本派特征，需回主干模板。

## C. 数量与比例要写死

`sparse vivid colour accents` 不如 `vivid accents on 15 percent of the canvas` 稳。
`three identical` 比 `some` 稳。

## D. 通用尾巴（所有支都加，不可省）

```
ink misregistration, paper grain, visible halftone dots
```

**图「太干净」是 AI 味的主因。**这三个词能显著压掉塑料感。

## E. 锚点参考

| 编号 | 作品 | 样本状态 |
|---|---|---|
| `R021` | Mark Rothko, Seagram Murals, shown at the Fondation Louis Vuitton, Paris in 2024.jpg | 原作图自备（未随包附带） |
| `R032` | Number 1, 1950 (Lavender Mist) by Jackson Pollock (1950).jpg | 原作图自备（未随包附带） |
| `R044` | Convergence Paths.jpg | 原作图自备（未随包附带） |