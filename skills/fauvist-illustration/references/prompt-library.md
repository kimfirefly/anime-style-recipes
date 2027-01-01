# 野兽派 / Fauvism · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture
```

```
negative: no realistic perspective, no chiaroscuro, no muted earth palette, no smooth gradient, no 3d render, no photorealistic
```

## B. 八个变体

### B1 · 人物主体

```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
fauvist oil painting, raw pigment straight from the tube, saturated non-naturalistic colour on at least three quarters of the canvas, bold flat broad brushstrokes, arbitrary colour harmony, flattened perspective without chiaroscuro, heavy outlines optional, outdoor sunlit scene, visible paint texture, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, flat non-naturalistic colour blocks, no chiaroscuro, three-colour clash per region, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
muted earth tone landscape painting, soft chiaroscuro, realistic perspective, grey shadows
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
| `R007` | La Musique, par Henri Matisse (1910).jpg | 原作图自备（未随包附带） |
| `R008` | Henri matisse, la musica, 1910, 01.jpg | 原作图自备（未随包附带） |
| `R034` | L'Atelier rouge, par Henri Matisse.jpg | 原作图自备（未随包附带） |