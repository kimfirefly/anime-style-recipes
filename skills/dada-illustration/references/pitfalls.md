# 达达主义 · 常见坑位清单

> 每条坑的格式：**症状 → 修法 → 判据**。判据是肉眼可验的。

## 头号坑

**AI 会给「有点凌乱的插画」——达达要的是**故意不讲究**，不是失误**

## 全量坑位

| 症状 | 修法 | 判据 |
|---|---|---|
| 凌乱≠无意义 | 要具体写 found object + one scrawl | AI 给混乱插画 |
| AI 自动补齐构图 | 写 deliberately careless arrangement | 变得工整 |
| 彩色被当成画上去的 | 写 photograph + scrawl 混合媒介 | 像普通插画 |

## 通用坑（跨画派）

| 症状 | 修法 |
|---|---|
| 图太干净、塑料感 | 加 ink misregistration, paper grain, visible halftone dots |
| 出现渐变 | 补 negative: no smooth gradient blending |
| 阴影发黑发灰 | 补 no pure black shadow, no grey shadow，改用蓝紫暗部 |
| 主体太居中 | 改 off-centre composition, subject at left third |
| 缩略图看不清 | 主色块面积不足，平涂率需达 27.5% 附近 |

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 需要真照片剪贴质感时，避免在负向里禁止 photorealistic：这会削弱剪贴照片本身的实物照片质感。负向应针对「整幅变成单张写实照片」或平滑油画感，而不是禁掉照片碎片质感。
- 正向建议写具体的剪切块白边、撕报纸的参差纤维边、粗黑马克笔涂鸦线条与周围现场留白比例，让异质拼贴落在可见细节上。
- 旧报纸碎片容易带不可读假字，如果不需要任何文字信号可额外加不可读墨迹色块的排除说明。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
