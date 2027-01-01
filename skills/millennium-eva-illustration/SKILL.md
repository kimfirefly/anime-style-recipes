---
name: millennium-eva-illustration
description: >-
  用 AI 生成千禧年日漫（千年紀系：POPOTAN / シュガーシュガールーン / 紅）与 GAINAX EVA 风格的
  插画、角色立绘、背景美术与分镜，并把这两套赛璐璐视觉语法转译成二次元手书的可执行规格
  （细线/硬边直线阴影/小硬点高光/平涂色块/极端机位/暗部偏暖深褐紫）。
  Use this skill when the user asks to 生成/画 千禧年日漫、千年紀、millennium works anime、
  POPOTAN、ぽぽたん、シュガーシュガールーン、紅、KURENAI、EVA、新世紀エヴァンゲリオン、
  Evangelion、GAINAX、Gunbuster、FLCL、まほろまほろ、玲音、Serial Experiments Lain、
  彼氏彼女の事情、Perfect Blue、寒蝉，或要为这些风格写提示词、风格圣经、配色、
  赛璐璐规格与质检表，或要把千禧年日漫 / EVA 迁到二次元手书。
  本 skill 的参数全部来自 307 张原画 + 664 帧动作序列的本地像素实测，不是文献引用。
---

# 千年紀 / EVA 出片（千禧年日漫 + GAINAX 反赛璐璐）

## 这个 skill 解决什么

AI 对 "EVA 风格" 的默认理解是**蓝紫赛璐璐 + 科幻机甲 + 废墟**——
这是二次元的通感印象，不是实测结果。EVA 真正的手书学习价值在**反赛璐璐**：
硬边直线阴影、极端仰角、低彩度、大块高光、平色块主导。

而"千禧年日漫"（千年紀系）是**反方向**：柔、亮、细线、小高光、暖背景、淡表情。

本 skill 把两套拆成四支分型，让提示词能精确命中：

| 分型 | 画面 | 核心抓手 |
|---|---|---|
| **A 千年紀** | 2000 年代初 TV 动画 | 轻 · 柔 · 细线 · 小高光 · 暖底 |
| **B EVA** | 1995 TV 版到新剧场版 | 狠 · 硬 · 直线阴影 · 极端机位 · 暗部偏暖 |
| **C GAINAX 前史** | Gunbuster / Nadia / FLCL / まほろまほろ | 野 · 狂 · 自由线条 · 高对比色块 |
| **D 同期经典** | 彼氏彼女の事情 / Lain / Perfect Blue / 寒蝉 | 双色温 / 脏紫绿 / 肤色高光 / 饱和不脏 |

## 最重要的三条（违反了基本就白出）

1. **EVA 的暗部是偏暖的深褐紫，不是蓝紫**。
   实测：EVA 抽帧组暗部 B−R ≈ **−0.063**（偏暖），千年紀 POPOTAN 是 **+0.009**（偏冷）。
   必写：`shadow in deep muted maroon-brown, never pure black`。
   写 `blue-violet shadow` 做出的东西**不像 EVA**——这是最常见的误读。

2. **EVA 靠平色块与大块高光取胜，不靠饱和色**。
   实测彩度：EVA **0.168**（静态组）/~0.38（抽帧组），千年紀 **0.310–0.374**，Gunbuster **0.377**。
   实测色数：EVA 抽帧组 **1122**，POPOTAN **2817**。
   即：**EVA 的色板是灰阶（纸白 45% + 各级灰 40%），千年紀 是暖色满色板**。
   想要"那个冷峻的 EVA"，要**压彩度 + 加大平色块**，而不是加蓝。

3. **两套分型不能混写在一句提示词里**。
   把「千禧年日漫的柔」和「EVA 的硬」一起写，模型会退化成
   「软阴影 + 高饱和 + 现代插画」——两头不靠。
   **只能选一支**；要混合就分两张做后期合成。

## 提示词五段式（少一段就被默认值补上）

```
① 媒介 + 年代锚点   1990s GAINAX TV anime cel / 2002-era millennium TV anime cel
② 造型骨架          脸型 / 发型 / 服装剪影 / 比例（见 style-bible）
③ 构图与机位        极端仰角 / 人物占比 / 留白（EVA 与千年紀相反）
④ 工艺与色板        阴影形状 / 高光 / 平涂率 / 暗部色相 / 渐变禁区
⑤ 负向 + 纸感尾巴   negatives + film grain tail
```

**背景写成独立字段**：`background: flat painted industrial gray with dense structural linework`
（塞进 negative 无效，模型会照做）。

## 快速工作流

```
① 选分型（A/B/C/D 四选一）
② 从 style-bible 抄该型的造型骨架 + 实测色板
③ 装配五段式提示词（照 prompt-library 模板）
④ ◆ 闸口1：出片前审词（分型选了吗？暗部色相写对了吗？背景独立字段吗？）
⑤ 批量出片（单批 ≤ 8，2K）
⑥ 实测体检（11 项像素指标 vs 分型基线，见 qa-checklist）
⑦ ◆ 闸口2：人眼过 QA 表（数值只报警，不判定）
⑧ 一次只改一个变量，返工记 v1→v2→v3
```

## 出片工具

以下命令仅为通用占位示例，请把 `image-gen-tool` 换成你自己的图像生成工具或 API 客户端：

```bash
image-gen-tool generate_image --args-file req.json
# req.json = {"requests":[{"prompt":"...","aspect_ratio":"16:9","resolution":"2K","output_file":"x.jpg"}]}
# 成功后：用你自己的工具查询产物下载 URL 并 curl 下载到本地
```

## 交付前的硬性自检

- [ ] 分型只有一支（没混写柔与硬）
- [ ] 暗部色相写对了（B 型=深褐紫 / A 型=同色相降明度）
- [ ] 阴影是**独立一层**，不是固有色加深
- [ ] B 型阴影 terminator 是直线/折线，A 型是平滑弧线
- [ ] 高光是小硬点/硬块，不是柔光晕
- [ ] 背景亮度高于角色（人没和背景贴死）
- [ ] 没有大面积柔渐变（除天空/水面）
- [ ] 没有伪文字（招牌/标题块）

## 参考资料

| 文件 | 内容 |
|---|---|
| `references/style-bible.md` | 四分型造型骨架、13 组实测色板、分型基线指标 |
| `references/prompt-library.md` | 4 套完整模板 + 负向词库 + 分型选择表 |
| `references/qa-checklist.md` | QA 评分表 + 11 项指标定义 + 分型阈值参考线 |
| `references/pitfalls.md` | 踩过的坑（风格误读 + 素材采集实战） |
| `references/anime-translation.md` | 赛璐璐 → 二次元手书转译表 |

配套外部规划书、参考板与动作序列素材未随包附带，参考样本请自行准备。
