# 观念艺术 / Conceptual Art · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness
```

```
negative: no elaborate illustration, no decorative flourish, no busy detail, no colorful palette, no fantasy rendering
```

## B. 八个变体

### B1 · 人物主体

```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
conceptual art photograph, plain gallery wall, one ordinary object presented without styling, accompanying typed text panel occupying a large part of the frame, flat even lighting, no decorative flourish, muted desaturated palette, deliberate emptiness, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, one plain object plus a typed text panel taking a third of the frame, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
ornate baroque still life, rich golden lighting, detailed decorative flourish, warm saturated palette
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
| `R024` | Marcel Duchamp's bicycle wheel.jpg | 原作图自备（未随包附带） |
| `R025` | Bicycle wheel by Marcel Duchamp, 1913, this version 1964 - Galleria nazionale d'arte moderna - Rome, Italy - DSC05467.jpg | 原作图自备（未随包附带） |
| `R045` | Duchamp Fountaine.jpg | 原作图自备（未随包附带） |