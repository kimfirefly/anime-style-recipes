# 波普艺术 · 常见坑位清单

> 每条坑的格式：**症状 → 修法 → 判据**。判据是肉眼可验的。

## 头号坑

**AI 会给「复古海报」——必须指定具体通俗符号（罐头/商标/明星脸）**

## 全量坑位

| 症状 | 修法 | 判据 |
|---|---|---|
| 复古海报 | 指定具体通俗符号 | 符号不明确 |
| 线太细 | 写 bold black keyline | 线消失 |
| 网印感丢失 | 写 visible halftone dots and misregistered print edges | 太干净 |

## 通用坑（跨画派）

| 症状 | 修法 |
|---|---|
| 图太干净、塑料感 | 加 ink misregistration, paper grain, visible halftone dots |
| 出现渐变 | 补 negative: no smooth gradient blending |
| 阴影发黑发灰 | 补 no pure black shadow, no grey shadow，改用蓝紫暗部 |
| 主体太居中 | 改 off-centre composition, subject at left third |
| 缩略图看不清 | 主色块面积不足，平涂率需达 13.9% 附近 |

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- B1 里「重复网格」与「左三分之一单人风景/单人构图」混写时，画面容易在满版网格与偏置单人之间割裂。建议按目标二选一写透：走波普重复就走满规则网格并写明每格小差异，走偏置主体就撤掉满版重复网格。
- 色数限定要与通用负向保持一致：正向若限定四到六种商业色，负向里不要再保留鼓励丰富过渡的词，把限定的色板直接点名更稳。
- 网点大小和套印错位幅度写明程度，防止粗网点吞掉人物脸部五官。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
