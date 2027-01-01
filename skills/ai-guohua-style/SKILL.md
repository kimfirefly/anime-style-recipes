---
name: ai-guohua-style
description: 用 AI 生成中国古典画风图像——文人画山水、工笔花鸟/人物、水墨写意、青绿山水、题跋钤印版式，以及"二次元×国画"手书标题。当用户提到国画/水墨/工笔/文人画/写意/青绿山水/皴法/宣纸/绢本/题跋/钤印/书法标题/手书/国潮插画，或要求 chinese ink painting、gongbi、literati painting、sumi-e、blue-green landscape 风格出图时使用。覆盖提示词模板、画幅与留白控制、题款印章处理、成品质检与返工对策。Do NOT use for 儿童绘本插画（改用 ai-picture-book-illustration）、像素画、3D 渲染、非中国古典题材或纯文字排版需求。
---

# AI 国画风格生成

## 何时用

生成带真笔墨味的中国画图像，或为"二次元手书"产出国风底图与书法标题。

**边界**：儿童绘本插画走 `ai-picture-book-illustration`；本技能不处理像素画、3D 渲染、非中国古典题材。

## 核心认知

通用模型对国画的默认理解是"灰度滤镜 + 描边"。要出真笔墨，必须显式写入三件套：

1. **笔墨质感词**——`ink wash`、`brush stroke texture`、`ink gradient from deep black to pale gray`、`rice paper texture with natural fibers`、`ink bleeding and diffusion effect`
2. **留白构图词**——`vast empty space`、`generous negative space`、`large empty area as part of the painting`、`asymmetrical composition`
3. **排除句**——`No saturated color, no modern objects, no text, no calligraphy, no signature, no seal stamp, no border, no frame`

> 若工具无独立负向词字段，把排除句放提示词**末尾**。这一句是"不出现印章题款边框"的唯一保障。
> 正向量词要惜字如金——堆"丰富""细致""茂密"必致画面填满，留白即失。

**关于 AI 能否写中文**：实测可以。指定「雲山墨客」四字→全对；不指定时模型自撰「清風明月本無價／近水遠山皆有情」也是通顺成语。外部教程常说"AI 出字必是乱码"，那是不带"必须写这几个字"指令时的表现。**用**：`Exactly N large characters reading top to bottom in ONE vertical column: <文字>`，字数压到 2–6 个大字。**不用**：把整段题跋交给模型。AI 印章是拟字而非规范篆法，一律换真素材。

## 流程

### 1. 定位产线（五选一，不可混写）

| 线 | 特征 | 画幅 |
|---|---|---|
| A 文人画山水 | 减笔、披麻皴、大留白、近乎无色 | 3:4 / 21:9 |
| B 工笔花鸟 | 双钩填彩、矿物色、绢本织纹、泥金 | 3:4 / 1:1 |
| C 水墨人物 | 写意笔法、**背影/侧影**（正脸必脏） | 3:4 |
| D 青绿山水 | 石青:石绿≈6:4、泥金勾线、云雾留白 | 16:9 / 21:9 |
| E 二次元×国画 | 赛璐璐人物 + 水墨背景 + 宣纸纹 | 3:4 / 9:16 |
| F 手书标题 | 竖排书法 + 篆印（可与 E 合成） | 3:4 / 9:16 |

线条体系只选一种。混写三种皴法是返工第一原因。

### 2. 取法

- 用户已有图库/参考图 → 直接用；若生图接口只收 URL，先用你自己的图床或上传工具把本地文件换成可访问 URL
- 需要新参考 → `image-gen-tool search_images` 按画种检索
- 每次只锁定 **3 幅锚点**，不要广撒网

### 3. 组装提示词

骨架：`[画风锁定词] + [媒介材质] + [笔墨质感词×5] + [构图留白词] + [主体元素] + [排除句]`

完整模板见 `references/prompt-library.md`（六套，均为实测通过版）。
风格 DNA（形制/笔墨/设色/纸绢/留白比/锚点）见 `references/style-bible.md`。

要点：
- 画风锁定词放**最前**（权重最高）：`Traditional Chinese literati ink landscape painting, Yuan-Ming dynasty style`
- 青绿线：`azurite blue` 写在 `malachite green` 前面，比例约 6:4
- 指定文字：`Exactly N large characters reading top to bottom in ONE vertical column: <文字>`
- 图生图：首句加 `in the same brushwork and paper tone as the reference image`，**并重新声明目标风格**（否则被参考图的设色牵着走）

### 4. 出片

```
image-gen-tool generate_image --args-file <file>.json
```
（`timeout: 600`；参数：`prompt`/`aspect_ratio`(1:1,16:9,9:16,4:3,3:4,21:9)/`resolution`(1K,2K,4K)/`input_urls`/`output_file`）

**批量提交**：

把请求整理成 `requests.json`（结构同 `references/prompt-pack.json`），用你本地可用的图像生成脚本或 API 客户端读取并批量提交、下载结果。本包只附文本规格，不附批量脚本。

即用提示词包：`references/prompt-pack.json`（七套模板，占位符 `{{SUBJECT}}` `{{TEXT}}` `{{N}}` 已就位）。

- 试片 1K 出 4–6 张 → 挑笔墨味最对的一张 → 定妆 2K 重出
- 该接口**没有 seed、没有 CFG/steps**：风格靠提示词锁，不靠 seed。换模型时再套 CFG 规则（水墨 4.5–5，青绿/工笔 7–8.5；步数 30–40；DPM++ 2M Karras）
- 取图：`image-gen-tool get_asset_url <node_id>` → curl 下载

### 5. 后期（必做）

| 步骤 | 参数 |
|---|---|
| 叠宣纸纹理 | 正片叠底，不透明度 15–25% |
| 降对比度 | 5–10% |
| 换印章 | 一律用真印章素材替换 AI 拟字印 |
| 校文字 | 逐字校对；正式稿优先手写或书法字体精修 |

### 6. 质检

五维评分（笔法准确/墨色层次/留白呼吸/设色克制/款印合规），**任一项 <4 即打回**。
细则、已知缺陷对策表、风险登记册见 `references/qa-checklist.md`。

## 输出契约

每次交付必须包含：

1. **成片图**（已做后期：纸纹、对比度、换印、校字）
2. **完整提示词原文**（可直接复跑）
3. **参数**（产线、画幅、分辨率、是否图生图及参考图）
4. **选片理由**（一句话，说明这张比同批好在哪）
5. **五维评分**（含扣分项说明）

缺任何一项视为未完成。

## 失败处理

| 现象 | 处置 |
|---|---|
| 像国画但"说不上不对劲" | 补齐五个笔墨质感词；删掉一切形容词只留结构 |
| 画面被填满 | 正向砍到只剩核心结构；加 `no busy background, no detailed` |
| 底部一条脏重墨 | 加 `no dark band at the bottom edge`；或后期裁底边 5% |
| 画幅有白边 | 加 `full bleed composition, edge-to-edge painting`；或后期裁切 |
| 人物脸脏 | 改背影／侧影／遮挡构图；或换产线 |
| 二次元人物太萌太日式 | 加 `classical Chinese facial features, willow eyebrows, restrained expression` |
| 飞白变成硬边叶子 | 改 `broken dry brush texture with paper showing through` |
| 文字错字 | 缩到 2–4 字大字重出；仍错则改为手写／书法字体 |
| 印章不成篆 | 直接换真印章素材，不要再抽卡 |
| 一幅出现两枚印 | 提示词写单数 `one small square vermilion seal stamp`；或后期只留一枚 |
| 顶部压头一团重墨云 | 加 `no heavy ink mass at the top edge`；挑片时排除 |
| 抠墨带进纸边暗带 | 先按列投影框定字符带，排除纸边阴影区，再抠 alpha |
| 二次元底图朱红与印章抢视觉 | 腰封改赭黄，朱红配额全留给印章 |
| 工具 500 码 `please retry the same request shortly` | 原样重试一次，不改提示词 |
| 工具调用失败 | 重试一次；再失败就如实报告错误码，不要静默改用别的路子 |

## 不要做的事

- 不要让 AI 同时生成插画和题款再指望后期分离——分两次出，合成可控
- 不要在提示词里写具体在世艺术家姓名（版权风险），写画种与朝代
- 不要用"汉字"造型的假符号充当书法
- 不要在没锁风格前开批量

## 参考文件

- `references/style-bible.md` — 五条产线风格圣经、馆藏锚点、工具参数
- `references/prompt-library.md` — 六套提示词模板、变体、排除句库、图生图用法
- `references/prompt-pack.json` — 即用提示词包，占位符替换后交给你自己的生图工具或批量脚本
- `references/qa-checklist.md` — 五维评分细则、缺陷对策、风险登记册、后期清单
- `references/reference-assets.md` — 用参考图板/图库做参考图与训练集的方法
