# 赛璐璐 → 二次元手书 · 转译对照

> 原画（赛璐璐）可以无限层，二次元手书不行。转译只改三件事：**结构 / 层数 / 帧率**。

---

## 1. 结构

把赛璐璐的「工艺语言」翻译成手书能执行的动作，而不是形容词堆砌。

| 赛璐璐做法 | 手书怎么做 |
|---|---|
| 阴影单独一层（固有色 → 阴影 → 高光） | 同样分三层，但阴影层允许手绘断线 |
| terminator 一笔画完 | 一笔画完，但手绘允许轻微抖动与断续 |
| 背景美术独立绘制 | 压成平色块 + 少量笔触纹理，密度降 30% |
| 摄影机决定透视 | 手绘时**先定 layout 再动笔**，否则透视会飘 |
| 修正批注（红笔） | 学它：找出「哪里不对」比多画更重要 |

**最该先学的两组素材**：

- **layout 稿**（构图/机位/人物站位）——手书最容易丢的就是这层；
- **correction 修正稿**（红笔批注）——直接告诉你「错在哪、怎么改」，性价比最高。

---

## 2. 层数

| 原画 | 转译后 |
|---|---|
| 不限层数 | 赛璐璐三层（固有色 + 阴影块 + 高光点） |
| 材质纹理层 | 压成纸纹一层，不保留笔触实体 |
| 高光 | 只保留受光面 1 条，高光宽 = 笔宽 × 1.4 |
| 渐变（天空/水面） | 保留，但只限 1–2 级 |
| 背景细节 | 压缩到原画的 70%，剪影优先 |

---

## 3. 帧率

| 动作类型 | 拍数 |
|---|---|
| 走位 / 呼吸 / 头发飘 | 二拍（2 帧一循环） |
| 口型 / 摆动 / 眨眼 | 三拍（3 帧一循环） |
| 冲击 / 爆发 | 定格 + 1 张变形 |
| EVA 式顿帧 | 定格 2 拍 + 冲击帧 |
| 千年纪式柔和运镜 | 4–6 拍缓动，缓动曲线要均匀 |

---

## 4. 转译后的指标预期

| 指标 | 原画（抽帧组） | 转译后 |
|---|---|---|
| 平涂率 | 0.077–0.253 | 上升到 **0.35–0.55**（压平笔触后） |
| 边缘密度 | 2.1–6.6 | 上升到 **8–20**（手绘线更碎） |
| 彩度中位 | 0.20–0.42 | 保持 **±15%** |
| 高光面积 | 0.4–26.7 | 保持 **±15%** |
| 暗部占比 | 0.07–0.53 | 保持 **±20%** |
| 色数（5bit） | 700–2817 | 压到 **200–900**（手绘主色更少） |

---

## 5. 转译提示词模板

**A 分型（千年紀 → 手书）**：

```
Japanese 2000s anime-style hand-drawn fan art, very thin pencil line art with slight wobble,
one clean shadow layer with a smooth arc terminator, shadow colour matched to the base colour,
fingernail-sized hard highlight dots, flat muted cream and dusty rose palette,
softly painted flat background, low detail, brighter than the figure,
visible paper grain, limited animation feel, 12fps
```

```
negative: no smooth vector line, no soft gradient, no airbrush, no bloom, no glossy 3d,
no heavy black outline, no photorealistic, no text
```

**B 分型（EVA → 手书）**：

```
1990s GAINAX anime-style hand-drawn fan art, hard-edged straight-line shadow blocks,
geometric terminator, shadow in deep muted maroon-brown never pure black,
desaturated grey palette with one muted maroon-brown accent, small hard highlight blocks,
dense structural linework background, slight line boil, broken lines allowed,
visible pencil-and-ink production texture, 12fps animation feel, 16mm grain
```

```
negative: no soft gradient, no bloom, no blue-violet shadow, no glossy 3d, no clean vector art,
no modern cgi, no photorealistic, no text
```

---

## 6. 补帧作业方法（用抽帧序列当答案）

参考板的**动作序列组**把每个镜头按等间隔抽成 8 帧并拼成横向条，
用途就是补中间帧：

1. 选一个动作序列条；
2. 看清 f0→f7 的运动轨迹（这是原动画师做的中间帧插值）；
3. 手书时先画 f0 与 f7 两个关键帧；
4. 按轨迹补 2–3 张中间帧——**不要重新摆姿势**，要插值；
5. 检查造型特征在 8 帧里是否一致。

**手书最常见的破绽就是中间帧缺失**：只画关键帧导致动作跳变。
这 664 帧就是现成的答案册。

素材说明：历史抽帧序列与参考板图片未随包附带，动作序列参考素材请自行准备。
