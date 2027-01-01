# 提示词库 Prompt Library

组装顺序：**风格 → 主体 → 动作与构图 → 材质与光线 → 排除项**。
风格词放前面，主体写清楚，最后补细节约束；反过来风格词会被冲散。

---

## 1. 四段式词典

### 媒介（决定颜料物理性）
`watercolor` `gouache` `oil pastel` `wax crayon` `colored pencil` `pen and ink` `digital painting` `paper collage` `clay render` `flat vector` `gouache opaque blocks` `ink wash`

### 技法（决定表面与笔法）
`visible paper grain` `soft brush strokes` `dry brush texture` `wet-on-wet blending` `color bleeding at edges` `visible pencil strokes` `chunky crayon strokes` `cross hatching` `bold clean outlines` `torn paper edges` `layered paper seams` `hand-drawn imperfect lines` `varying line weight` `flat cel shading` `soft airbrush shading`

### 审美（决定造型语言）
`children's picture book style` `Japanese picture book gentle` `European picture book flat color` `retro vintage print` `whimsical dreamlike` `picture book gouache` `storybook character design` `mid-century children's illustration`

### 氛围（决定情绪与色温）
`warm healing` `cozy quiet` `dreamy soft` `calm nostalgic` `playful bright` `slightly melancholic` `gentle breeze` `sunlit afternoon` `crisp morning`

### 场景与氛围补充
`flower meadow` `cozy bedroom with toys` `enchanted forest with soft light` `rainy street` `wooden cabin interior` `seaside at dusk` `autumn forest` `city rooftop at golden hour`

---

## 2. 母提示词模板

### A. 角色（绘本主角）
```text
children picture book illustration, [主体与服装], chibi proportions,
large round eyes, soft round face with rosy cheeks, simple clean shapes,
[线条段], [色板段], [媒介与技法段], [光线段], simple background,
generous negative space, [氛围段], hand painted feel
```

### B. 场景（单页内页）
```text
children picture book illustration, [主体与动作], [场景],
chibi proportions, large round eyes, soft round faces,
[线条段], [色板段], [媒介与技法段], [光线段],
[镜头段: slightly high angle looking down at child / eye level / wide spread],
simple flat composition, generous negative space, [氛围段]
```

### C. 跨页（宽幅）
```text
children picture book illustration, wide double-page spread, [左侧事件] and [右侧事件],
[角色与比例], [线条段], [色板段], [媒介与技法段],
foreground midground background layering, clear focal point,
[中缝气口: open empty space in the middle for the gutter],
clean area reserved for text on the [left/right], [氛围段]
```

### D. 手写标题（封面）
```text
children picture book cover illustration, [主体], [媒介与技法段],
handwritten title lettering, brush pen script, varying stroke weight,
dry brush gaps, playful bouncy baseline, clean empty space in the upper third
for the title, [色板段]
```

### E. 风格样张专用（同主体换配方时只改风格段）
```text
children picture book illustration, [固定主体与构图],
[媒介与技法段], [审美段], [氛围段],
chibi proportions, large round eyes, clean simple background
```

---

## 3. 中文 ↔ 英文速查

| 中文 | English keyword |
|---|---|
| 儿童绘本感 | children's picture book style |
| 手绘感 | hand drawn feel, hand-drawn imperfect lines |
| 纸纹透出 | visible paper grain |
| 水痕 / 晕染 | color bleeding at edges, wet-on-wet blending |
| 干笔飞白 | dry brush texture, dry brush gaps |
| 蜡笔质感 | wax crayon texture, chunky crayon strokes |
| 油画棒 | oil pastel, soft chunky strokes |
| 彩铅 | colored pencil, visible pencil strokes |
| 钢笔排线 | pen and ink, cross hatching |
| 撕纸拼贴 | torn paper edges, paper collage |
| 粗描边 | bold clean outlines |
| Q 版比例 | chibi proportions, large round eyes, big head |
| 平涂赛璐璐 | flat cel shading, clean flat colors |
| 留白 | generous negative space, clean empty space |
| 暖光 | soft warm light, golden hour |
| 手写字 | handwritten lettering, brush pen script |

---

## 4. 负面词库

```
通用：  no text, no watermark, no logo, no signature, no blurry, no low quality,
        no extra objects, no cluttered background, no photorealistic, no 3d render,
人物：  no extra fingers, no deformed hands, no distorted face, no bad anatomy,
        no crossed eyes, no extra limbs, no realistic skin
材质：  no smooth airbrush gradient, no glossy 3d shading, no plastic texture,
        no mosaic noise, no over-sharpened edges
构图：  no busy background, no cluttered composition, no subject too small,
        no unclear focal point, no harsh contrast clipping
```

按需删减，一次别堆满 30 个。

### ⚠️ 「日系」歧义：屏蔽 anime 还是保留 anime？

「日系绘本感」常被模型做成日漫商业插画（锐利线稿、玻璃质感眼睛、复杂渐变）。取舍取决于目标：

| 目标 | 负面词怎么写 |
|---|---|
| 要**纯绘本手绘**（欧美/东方绘本风、铅笔水彩感） | 加 `no anime, no vector art, no digital airbrush, no glossy shading` |
| 要**二次元手书**（保留二次元造型 + 绘本质感） | **不要**屏蔽 anime。改用 `no anime key visual, no moe eyes, no glossy cel shading, no dramatic lens flare` |

目标为二次元手书时，用「压低商业插画感」的词替代「去掉 anime」——否则会把想要的 Q 版造型一并删掉。

---

## 5. 参数建议

| 项 | 建议 | 原因 |
|---|---|---|
| seed | 锁定并记录 | 同一角色跨页一致性的前提 |
| 底模 | 插画 / 水彩类微调底模 | 写实底模做不出松散手绘质感 |
| CFG | 5.0 左右 | 过高会让画面僵硬、纹理糊死 |
| 采样步数 | 25 上下 | 低于 20 笔触散，超过 30 收益很小 |
| 采样器 | Euler a / DPM++ 2M | 稳定、风格偏移小 |
| 材质权重 | 0.8–1.1 | 超过 1.1 纹理会盖掉角色 |
| 迭代 | 每页 3–5 次是常态 | 一次完美是幻想 |
| 分辨率 | 出图 2K 足够，印刷 300 PPI | 盲目上 4K 会拖慢笔刷与导出 |
| 长宽比 | 内页 4:3 或 3:4；跨页 16:9 或 21:9 | 按开本定 |

---

## 6. 迭代顺序

1. 只写主体 + 主风格 + 光影 → 定大方向
2. 加构图、镜头、色板、质感 → 成图稳定
3. 加用途与比例（cover design / double-page spread / kids book cover）→ 版式可控
4. 加负面词并筛图 → 存成自己的风格库

先保风格，再保主体，最后剔除多余元素——顺序反了会出现「细节全保住了，风格却跑掉」。
