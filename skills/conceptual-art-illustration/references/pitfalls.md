# 观念艺术 · 常见坑位清单

> 每条坑的格式：**症状 → 修法 → 判据**。判据是肉眼可验的。

## 头号坑

**AI 会给「静物写生」——必须让文字占画面显著面积**

## 全量坑位

| 症状 | 修法 | 判据 |
|---|---|---|
| 静物写生 | 让 typed text panel 占画面显著面积 | 只有物件 |
| AI 给巴洛克细节 | 写 no decorative flourish | 过度装饰 |
| 色调太暖 | 写 muted desaturated palette + flat even lighting | 像静物摄影 |

## 通用坑（跨画派）

| 症状 | 修法 |
|---|---|
| 图太干净、塑料感 | 加 ink misregistration, paper grain, visible halftone dots |
| 出现渐变 | 补 negative: no smooth gradient blending |
| 阴影发黑发灰 | 补 no pure black shadow, no grey shadow，改用蓝紫暗部 |
| 主体太居中 | 改 off-centre composition, subject at left third |
| 缩略图看不清 | 主色块面积不足，平涂率需达 24.1% 附近 |

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- typed text panel 不指定具体文字内容时，千问容易生成大片伪拉丁字母或伪汉字乱码。建议要么把 3~5 个词的短句用引号写死，要么写成纯空白文字板留待后期排字。
- B1 里的 single figure 会挤占主干 ordinary object 的主体槽位，让日常物件退到背景；走物件路线时建议删掉 single figure 或明确物件居中占主要面积。
- 即便写死短句，模型也可能出现错字；重要展签文字建议留白后期排版。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
