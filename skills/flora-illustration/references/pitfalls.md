# 踩坑清单 · 植物花朵（二次元手书）

12 条，全部来自本支线实跑与既有支线的交叉教训，按「出现频率 × 破坏力」排序。

---

### 01　花瓣全等长 + 等角度 = 齿轮状
所有花头都会滑向这个默认值。模型写「a flower with many petals」时，默认给等长等角的一圈。
**修法**：写明轮次与差异，例如 `three overlapping layers of petals, the back layer longest and
palest, the front layer shortest and deepest, each layer rotated half a step`。

### 02　高光只写形状不给数量，模型干脆不给
写 `soft highlights` 会被整张忽略或糊成一坨。
**修法**：写数量 + 位置。`exactly three small hard white dots on the upper petals`。

### 03　暗部写太重 → 通体蓝紫，固有色全丢
`cool violet shadows` 单独出现时，模型会把冷紫当成整朵的主色。
**修法**：显式加 `do not tint the whole flower, keep the base color pure`，并把冷紫限定在
`falls only on the shadow plane`。

### 04　柔镜面高光 = AI 味第一标志
模型默认给高饱和塑料感 + 大面积柔光斑。
**修法**：正向写 `small hard dots, never a soft glow`，负向写 `no soft airbrush highlights,
no plastic gloss`。

### 05　「写实 / realistic / detailed」会把画面拽向照片
这与手书目标完全相反，且比负向词更强。
**修法**：正向里不要出现 realistic / detailed / highly rendered；负向写 `no realistic photography`。

### 06　「柔和渐变 / soft gradient」是负向词里的陷阱词
模型容易把 negative 里的 `soft gradient` 读成「要柔」，结果平涂率掉到个位数。
**修法**：负向里改写反义正向词 `deliberately smooth gradient shading` + `no flat opaque color fills`
（这招在原神、少女漫画分支都验证过）。

### 07　叶子只给形状不给叶脉 → 直接画成绿色色块
**修法**：写 `one main vein and three pairs of side veins at about 45 degrees`，并写叶柄
`a short stem about one third of the leaf length`。

### 08　背景写在 negative 里无效
`no background` 不会得到干净的底色，模型照样给你一个场景。
**修法**：背景写成独立字段并写死色值 `background: flat solid #EFE7D8, no gradient, no vignette`。

### 09　「title block」会招来伪日文汉字
写 `a title block` 之后，模型会自己画一个方块，里面填上假汉字。
**修法**：改写为 `blank geometric shape with no letterforms, no characters, no writing`。

### 10　花束元素多时主体被淹没
F2 分型里主枝一多，模型会把所有花画成同样大。
**修法**：写 `the main stem is clearly the largest, background flowers are smaller and less saturated`。

### 11　茎不写弧度 → 铁丝直线，叶与花的连接点脱节
**修法**：写 `a gently curving stem with one visible node where the leaf attaches`。

### 12　三种媒材同时写会互相打架
`watercolor and gouache and colored pencil and pastel` = 画风四不像。
**修法**：一次只写两种媒材。参考板默认组合：`gouache and watercolor` / `gouache and colored pencil` /
`gouache and light ink`。

---

## 通用三条（本支线继承自已验证支线）

1. **负向词必须反写**：不要只写「不要 X」，要写「明确要 Y 的反面」。
2. **背景必须独立字段**：塞进 negative 无效。
3. **目标区间要按场景修正**：`coolsh`（冷暗部占比）随光源布置走，同一风格在明亮室内与背光屏下
   可以差一个数量级。跨场景比较数值前，先确认场景可比。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 千问计数容易出现「4+1 挤在一起」代替整齐 5 朵的情况。若朵数是硬指标，建议写位置枚举（例如一朵主花居中、左右各两朵错开），或把数量当氛围参考并靠人工挑图。
- 阴影建议写「仅落在花瓣内下侧」，防止模型把阴影画成飘到花瓣外或背景上的独立投影形状。
- 叶脉对数建议写具体数字（如每片主叶左右对称若干对侧脉），比泛写 detailed veins 更可控，同时允许手绘自然误差。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
