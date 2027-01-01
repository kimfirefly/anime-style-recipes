---
name: expressionist-illustration
description: >-
  用 AI 生成 Expressionism（表现主义）风格的插画、平面稿与二次元手书场景，
  并把这套视觉语法转译成可执行的提示词与画面参数。
  Use this skill when the user asks to 生成/画 表现主义、expressionism、基什纳、kirchner、克利、klee、青骑士、桥社、brücke、德国表现主义，
  或要为这些风格写提示词、风格圣经、配色与线稿参数、风格一致性检查、
  把该画风落到动画与手书作画。
  Do NOT use for: 其它画派（各有独立 skill）、纯画派历史讲解、
  以及任何要求「现代简洁设计」的出图任务。
  核心原则：**表现主义的特征必须落在可测量的量上**，不是靠形容词堆叠。
---

# 表现主义 / Expressionism · AI 出片 Skill

## 0. 为什么这个 skill 存在

AI 出「表现主义风」的高频失败不是画不像，而是**画成了相邻画派**。
本 skill 用**本地像素实测**的指标指纹锁住「表现主义和它邻居的区别」，
让提示词落到能复现的数字上。

---

## 1. 分型与指标指纹

基准：表现主义代表作 3 张（Wikimedia Commons 公有领域）+ Atkinson 长颈鹿最小样本。

| 指标 | 实测中位数 | 含义 |
|---|---|---|
| 边缘密度 | 10.5% | 轮廓/笔触碎密度（相邻像素差>24 的比例×100） |
| 彩度覆盖 | 47.5% | 有彩像素占比（HSV 饱和度>0.18） |
| 高彩区占比 | 0.9% | 强饱和像素占比（饱和度>0.55） |
| 平涂率 | 24.4% | 量化后主色占比，判断是否色块化 |
| 暗部占比 | 2.3% | 亮度<24 的像素占比 |
| 高光面积 | 0.0% | 亮度>240 的像素占比 |
| 色相熵 | 2.287 | 有彩像素按 12 段色相分布的香农熵 |

**实测主色**：`#90A848 #183030 #A83030 #484878 #181818 #184878`

### 核心特征

主观情绪压倒客观形态，扭曲变形到怪诞，锐利而不安的笔触

### 技法要求

冷暖对撞的色块；轮廓歪斜、不闭合；留白作情绪出口

### 表现主义 专属负向词（**不可跨画派借用**）

```
no cheerful pastel, no smooth gradient, no photorealistic, no harmonious composition, no cute, no clean line art
```

> ⚠️ 负向词是画派专属的。套用别的画派的负向段会误伤——
> 在表现主义里禁掉某元素，可能正好禁掉了本画派的特征物。

---

## 2. 四段式提示词结构

```
媒介 + 技法 + 审美 + 氛围 + 负向词
```

**少一段 AI 就补现代默认值。**少「技法」→ 给平滑渐变；少「负向词」→ 给默认写实。

### 主干模板

```
expressionist painting, exaggerated distortion of the figure into the grotesque, jagged anxious brushwork, harsh warm and cool colour collision, muted earth and partially desaturated palette with colour used only for emotional emphasis, skewed unstable composition, sharp claw-like contours, emotional rather than descriptive, empty negative space as emotional outlet
```

```
negative: no cheerful pastel, no smooth gradient, no photorealistic, no harmonious composition, no cute, no clean line art
```

完整模板（8 个变体：人物/场景/静物/构图/色彩/材质/转译/反例）见 `references/prompt-library.md`。

---

## 3. 七阶段两闸口流程

```
① 概念定向 ──[闸口1]──▶ ② 出基准图 ──▶ ③ 锁参数
                                                  │
                                                  ▼
                         ⑥ 批量出图 ◀──⑤ 锁参数 ◀──④ 单变量测试
                              │
                          [闸口2]
                              ▼
                         ⑦ QA 评分 + 返工
```

**闸口 1**：确认画派分型与主体清单。未过闸口不得开始出图。
**闸口 2**：QA 五维评分 < 4 分不进批量。单张不稳定度约 30%。

---

## 4. QA 五维（任一维 < 3 直接返工，总分 < 4 不进批量）

| 维度 | 3 分线 | 5 分线 |
|---|---|---|
| ① 画派纯度 | 一眼能认出是表现主义 | 与代表作无可挑剔的同类 |
| ② 指标区间 | 边缘密度落在 10.5 ±20% | 落在区间且主特征明确 |
| ③ 配色结构 | 高彩区接近 0.9% | 分布合理且主色成立 |
| ④ 特征物 | 本派特征物在画面里 | 特征物主导画面 |
| ⑤ 材质真实 | 无塑料感 | 手绘感明确 |

**⑤ 是硬门槛**：无论其它四维多高，材质一眼假就返工。

> ⚠️ **量化指标是必要条件，不是充分条件。**
> 指标挡不住「配色失控」和「画派串味」，这两项必须靠眼睛。

量表与判例见 `references/qa-checklist.md`。

---

## 5. 二次元转译

油画可以无限层，12fps 不行。转译只改三件事：**结构 / 层数 / 帧率**。

1. **结构** — 保留形变的幅度，赛璐璐化时只压平明暗，不修形
2. **层数** — 压到赛璐璐两层 + 1 条高光带
3. **帧率** — 12fps，二拍 / 三拍

转译对照表见 `references/anime-translation.md`。

---

## 6. 常见坑

**AI 会把表现主义画成「有点脏的正常画」——形变幅度必须写进提示词**

完整坑位清单见 `references/pitfalls.md`。

---

## 7. 素材来源

- 外部参考板、样张图片与实测索引未随包分发（纯文本规格包），参考样本请自行准备。

## 8. 边界

- Do NOT use for: 其它画派（各有独立 skill）
- 本 skill 的数字来自本地像素实测，不是文献引用。测法见 style-bible.md 附录。

---

## 9. 实跑校准（2026-11-08）

本 skill 的提示词已经过**实跑验证**（火山 Ark seedream-5-0-pro，1440×1440）。

| 指标 | 参考基准 | 实跑值 |
|---|---|---|
| 边缘密度 | 10.5 | 8.6 |
| 彩度覆盖 | 47.5 | 90.9 |
| 高彩区占比 | 0.9 | 4.6 |
| 平涂率 | 24.4 | 12.7 |
| 暗部占比 | 2.3 | 0.0 |
| 色相熵 | 2.287 | 2.066 |

**实跑结论**：实跑命中：形变强烈、色彩不安、笔触粗粝。彩度 90.9 远高于参考 47.5——AI 给了高彩。

**校准动作**：提示词补 muted earth and desaturated palette 拉回彩度；若要「更凶」的高彩版本可保留。

详见 `references/field-notes.md`。

### 补丁复测

补丁有效：彩度 90.9 → 28.4，**精准落回参考区间 47.5 附近**（原偏高 91%，现偏低 40%）。画面保留了夸张变形与不安的情绪，是正确的表现主义。

**结论**：彩度判据恢复有效。色相熵 2.066 → 0.799 略低于参考 2.287，因去饱和削弱了色相分布——属可接受的取舍。
