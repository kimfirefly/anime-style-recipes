---
name: halloween-illustration
description: 用 AI 生成万圣节（Halloween / 杰克灯 / 幽灵 / 骷髅 / 亡灵节 / 恐怖装饰）风格的插画、角色立绘、场景背景、装饰纹样与二次元手书转译稿，并把「剪影优先 / 阴影一块 / 暖橙压冷紫 / 高光小硬点」这套万圣节视觉语法翻译成二次元手书能落笔的可执行规格（剪影检验法、单光源硬边、6 色配色卡、暗部色相窗、装饰边框画法、可爱化比例法）。当用户提到 万圣节、Halloween、杰克灯、南瓜灯、jack-o-lantern、幽灵、骷髅、蝙蝠、女巫、亡灵节、calavera、samhain、dia de los muertos、papel picado、恐怖插画、 spooky、cute spooky、万圣节海报、万圣节装饰、手书万圣节、halloween 画风 时使用。
---

# 万圣节 × 二次元手书

## 这个技能解决什么问题

万圣节题材的视觉语言可以拆成三条可独立复用的线：

1. **剪影线** —— 先切黑块，负形过关再补细节。所有恐怖题材的通用底层。
2. **光影线** —— 单光源、硬边、阴影是「一块」不是「一层」。万圣节的夜景与烛光天然逼出硬边。
3. **配色线** —— 墨黑 + 南瓜橙 + 冷紫暗部，三色就够，7:3 面积比。

把这三条转译到二次元手书，就是这个技能的全部内容。**不要把「恐怖」直接写成形容词**——`scary`, `spooky`, `eerie` 会被模型读成「降低饱和 + 加雾 + 加暗」这种通用恐怖滤镜，画出来是烂片。恐怖要落在**结构**上：剪影、缺口、棱、空洞。

## 三支分型（一次只选一支）

| 支 | 名称 | 画什么 | 核心句 |
|---|---|---|---|
| **H1** | 手书平涂 | 封面 / 内页 / 静物 / 纹样 / 贴纸 | `hand-painted gouache and ink on warm off-white paper, flat opaque color fills` |
| **H2** | 赛璐璐角色 | 角色立绘 / 吉祥物 / 贴纸角色 | `cel-shaded anime illustration, crisp hard-edged shadow, thin even outline` |
| **H3** | 民俗纹样 | 亡灵节 / 剪纸 / 花纹 / 边框 | `flat gouache inspired by Mexican papel picado, intricate hand-drawn border motifs` |

三支混写必退化：H1 的平涂会被 H3 的花纹吃掉，H2 的硬边会被 H1 的纸面柔掉。

**不要做「现代插画」分支**——如果用户想的是写实/游戏立绘，直接用现代渲染提示词，别往这个技能里塞。

## 四段式提示词骨架

```
媒介 + 技法：<media + technique>
审美 + 年代锚点：<aesthetic + decade anchor>
氛围：<mood, 写成具体场景>
硬性要求：<counts, positions, palette hex, background field>
纸感三件套：paper texture, visible halftone dots, ink misregistration
负向：<specific negatives>
```

**硬性要求必须包含 `background:` 独立字段**：`background: flat solid #F5EFE3, no gradient, no vignette`。塞进 negative 段落无效，模型会自己补一个渐变天。

**负向词必须具体**。`no horror` 无效（模型不知道你指什么），要写 `no blood, no gore, no realistic skeleton, no photorealism, no 3d render, no smooth gradient shading`。

**如果要一张现代对照组**，负向词要**反写**：
```
deliberately smooth gradient shading, soft airbrush, glossy subsurface rendering
no flat opaque color fills, large soft specular highlights, cinematic bloom
no flat cel shading, no hard shadow boundary, no crisp highlight dots, no paper texture
```

## 三条不可违反的硬规则

1. **高光写形状，不写面积。** 要「小硬点」就写 `small hard highlight dots`，不要写 `subtle highlight`。模型对「面积」的描述没有分辨力，对「形状边界」有。
2. **阴影是「一块」。** 写 `one flat shadow block`，并且必须加 `the shadow is painted INSIDE the same silhouette`——否则模型会把阴影画成主体旁边一块独立形状。
3. **标题与文字一律留白。** 写 `a blank empty rectangular cartouche, plain colored shapes only, no writing, no letterforms, no characters`。`no readable text` 挡不住伪日文汉字。

## 常用配色（6 色卡）

| 名称 | Hex | 用途 |
|---|---|---|
| 纸白 | `#F5EFE3` | 底 / 留白 |
| 南瓜橙 | `#E07B39` | 主色 / 主光 |
| 冷紫暗部 | `#7B68A8` | 阴影 / 夜 |
| 幕布红 | `#A63A3A` | 强调 / 危险 |
| 南瓜绿 | `#6E8B4A` | 次强调 / 毒 / 顶梗 |
| 墨黑 | `#2A2426` | 线 / 剪影 / 底 |

面积比 **7 : 3**（主色区 70%，补色 30%），第三色 < 5%。
暗部色相窗 **190–300°**，禁纯黑与中性灰。

## 手书转译规格

- **剪影检验**：把图缩到 32px 宽还认得出，才算过关。缩到 32px 是本技能最重要的自检。
- **高光**：小硬点，≤ 脸宽 1/12。白色主体上的白色高光点不可见——必须落在有色面上，或给高光加一圈深色描边。
- **阴影**：2 阶起步，3 阶上限；冷紫 190–300°。
- **线**：只勾轮廓，宽 ≈ 高光直径 × 1.2。
- **背景**：砍半。空旷留白不是缺陷，是手书面的一部分。
- **可爱化**：恐怖元素（幽灵 / 骷髅 / 蝙蝠 / 稻草人）转可爱靠比例而不是靠五官：头身 1:7 → 1:2.5，身体转圆角，眼睛用两点。
- **纸感三件套**：`paper texture` + `visible halftone dots` + `ink misregistration`（或 `visible brush strokes`）。

## 指标怎么读（本技能自带的本地像素实测口径）

256×256 采样，四边裁 9% 去画框，15 项：灰度占比、平均彩度、亮度标准差、边缘密度、灰阶跨度、暗部连通块占比、色相熵、冷暗部占比、暗部占比、暖亮部占比、高光团块中位面积、高光硬边占比、平涂率、局部反差密度、橙红像素占比。

**本分支特有的坑**：
- `hledge`（高光硬边）**跨底色不可比**——深底赛璐璐 37–77、浅底平涂手书 2–8、极简剪影 100。判别必须同底色内比。
- `flat` **区分不了赛璐璐与现代渲染**。真正的判据是 **`flat` 高 + `edge` 低**：平涂手书面 flat 77–96 且 edge 3–20；现代渲染 edge 28.6、复杂场景 43。
- `coolsh` 是**光源属性不是风格属性**。夜景样张 45–76 属正常，浅底手书 0.2–1.6 也属正常。

指标是**异常报警器，不是合格判定器**。n≥3 才能归因，单张对照无法区分种子噪声和提示词改动。

## 流程

1. 定支（H1 / H2 / H3）—— 混写必退化。
2. 写四段式提示词，末尾加纸感三件套 + 具体负向。
3. 出片 → 本地像素实测 → 对照组必须跑一张验证负向词生效。
4. 肉眼过一遍剪影（缩到 32px）与阴影块位置，指标只看异常。
5. 不合格按 `references/pitfalls.md` 逐条修提示词重跑；v1/v2 各留档做对照。

## 参考文件

- `references/style-bible.md` —— 风格圣经：三支分型的完整参数、配色、比例、光位
- `references/prompt-library.md` —— 提示词库：6 套可直接用的完整提示词 + 反向对照
- `references/qa-checklist.md` —— QA 五维评分表 + 指标口径
- `references/pitfalls.md` —— 踩坑清单（本轮实跑得出）
- `references/handletter-translation.md` —— 二次元手书转译规格（形状、阶调、配色、边框）
