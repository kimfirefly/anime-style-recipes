# 抽象表现主义 · 常见坑位清单

> 每条坑的格式：**症状 → 修法 → 判据**。判据是肉眼可验的。

## 头号坑

**AI 会给「抽象渐变背景」——必须有可指认的**动作痕迹**（滴、甩、刮）**

## 全量坑位

| 症状 | 修法 | 判据 |
|---|---|---|
| 抽象渐变背景 | 必须有可指认的动作痕迹 drip / splash | 像壁纸 |
| 颜色太干净 | 写 muddy mixed colour field | 颜色很漂亮但不抽象表现 |
| 出现隐约形体 | 写 no recognizable subject | 能看出是个人 |

## 通用坑（跨画派）

| 症状 | 修法 |
|---|---|
| 图太干净、塑料感 | 加 ink misregistration, paper grain, visible halftone dots |
| 出现渐变 | 补 negative: no smooth gradient blending |
| 阴影发黑发灰 | 补 no pure black shadow, no grey shadow，改用蓝紫暗部 |
| 主体太居中 | 改 off-centre composition, subject at left third |
| 缩略图看不清 | 主色块面积不足，平涂率需达 20.4% 附近 |

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- B1 变体后缀里的 single figure 与主干的 no recognizable subject 语义冲突：使用 B1 时需二选一——要纯抽象就删掉人物句，要人物意象就改成半抽象笔触人形表述，不要两句同时保留。
- 油画变体注意通用尾巴里的 halftone dots（印刷网点）：它会让画面混入版画或丝网印刷质感，画油画路线时建议去掉该尾巴或换成布面油彩肌理描述。
- 滴洒与飞溅动作词宜写具体方向和密度范围，避免满屏均匀噪点。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
