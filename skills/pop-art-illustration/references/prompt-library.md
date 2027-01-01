# 波普艺术 / Pop Art · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture
```

```
negative: no soft shading, no painterly brushwork, no 3d render, no muted palette, no fine detail, no gradient
```

## B. 八个变体

### B1 · 人物主体

```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
pop art silkscreen print, flat screenprinted colour, bold black keyline, limited palette of four to six commercial colours, visible halftone dots and misregistered print edges, repeated grid of the same iconic consumer symbol, comic source image, screenprint texture, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, thick black keyline and flat screenprinted colour, limited four-colour palette, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
painterly oil brushstrokes, muted vintage palette, soft edges, atmospheric perspective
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
| `R022` | Andy Warhol Campbell's Soup Cans (MoMA - New York).jpg | 原作图自备（未随包附带） |
| `R023` | Campbell's Soup Cans by Andy Warhol.jpg | 原作图自备（未随包附带） |
| `R038` | Whaam! - Roy Lichenstein.jpg | 原作图自备（未随包附带） |