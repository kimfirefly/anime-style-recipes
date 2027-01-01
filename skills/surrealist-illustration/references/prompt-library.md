# 超现实主义 / Surrealism · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element
```

```
negative: no cartoon exaggeration, no flat vector, no childish fantasy, no low detail, no flat lighting, no busy background
```

## B. 八个变体

### B1 · 人物主体

```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
surrealist painting, dream logic with photographic rendering, impossible juxtaposition of ordinary objects, vast empty ground plane occupying two thirds of the frame, LOW SUN NEAR THE HORIZON, long raking shadows stretching across the ground, deep elongated shadow in the foreground, calm presentation of the absurd, sharp realistic detail on the impossible element, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, one calm impossible juxtaposition against a vast empty ground plane, hard single light source, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
high fantasy cartoon, exaggerated creatures, flat cel shading, busy detailed background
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
| `R019` | Dargenta & Salvador Dali The persistance of Memory.png | 原作图自备（未随包附带） |
| `R020` | The Vision of the Son of Man Ferraese School 16c.jpg | 原作图自备（未随包附带） |
| `R037` | The Treachery of Images (6343745911).jpg | 原作图自备（未随包附带） |

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 具象不可能物件超现实（实测：原基线 2.0 D 级 → 增补后 4.5 A 级）

正向提示词（千问增补）：

```text
surrealist oil painting in the manner of Magritte, dream logic rendered with crisp realistic detail: on the left third a lone man in a dark suit facing right holding a closed umbrella with a goldfish inside it, an open wooden door standing upright alone on bare flat sand in the middle distance slightly ajar revealing blue sky on the other side, an apple floating motionless two metres above a stone table casting a detached shadow on the ground, vast empty ochre ground plane and pale calm sky, soft late-afternoon light, meticulous realistic painting of impossible objects, calm matter-of-fact mood, muted ochre umber and slate palette
```

负向提示词（千问增补）：

```text
photorealistic camera photo, ordinary unaltered landscape, ordinary unaltered man, cartoon style, anime, flat vector, childish fantasy, busy background, text, watermark, low detail, blurry
```

- 改善点：把抽象怪诞词换成三件具象不可能物件（西装男持装金鱼雨伞、沙地独开门透天光、悬停苹果投下分离阴影），保留精确写实笔触与土褐冷灰色调，实测梦境并置与物件逻辑都出来了。
- 已知小瑕疵：去掉与画风矛盾的「禁止一切写实照片感」后，整体仍偏写实油画质感（这是本配方刻意保留的）；属 n=1 单样本对照。
- 画幅提示：本次实测 size=1024*1024；要改竖幅或横幅时优先调整 API 的 size 参数，并在正向里同步调整左三分之一等位置描述。
