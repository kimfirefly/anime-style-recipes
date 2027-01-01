# 当代后现代 / Postmodern · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface
```

```
negative: no harmonious single style, no coherent palette, no clean vector, no photorealistic render
```

## B. 八个变体

### B1 · 人物主体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, two eras of printed imagery collaged side by side with misregistration offset, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
cohesive single style painting, unified palette, clean confident brushwork, no collage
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
| `R030` | Crown Hotel on Lime Street.jpg | 原作图自备（未随包附带） |
| `R031` | Crown Hotel on Skelhorne Street.jpg | 原作图自备（未随包附带） |
| `R048` | Julian Schnabel - Aktion Paintings 1985-2017, ARoS.jpg | 原作图自备（未随包附带） |