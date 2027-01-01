# 荒诞主义 · 常见坑位清单

> 每条坑的格式：**症状 → 修法 → 判据**。判据是肉眼可验的。

## 头号坑

**AI 会把荒诞做成恐怖或超现实——荒诞要的是**秩序照常但内容空转**，不是「画得怪」**

## 全量坑位

| 症状 | 修法 | 判据 |
|---|---|---|
| 画成了恐怖片 | 写具体的不合时宜动作，禁 `no horror` 之外还要禁怪物/崩坏 | 画面有威胁姿态或崩坏身体 |
| 画成了超现实 | 写 `muted low saturation palette` + `no melting forms` + `no surreal dream logic` | 出现融化变形或物件错置 |
| 画成了「有点怪的普通插画」 | 写具体的荒诞动作，不写「荒诞」二字 | 说不清哪里不合时宜 |
| AI 自动补齐构图 | 写 `deliberate empty composition` + `subject occupies less than a quarter of the frame` | 主体变大、留白消失 |
| 颜色被彻底填满 | 写 `flat colours that are not fully filled` + `some areas left unpainted` | 平涂率 > 40% |
| 饱和度冲高 | 写 `muted low saturation palette` + 负向 `vivid high saturation colors` | 高彩区 > 20% |
| 暗部压成死黑 | 写 `no pure black shadow`，改冷蓝灰暗部 | 暗部占比 > 10% |

## 通用坑（跨画派）

| 症状 | 修法 |
|---|---|
| 图太干净、塑料感 | 加 `visible pencil construction lines, some areas left unpainted, slight registration offset` |
| 出现渐变 | 补 negative: `no smooth gradient blending` |
| 阴影发黑发灰 | 补 `no pure black shadow`，改用冷蓝灰暗部 |
| 主体太居中 | 改 `subject small in frame`，加 `generous empty space` |
| 缩略图看不清 | 平涂率需落在 13.9 附近，且高彩区不能太低 |

## 本画派专属的三个陷阱

1. **别抄超现实的负向段**。超现实的 `no cartoon exaggeration` 会直接误伤——
   荒诞恰恰需要夸张的身体与姿态。
2. **别抄达达的负向段**。达达的 `no harmonious composition` 在荒诞里也该禁，
   但达达的 `no consistent style` 会误伤——荒诞的画面需要「看似正常的一致性」。
3. **别拿静态原画当参考的色**。参考板里的工序图彩度只有 0.7%，
   照它写提示词会得到一张素描。色与调看抽帧组。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 只写抽象的 no reason / 荒诞概念词时，千问容易画成普通忧郁坐姿人物，缺少荒诞错位感。
- 建议把「日常装束 + 错位场合 + 认真做一件无意义小事」的具体动作写进正向提示词：写明谁穿着什么日常衣服、在哪里、专注地做什么不寻常的小动作。
- 保持低饱和色板与大面积留白约束不变，避免为了追求怪诞而加入恐怖或血腥元素导致画风跑偏。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
