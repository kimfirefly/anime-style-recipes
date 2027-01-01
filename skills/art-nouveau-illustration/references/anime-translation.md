# 新艺术派 · 二次元转译对照

> 油画可以无限层，12fps 不行。转译只改三件事：**结构 / 层数 / 帧率**。

## 1. 结构

保留一条鞭状曲线作承重轴，砍掉写实体积，用平面剪影 + 少量金线

## 2. 层数

| 原画 | 转译后 |
|---|---|
| 不限层数 | 赛璐璐两层（暗部块 + 亮部块）+ 1 条高光带 |
| 材质纹理层 | 压成纸纹/网点一层，不保留笔触实体 |
| 高光 | 只保留受光面 1 条，高光宽 = 笔宽 × 1.4 |

## 3. 帧率

| 动作类型 | 拍数 |
|---|---|
| 走位 / 呼吸 / 头发飘 | 二拍（2 帧一循环） |
| 口型 / 摆动 / 眨眼 | 三拍（3 帧一循环） |
| 冲击 / 爆发 | 定格 + 1 张变形 |

## 4. 转译后的指标预期

| 指标 | 原画实测 | 转译后 |
|---|---|---|
| 边缘密度 | 17.6% | 20–35%（压平笔触后） |
| 彩度覆盖 | 96.5% | 保持 ±15% |
| 高彩区占比 | 45.2% | 保持 ±15% |
| 平涂率 | 13.0% | 上升到 35–55% |
| 色相熵 | 1.622 | 保持 ±0.2 |

## 5. 转译提示词

```
anime background painting, hand painted, one flowing whiplash curve as the load-bearing axis, decorative gold line ornament following the silhouette, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, warm lit faces, one thin highlight band per surface, 12fps animation feel, visible paper grain
```

```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush, no heavy black outline
```