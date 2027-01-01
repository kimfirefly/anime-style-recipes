---
name: van-gogh-impressionist-illustration
description: >-
  用 AI 生成梵高风 / 印象派风格 / 二次元转译的插画、背景美术与平面稿，并把这两套视觉语法
  转译成二次元手书的可执行规格（笔触密度、彩度结构、冷暗部占比、承重轴角度、层数）。
  Use this skill when the user asks to 生成/画 梵高风、梵高向日葵、印象派、莫奈、雷诺阿、
  塞尚、秀拉点彩、imbpressionist oil painting、van Gogh style、starry night style、
  二次元手绘背景、anime painterly background、印象派色板、断色并置、厚涂 impasto 特写，
  或要为这些风格写提示词、风格圣经、配色与线稿参数、风格一致性检查、把油画风格落到动画。

  核心原则：**梵高 / 印象派 / 二次元必须拆成三支分别锁死，不能混写**。
  三支的区分靠本地像素实测指标（边缘密度 / 高彩区占比 / 亮部占比 / 冷暗部占比），
  不是靠形容词。详见 references/style-bible.md。
---

# 梵高 / 印象派 / 二次元转译 · AI 出片 Skill

## 0. 为什么这个 skill 存在

AI 出「梵高风」和「印象派风」的最常见失败不是画得像不像，而是**两个流派被画成同一张脸**：
柔焦渐变 + 黑灰阴影 + 一层"艺术感"滤镜。

根因是提示词只写了风格形容词，没有锁死可测的量。
本 skill 用**本地像素实测**的指标指纹区分三支，让提示词落到能复现的数字上。

---

## 1. 第一步永远是：声明分型

**任何一次出图前，先明确本次属于哪一支。** 三支混写是本画风最高频的失败模式。

| 支 | 名称 | 边缘密度 | 彩度 | 高彩区 | 高彩像素 | 暗部 | 亮部 | 色相熵 |
|---|---|---|---|---|---|---|---|---|
| **A** | 梵高·厚涂写实 | **48.6** | 44.3 | **50.1** | **29.6** | 5.3 | 12.7 | 0.64 |
| **B** | 印象派·断色写实 | 31.0 | **28.5** | **13.2** | **3.5** | **3.2** | 8.4 | 0.61 |
| **C** | 二次元·赛璐璐转译 | 33.2 | 39.2 | 38.8 | 22.7 | 6.2 | **25.3** | 0.66 |

### 三个判据（按重要性排序）

1. **A vs B 的真正分水岭是「高彩区占比」，不是彩度。**
   彩度 44.3 vs 28.5 只差 1.5 倍，容易混；高彩区 50.1 vs 13.2 差近 4 倍。
   → A 支写 `vivid saturated accents covering half the canvas`；B 支写 `low saturation haze, only sparse vivid accents`。

2. **C 支的亮部占比全场最高（25.3% vs A 支 12.7%）**，因为赛璐璐高光是**大块平涂**不是点状笔触。
   不要为了"更像梵高"去压亮部。

3. **三支色相熵几乎相同（0.61–0.66）**——"色彩丰富"不是区分点，
   **别把提示词预算浪费在形容色相丰富度上**，那对结果几乎没影响。

---

## 2. 四段式提示词结构

```
媒介 + 技法 + 审美 + 氛围 + 负向词
```

**少一段 AI 就补现代默认值。**
- 少「技法」→ 给平滑渐变（头号翻车原因）
- 少「负向词」→ 给黑灰阴影（印象派灵魂消失）

### 通用尾巴（所有支都加，不可省）

```
ink misregistration, paper grain, visible halftone dots
```

**图"太干净"是 AI 味的主因。** 这三个词能显著压掉塑料感。

### 数量与比例要写死

`sparse vivid colour accents` 不如 `vivid accents on 15 percent of the canvas` 稳。
`three identical` 比 `some` 稳。

---

## 3. 三支主干模板（完整版见 references/prompt-library.md）

### A 支 · 梵高

```
oil painting, thick impasto, visible parallel brushstrokes along a single -28 degree
load-bearing axis, saturated chrome yellow accents on at least half the canvas,
high chroma colour blocks scattered over muted earth underpainting,
deep blue-violet shadows instead of black, visible canvas weave through the paint
```
```
negative: no smooth gradient blending, no pure black shadow, no grey shadow,
no airbrush, no flat vector fill, no 3d render, no frame,
no stars, no national emblem, no smooth surface
```

### B 支 · 印象派

```
impressionist oil painting, broken colour, small separate unmixed brushstrokes,
low saturation haze covering most of the frame, only sparse vivid colour accents,
coloured shadows in blue and violet instead of black or grey,
outdoor natural light, visible canvas grain, everyday modern subject
```
```
negative: no smooth gradient blending, no airbrush, no photorealistic,
no 3d render, no stock photo look, no frame, no heavy black outline,
no saturated rainbow colours
```

### C 支 · 二次元转译

```
anime background painting, hand painted, cel shading with flat colour blocks,
one diagonal load-bearing axis at -28 degrees, cold blue-violet shadow blocks
instead of black, warm lit faces, one thin highlight band per surface,
12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no heavy line art, no black outline,
no soft airbrush, no smooth gradient, no pure black shadow, no grey shadow
```

---

## 4. 七阶段两闸口流程

```
① 概念定向 ──[闸口1]──▶ ② 出基准图 ──▶ ③ 锁三支
                                                    │
                                                    ▼
                         ⑥ 批量出图 ◀──⑤ 锁参数 ◀──④ 单变量测试
                              │
                          [闸口2]
                              ▼
                         ⑦ QA 评分 + 返工
```

**闸口 1**：确认分型（A/B/C）与主体清单。未过闸口不得开始出图。
**闸口 2**：QA 五维评分 < 4 分不进批量。单张不稳定度约 30%，不设闸口会批量产出三成废图。

---

## 5. QA 五维（任一维 < 3 直接返工，总分 < 4 不进批量）

| 维度 | 3 分线 | 5 分线 |
|---|---|---|
| ① 分型纯度 | 明显属于某一支 | 分型特征无可挑剔 |
| ② 笔触可读 | 边缘密度落在该支 ±20% | 落在区间内且笔向有主导 |
| ③ 暗部色彩 | 有彩色暗部 | 暗部色相明确且占比达标 |
| ④ 彩度结构 | 高彩区量级正确 | 量级正确且分布合理 |
| ⑤ 材质真实 | 有颗粒无破绽 | 手绘感明确 |

**⑤ 是硬门槛**：无论其它四维多高，材质一眼假就返工。

> ⚠️ **量化指标是必要条件，不是充分条件。**
> 实测混写对照组：起伏 76.6 / 边缘 52.0 / 高彩 51.2，**数值全部落在 A 支区间**，
> 但肉眼看是一张彩虹色旋涡假梵高。
> **①分型纯度 与 ⑤材质真实 必须靠眼睛**，`measure()` 挡不住"配色失控"。

量表与判例见 `references/qa-checklist.md`。

---

## 6. 二次元转译三件事

油画可以无限层，12fps 不行。转译只改三件事：

1. **方向** — 保留梵高的一条 −28° 承重轴，砍掉笔触本身，保留斜势色块
2. **层数** — 油彩三层 → 赛璐璐两层 + 1 条高光带（宽 = 笔宽 × 1.4），高光只落在受光面 1/3 处
3. **冷暗部** — 暗部一律蓝紫 HSL 220–260°，禁纯黑灰；冷暗部占比 5.8%（场景）到 46.8%（光束）

补色面积比固化为 **7:3**，第三色 < 5%。

详见 `references/anime-translation.md`。

---

## 7. 出图工具

```bash
# 必须包 requests 数组，不能传扁平 prompt
image-gen-tool generate_image --args-file <json>
```

每个 request 项：`prompt` / `aspect_ratio`（1:1 16:9 9:16 4:3 3:4 21:9）/ `resolution`（1K 2K 4K）/ `output_file`。
单批 ≤ 8 张。成功后用 `image-gen-tool get_asset_url <node_id>` 取短链再下载。

**图生图**（锁角色 / 锁风格）：把基准图作为 `input_urls` 传入。
图生图时**主体句统一以 `the same subject as in the reference image, same pose and same proportions` 开头**。

---

## 8. 踩过的坑（别再犯）

完整清单（25 条，含本轮 8 张样张的实测翻车记录）见 `references/pitfalls.md`。最高频的 8 条：

1. **三支混写** → 两不像的通用厚涂插画。必须一版一分支。
2. **比例词反向过冲** → 写 `half the canvas` 实测高彩 88.3%（目标 42–58）；
   写 `a quarter of the frame` 实测冷暗 38.8%（目标 2–6）。
   AI 把比例朝更极端读。→ 下调一档 + 加 `restrained, subdued, earthy` + 冷暗部改写**位置**。
3. **`haze` 被字面执行** → `grey blue haze` 实测把彩度压到 14.9%。
   删 haze，改 `soft low contrast palette`。
4. **冷暗部与亮部失衡** → 实测 C1 冷暗 54.1/亮部 3.7，C2 冷暗 2.2/亮部 47.9。
   加 `equal areas of warm lit surfaces and cool shadow blocks`。
5. **缺 `no smooth gradient blending`** → 全场最常见失败，印象派直接变塑料。
6. **缺 `no pure black shadow, no grey shadow`** → 彩色阴影消失，印象派降级。
7. **厚涂特写漏画布边** → 实测 A3 右侧露出木边。写 `full frame of paint edge to edge, no canvas edge`。
8. **正负向词自相矛盾**（正文写"硬边"却负向禁"硬边"）→ 约束互相抵消。

### 一条方法论

**边缘密度对构图高度敏感，不能当风格指标死用。** A 支静物实测 35.2，风景普遍 45–58。
→ 只做同构图类型的相对比较；跨构图时带宽放宽 ±30%。

**真正不受构图影响、可直接当风格指纹的是：高彩区占比、冷暗部占比、亮部占比。**

---

## 9. 实测样张

以下文件名与结论来自历史实跑记录（样张图片未随本包附带）：

```
A1-yellow-dominant.jpg   A 支 成功，标准梵高向日葵
A2-cold-night.jpg        A 支 v1 翻车版（过饱和）
A3-impasto-macro.jpg     A 支 笔脊完美，但露出画布边
B1-broken-colour.jpg     B 支 断色到位，整体按太灰
B2-pointillism.jpg       B 支 亮部过高、无暗部锚点
C1-anime-translation.jpg C 支 块面与斜势正确，整体太冷
C2-anime-garden.jpg      C 支 漂亮但冷暗部几乎没有
CTRL-mixed-branches.jpg  三支混写对照：数值全达标，肉眼是废图
```

`prompt-library.md` 里每条模板都标了对应哪张 v1 翻车点，改前先看标注。

---

## 10. 参考资料

- 外部参考板与原图包未随本仓库附带，参考样本请自行准备公版或已授权素材。
- 实测方法：按 `references/qa-checklist.md` 的指标定义编写脚本（如 `analyze.py`）统计并回测。

**所有数值均为本地像素实测，非文献引用。** 参考图版权归各博物馆与权利人所有，仅供学习临摹。
