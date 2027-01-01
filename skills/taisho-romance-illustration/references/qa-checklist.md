# QA 验收表 · 大正浪漫

> 数值只报警，不判定。**判定靠人眼**。基线来自 80 张公有领域原作实测。

---

## 1. 出片前审词闸口（不出片就能拦掉大部分废图）

- [ ] 分型只有一支（T1/T2/T3 没混写）
- [ ] 正文有 pale brown thin soft line
- [ ] 正文有 broken contour
- [ ] 正文有 no heavy black outline
- [ ] 正文有 warm cream paper left unpainted 或 large areas of bare paper
- [ ] 正文有 watercolour wash（**不是 flat colour fill**）
- [ ] 正文有 shading as one darker tone of the same hue
- [ ] 颜色写的是四色封顶，靛蓝朱红写成点缀
- [ ] 负向里有 no thick black outline / no cel shading
- [ ] 负向里有 no airbrush / no bloom / no 3D render
- [ ] 有 no text, no letters（标题字后期自己排）

## 2. 人眼 QA 表

| # | 检查项 | 判定方式 | 不过怎么办 |
|---|---|---|---|
| 1 | 是不是粗黑描边 | 沿角色外轮廓看线宽与色 | 加 pale brown thin soft line 重出 |
| 2 | 线断没断 | 找衣褶末端、手腕处 | 加 broken contour |
| 3 | 纸底在不在 | 大面积是否读得出暖白 | 加 bare paper / paper left unpainted |
| 4 | 是水彩还是赛璐璐 | 色块内是否有细微浓淡 | 加 watercolour wash，去掉 flat colour |
| 5 | 有没有灰色阴影 | 阴影是不是同色加深 | 加 one darker tone of the same hue |
| 6 | 有没有投影 | 找角色脚下落影 | 加 no cast shadow |
| 7 | 眼睛是不是太大太圆 | 虹膜是否占眼宽 70-80% | 调 large round eyes 权重 |
| 8 | 眉是不是太重 | 眉是否几乎看不见 | 改 barely visible fine brows |
| 9 | 唇是不是唯一高饱和红 | 全图找饱和红 | 把红收回到嘴唇 |
| 10 | 头发是不是一整块 | 有没有多余发丝细节 | 改 flat silhouette mass |
| 11 | 饱和是不是过高 | sat_med vs 基线 0.227 | 压 low saturation |
| 12 | 边缘是不是太密 | 边缘密度 vs 基线 7.091 | 减细节，只留轮廓/褶皱/发际 |
| 13 | 纸底是不是偏低 | 纸底 vs 基线 0.277 | 加 bare paper |
| 14 | 有没有现代动漫脸 | 脸是否圆润、下巴是否收 | 加 small pointed chin / 收脸型 |
| 15 | 有没有伪文字 | 全图找字形 | 加 no text 重出 |
| 16 | 是不是厚涂 | 是否有笔触堆叠 | 加 printed rather than digital |

## 3. 指标偏离时的调参方向

| 症状 | 实测表现 | 改法 |
|---|---|---|
| **太艳** | sat_med > 0.30 | 加 desaturated palette，删饱和色词 |
| **太灰** | sat_med < 0.12 | 检查是不是把素描当目标，加固有色词 |
| **线太粗** | 边缘密度远超 7.091 | 加 thin / fine，去掉 outline 词 |
| **纸底没了** | 纸底 < 0.15 | 加 warm cream paper left unpainted |
| **像赛璐璐** | 平涂率高、渐变多 | 加 watercolour wash，去掉 flat |
| **像现代动漫** | 有粗黑描边 | 加 pale brown thin soft line |
| **像泛昭和滤镜** | 泛黄 + 描边 + 毛笔字堆砌 | 删符号，写工艺不写氛围 |
| **红铺满** | vermilion_ratio 远超 0.031 | 把红收回到嘴唇一点 |
| **脸太圆** | 下巴不收 | 加 small pointed chin |
