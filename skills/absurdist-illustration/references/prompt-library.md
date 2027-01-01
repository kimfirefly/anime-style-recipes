# 荒诞主义 / Absurdism · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。
>
> **本画派特殊规则**：提示词里要写**具体动作**，不写「荒诞」这个词。
> 「absurd」作为形容词模型理解不了，「a child explaining the death of the universe on a classroom podium」它能。

## A. 主干模板

```
absurdist anime key visual, ordinary setting with no reason for the situation,
deliberate empty composition with the subject small in frame, deadpan expression,
flat colours that are not fully filled, uneven incomplete colour blocks,
muted low saturation palette, visible pencil construction lines,
hand painted cel animation still
```

```
negative: no horror, no grotesque body horror, no melting forms, no surreal dream logic,
no vivid high saturation colors, no fully flat cel shading, no busy cluttered background
```

## B. 八个变体

### B1 · 人物主体（不合时宜的日常）

```
absurdist anime key visual, a child explaining the death of the universe on a classroom podium,
ordinary classroom with no reason for the situation, deadpan expression, subject small in frame,
deliberate empty composition, flat colours that are not fully filled, uneven incomplete colour blocks,
muted low saturation palette, visible pencil construction lines, hand painted cel animation still
```

### B2 · 场景主体（留白吞掉主体）

```
absurdist anime key visual, a vast empty parking lot with one person standing in the far distance,
wide environmental scene, no dominant figure, deep spatial layers, horizon placed high,
deliberate empty composition, flat colours that are not fully filled,
muted low saturation palette, visible pencil construction lines, hand painted cel animation still
```

### B3 · 静物主体（无意义的精确）

```
absurdist anime key visual, a meticulously arranged ordinary object on a plain table,
exaggerated precision applied to something completely meaningless,
still life arrangement, three objects maximum, single soft directional light,
flat colours that are not fully filled, uneven incomplete colour blocks,
muted low saturation palette, visible pencil construction lines, hand painted cel animation still
```

### B4 · 构图变体（表情不配合）

```
absurdist anime key visual, centred symmetrical composition, subject at exact centre,
generous equal margin on all sides, calm blank facial expression while the scene behind is chaotic,
flat colours that are not fully filled, muted low saturation palette,
visible pencil construction lines, hand painted cel animation still
```

### B5 · 色彩变体（限定色板）

```
absurdist anime key visual, ordinary setting with no reason for the situation,
restricted palette of exactly four muted colours, no colour outside the specified set,
no fully filled flat colour blocks, incomplete colour areas,
deadpan expression, large empty space, visible pencil construction lines,
hand painted cel animation still
```

### B6 · 材质变体（工序感）

```
absurdist anime key visual, visible pencil construction lines and pencil smudges,
some areas of the drawing left unpainted, slight registration offset between pencil and colour,
muted low saturation palette, uneven incomplete colour blocks,
hand painted cel animation still, production artwork look
```

### B7 · 二次元转译

```
anime background painting, hand painted, a specific absurd event staged in an ordinary everyday location,
one deliberate empty composition with the subject small in the frame, deadpan character acting,
two-layer cel shading but with deliberately unfilled colour patches, muted low saturation palette,
cold blue-grey shadows instead of black, one thin highlight band per surface,
12fps animation feel, visible pencil construction lines
```

```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow,
no airbrush, no heavy black outline, no vivid high saturation colors, no horror, no melting forms
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
horror monster illustration, dark gritty scene, melting surreal forms,
vivid oversaturated colours, full flat cel shading, busy detailed background
```

出图后应当**明显不像**本画派——若看着像，说明模型把荒诞做成了恐怖或超现实，需回主干模板。

## C. 五个荒诞动作（写动作，不写「荒诞」）

| 动作 | 提示词写法 |
|---|---|
| 不合时宜的日常 | `a child explaining the death of the universe on a classroom podium` |
| 空间留白过大 | `subject small in frame`, `deliberate empty composition`, `generous empty space` |
| 表情不配合 | `deadpan expression`, `calm blank face while the scene behind is chaotic` |
| 无意义的精确 | `exaggerated precision applied to something completely meaningless` |
| 重复而无进展 | `the same action repeated with no progression, only small details change` |

## D. 数量与比例要写死

`a little empty space` 不如 `subject occupies less than a quarter of the frame` 稳。
`not fully filled` 不如 `about twenty percent of the canvas left as unpainted paper` 稳。

## E. 通用尾巴（所有支都加，不可省）

```
visible pencil construction lines, some areas left unpainted, muted palette, slight registration offset
```

**图「太干净」是 AI 味的主因。**这三个词能显著压掉塑料感。

## F. 锚点参考

| 编号 | 作品 | 样本说明 |
|---|---|---|
| `AB01` | 轮询企鹅罐（冷调留白） | 外部参考图自备（未随包附带） |
| `AB02` | 绝望先生（淡彩死鱼眼） | 外部参考图自备（未随包附带） |
| `AB03` | 百鬼夜行抄（浮世绘怪谈） | 外部参考图自备（未随包附带） |
| `AB04` | 怪化猫（艳而脏） | 外部参考图自备（未随包附带） |
| `AB05` | Bosch《人间乐园》 | 外部参考图自备（未随包附带） |
| `AB06` | Ensor《好奇者》 | 外部参考图自备（未随包附带） |
| `AB07` | Goya《Los Caprichos》 | 外部参考图自备（未随包附带） |
