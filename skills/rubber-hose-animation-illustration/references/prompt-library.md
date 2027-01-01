# 提示词库 · 橡皮管动画

> 模板基于 150 张参考图 + 82 帧动作序列实测。
> **五段式**：① 媒介年代 ② 造型骨架 ③ 动作意图 ④ 工艺色板 ⑤ 负向+纸感。

---

## 0. 变体选择表

| 你要的 | 选变体 | 关键差异 |
|---|---|---|
| 临摹底本 / 原画参考 | A 传统黑白 | monochrome，色数极少 |
| 二次元手书正式产出 | B 彩色赛璐璐 | flat color blocks + hard-edged shading |
| 游戏 / 周边 / 致敬 | C 当代复兴 | bold saturated flat colors |
| 角色设定稿 | D 设定稿 | white paper, pencil line art |

---

## 1. 变体 A · 传统黑白橡皮管

```
1930s rubber hose animation character, inkblot cartoon style, flat monochrome,
jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing,
pie eyes, a solid round black nose, white four-finger gloves, round mitten hands and feet,
egg-shaped torso, heavy black ink contour on plain white background,
exaggerated squash and stretch mid-action pose, high contrast black and white,
no color
```

**负向**：
```
color, sepia, aged photo tone, realistic anatomy, visible elbows and knees,
detailed fingers, 3d render, soft shading, gradient, modern anime, photorealistic
```

---

## 2. 变体 B · 橡皮管 × 二次元赛璐璐（推荐主用）

```
1930s rubber hose animation character in modern anime cel-shading style,
jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing,
pie eyes, a solid round black nose, white four-finger gloves,
round mitten hands and feet, egg-shaped torso, no neck,
flat color blocks with hard-edged two-step shading, no gradients,
bold uniform line art, high-contrast limited palette of 4 colors,
body stretched vertically while leaping, feet flattened on impact,
background: flat solid cream, no gradient, no vignette, simplified shapes,
film grain, slight ink misregistration
```

**负向**：
```
realistic anatomy, visible elbows and knees, detailed fingers, 3d render,
soft shading, gradient, sepia tone, aged photo, photorealistic, lens flare,
modern clothing folds, complex background
```

---

## 3. 变体 C · 当代复兴（茶叶头/小黄人方向）

```
1930s rubber hose aesthetic in modern character design,
bold saturated flat colors, thick ink outlines, cel shading, glossy highlights,
jointless noodle limbs with no elbows and no knees, pie eyes, solid black nose,
white gloves, exaggerated flexible body proportions, dynamic absurd pose,
palette: bold teal #3B6F7E and gold #CFB04D on warm off-white #F8F4F4 with deep plum #1C171B,
background: flat solid color with simple geometric props, no gradient
```

**负向**：
```
realistic anatomy, joints, detailed fingers, soft airbrush, gradient background,
3d render, modern semirealistic anime
```

---

## 4. 变体 D · 角色设定稿（model sheet）

```
1930s cartoon character model sheet, turnaround with front side and back views plus three action poses,
rubber hose character, jointless limbs, pie eyes, black nose, white gloves,
clean pencil line art on white paper, light construction lines visible,
no color, no shading, no background, uniform line weight
```

**负向**：
```
color, painted background, heavy shading, single pose, perspective distortion, text, labels
```

---

## 5. 场景与分镜模板

### 5.1 单镜头场景

```
1930s rubber hose cartoon scene, circular iris vignette frame like an old film,
character with jointless rubber limbs mid-gesture, prop characters with flexible noodle arms,
flat painted background, limited palette, visible film grain, slight frame jitter,
no text, no signage
```

### 5.2 背景（独立字段，不塞 negative）

```
background: flat solid #F4F0E6, large flat color areas, simplified shapes,
no fine clutter, no gradient, no vignette, no characters
```

### 5.3 动作序列（同一角色四帧）

```
four frame action sequence strip of a 1930s rubber hose character,
frame 1 anticipation crouch, frame 2 explosive stretch upward,
frame 3 squash on landing, frame 4 recovery overshoot,
same character same proportions in every frame, plain flat background,
no text, no borders
```

---

## 6. 负向词库（按用途分组）

### 6.1 防解剖泄漏（最关键）

```
realistic anatomy, visible elbows, visible knees, jointed limbs, articulated fingers,
detailed hands, five fingers, muscular definition, skeleton
```

### 6.2 防现代渲染

```
3d render, cgi, octane render, unreal engine, soft airbrush, soft shading,
volumetric lighting, subsurface scattering, ray tracing, motion blur
```

### 6.3 防色偏

```
sepia, aged photo tone, vintage film color cast, faded colors, yellowed paper,
desaturated washed out
```

### 6.4 防渐变

```
gradient, smooth gradient, soft gradient, airbrushed background, glossy reflection,
metallic sheen, vignette
```

### 6.5 防伪文字

```
text, letters, watermark, signature, caption, title, signage, japanese characters, logo
```

---

## 7. 拼装技巧

### 7.1 造型骨架单独抽出来复用

把这段存成常量，每次必带：

```
jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing,
pie eyes, a solid round black nose, white four-finger gloves, round mitten hands and feet,
egg-shaped torso, no neck
```

### 7.2 形变方向要写死

```
# 跳跃
body stretched vertically while leaping, feet flattened on impact
# 受击
torso compressed horizontally and snapped backward from the hit
# 待机
slight vertical breathing bob, body gently squashing and stretching
```

### 7.3 强调"漫画感"而非"写实感"

想要夸张不要写实：

```
exaggerated cartoon proportions, wildly elastic motion, comedic timing, simplified shapes
```

### 7.4 老电影质感（可选尾巴）

```
visible film grain, slight frame jitter, ink misregistration, aged cel texture,
faint horizontal scratches
```

---

## 8. 常见失败与改法

| 失败表现 | 原因 | 改法 |
|---|---|---|
| 关节正常只是有点夸张 | 没写 no elbows | 加 `jointless, no elbows no knees` |
| 眼睛是普通豆豆眼 | 漏了 pie eyes | 加 `pie eyes, full black eyes with a single white slit` |
| 鼻子是褐色小球 | 没说 black | 加 `solid round black nose` |
| 整体发棕 | 省略了 negative | 加 `no sepia, no aged photo tone` |
| 身体有立体渐变 | 漏了工艺段 | 加 `flat color blocks, hard-edged two-step shading, no gradients` |
| 手套发灰 | 阴影污染 | 加 `pure white gloves, clean white` |
| 背景很乱 | 塞进了 negative | 改成独立 `background:` 字段 |
| 出的是普通卡通 | 混写变体 | 三套锚点只选一套 |

---

## 9. 实测修正（2026-11-08 实跑 16 张得出，优先级最高）

> 实测背景：变体 B 彩色赛璐璐，2K，3:4，共 4 轮迭代（v1 → v2 测试批 → v3 → v4）。
> v1 四张全不通过，v4 四张全通过（56/56 人眼 QA 项全过）。
> 详见 `实测验收报告.md`。

### 9.1 规律 1 · 颜色要写"排除法"

单写 `black nose` **不够**——模型会从"红马甲蓝背带裤"的整体语汇里取色，
实测直接出紫色鼻、红鼻。

```
solid pitch-black round nose (absolutely black, not red, not purple, not brown)
```

饼眼同理，必须写全，否则出普通豆豆眼：

```
pie eyes, full solid black eyeballs with a single thin white highlight slit cut across each eye
```

### 9.2 规律 2 · 工艺词写"禁止清单"，不写"要求清单"

只写 `no gradients` 模型仍会在肢体上加一档柔和高光（实测 v2a 批次）。
**要逐个点名它可能加的东西**：

```
ABSOLUTELY NO GRADIENTS anywhere: every shadow is a flat hard-edged shape,
exactly two flat shadow steps, no airbrush shading, no gradient on any limb,
no soft glow, no glossy highlight, matte flat color fills only
```

### 9.3 规律 3 · 形变写"剪影"，不写"数字"

❌ **无效**（实测 v2c 批次）：`the entire body elongated vertically to 150 percent of its normal height`
模型没有长度参照系，百分比等于没说。

✅ **有效**（v4 实测通过）：

```
MID-AIR LEAP: the body is pulled UP into a long vertical stretch,
clearly taller than wide, the head at the top, both arms flung straight up above the head,
both legs trailing long and thin straight down, the feet squeezed flat into small wide oval discs,
the whole silhouette reads as a stretched rubber tube
```

关键词：**`clearly taller than wide` / `clearly wider than tall` /
`the whole silhouette reads as a ... rubber tube`**。
跳跃用 taller than wide，受击用 wider than tall。

### 9.4 规律 4 · 动作写"起势标签 + 身体方向"

三层叠加才出得来：

```
MID-STRIDE WALKING: the body leans forward at about thirty degrees,
the torso tilted diagonally, the front leg planted flat on the ground ahead,
the back leg stretched far behind with a long straight trailing leg,
the arms swinging in wide arcs opposite to the legs,
a strong diagonal line through the whole body
```

1. **大写起势标签**：`MID-AIR LEAP` / `KNOCKED FLAT BY A PUNCH` /
   `MID-STRIDE WALKING` / `STANDING RELAXED`
2. **身体方向**：`the body leans forward at about thirty degrees` / `the torso tilted diagonally`
3. **线条方向**：`a strong diagonal line through the whole body`

缺前两层时，实测走路帧躯干完全没倾斜（v3 教训）。

### 9.5 修正后的完整模板（v4 实测通过）

```
1930s rubber hose animation character in modern anime cel-shading style,
jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing,
pie eyes, full solid black eyeballs with a single thin white highlight slit cut across each eye,
solid pitch-black round nose (absolutely black, not red, not purple, not brown),
white four-finger gloves, round mitten hands and feet, egg-shaped torso, no neck,
flat color blocks with hard-edged two-step shading, ABSOLUTELY NO GRADIENTS anywhere:
every shadow is a flat hard-edged shape, exactly two flat shadow steps, no airbrush shading,
no gradient on any limb, no soft glow, no glossy highlight, matte flat color fills only,
bold uniform line art, high-contrast limited palette of 4 colors
(cream body #F7E7C8, teal overalls #3B6F7E, warm red #C8452F, deep plum outline #2A2230),
<起势标签 + 剪影方向 + 身体方向>,
background: flat solid #F4F0E6, large flat color areas, simplified shapes,
no gradient, no vignette, film grain, slight ink misregistration

Negative prompt: realistic anatomy, visible elbows and knees, jointed limbs, detailed fingers,
3d render, soft shading, gradient, airbrush, glossy highlight, sepia tone, aged photo tone,
photorealistic, lens flare, modern clothing folds, complex background, text, letters, watermark, logo
```

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 橡皮管跳跃与饼眼修正（实测：原基线 3.0 C 级 → 增补后 4.0 B 级）

正向提示词（千问增补）：

```text
1930s rubber hose animation character in modern anime cel-shading style, head attached directly to egg-shaped torso with no neck,
jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing,
solid black pie-cut eyes, completely solid black oval eyes each with a single sharp white wedge slice cut out, a solid round black nose,
pure unshaded flat white four-finger gloves with no grey or blue shadow tint, round oval black shoes,
flat color blocks with hard-edged two-step shading, bold uniform line art, strictly 5 flat colors total: cream background, tan body, black ink, white gloves, one soft brown shadow tone,
leaping straight up with body stretched vertically along the vertical axis, arms stretched upward like long rubber tubes, legs extended straight down,
background: flat solid #F5F0E0 cream, no gradient, no vignette, simplified shapes
```

负向提示词（千问增补）：

```text
white sclera, white eyeballs, normal cartoon pupils, realistic anatomy, visible elbows and knees, neck, collar, mitten hands, shoes with laces, grey gloves, blue shadow on gloves, sepia tone, aged photo, soft shading, gradient, 3d render, photorealistic
```

- 改善点：把饼眼写成实心黑椭圆加一道锐利白色楔形切口，并去掉动作冲突、统一手套为纯白无阴影、收紧为 5 色限定，实测饼眼成型且色数收敛。
- 已知小瑕疵：属 n=1 单样本结果，肢体拉伸节奏与手指数仍需逐张看图确认；负向块请放进 API 负向参数，勿拼进正向。
- 画幅提示：实测在 1024×1024 正方形下完成；若要改成 3:4 / 4:3 等其他比例，请直接改 API 的 size 参数并同步构图句，不要只改提示词文字。
