---
name: taisho-romance-illustration
description: >-
  用 AI 生成大正浪漫（竹久夢二 / 大正美人画 / 童画 / 大正装饰版式）风格的插画、角色立绘、
  标题卡与二次元手书转译稿，并把这套「大眼淡眉小红唇 + 淡褐软线断线 + 纸底大留白 +
  画上手写标题字」的视觉语法翻译成可执行的提示词与画面参数（眼型比例、线色线重、
  纸底占比、四色封顶、标题字位）。
  Use this skill when the user asks to 生成/画 大正浪漫、大正ロマン、Taisho romance、
  竹久夢二、Yumeji、竹久夢二画、梦二、少女画、大正美人画、抒情美人画、大正童画、
  大正海报、大正装饰版式、手写标题卡、大正手写字体、昭和初期插画、Taisho era illustration、
  或要为这些风格写提示词、风格圣经、配色与线稿参数、风格一致性检查、
  或要把大正浪漫迁到二次元手书。
  本 skill 的参数全部来自 80 张公有领域原作的本地像素实测，不是文献引用。
---

# 大正浪漫 出片

## 这个 skill 解决什么

「大正浪漫」对模型来说基本等于「泛昭和泛浮世绘」——泛黄滤镜 + 描边 + 毛笔字 + 灯笼。
出图看着怀旧，其实不是大正。

大正浪漫是**四层工艺叠出来的合成物**：

    造型层（大眼·细眉·小唇）→ 笔法层（淡褐软线·允许断线）
        → 材质层（纸底留白·水彩平涂）→ 版式层（画上手写标题）

四层缺一层就塌：缺造型是浮世绘美人，缺笔法是现代插画，缺材质是赛璐璐，
缺版式是普通立绘——**而「手书」这个题目真正的落点在版式层**。

## 最重要的三条（违反了基本就白出）

1. **必须写 pale brown thin soft line, broken contour, no heavy black outline。**
   实测边缘密度只有 **7.091**，是浮世绘写楽（24.4）的四分之一。模型默认给粗黑描边，
   一给描边就变成现代动漫。**断线才是大正**，闭合的轮廓线是赛璐璐。
2. **必须写 warm cream paper left unpainted, large areas of bare paper。**
   实测暖纸底占比 **0.277**——这是本风格最强的量化特征。
   模型天生爱把画面填满，不显式写它就会变成「泛昭和插画」。
3. **必须写 watercolour wash, soft bled edges, shading as one darker tone of the same hue。**
   实测平涂率只有 **0.093**、5bit 色数 **1058.625**——它**不是赛璐璐平涂**，是水彩叠色。
   写 flat colour / cel shading 会直接跑偏。阴影要写「同色加深一阶」，不要写灰色阴影。

## 三支分型（一次只能选一支，混写必退化）

| 分型 | 名称 | 交付物 | 一句话判据 |
|---|---|---|---|
| **T1** | 夢二式美人画 | 角色立绘 / 手账页 / 封面 | 「纸上印的昭和初年插画」，不是屏幕上的现代插画 |
| **T2** | 童画 · 几何稚拙 | Q 版 / 吉祥物 / 贴纸 | 「圆头圆脑，五官只有两笔」 |
| **T3** | 大正装饰版式 | 标题卡 / 边框 / 海报 | 「字是画出来的一部分，不是排上去的」 |

## 实测基线（80 张公有领域原作）

| 指标 | 梦二组实测 | 含义 |
|---|---|---|
| sat 中位 | **0.228** | 低饱和整体 + 少量高饱和点缀 |
| val 中位 | **0.743** | 整体明亮，靠纸白撑 |
| 暖纸底 | **0.314** | **第一判据**：纸底不填 |
| 边缘密度 | **6.682** | 线极少、极松。搬到动画还能再减半 |
| 平涂率 | **0.091** | 不是赛璐璐，是水彩叠色 |
| 5bit 色数 | **1018.723** | 色彩层丰富，别追求少色 |
| 靛蓝 | **0.013** | 冷部点缀，不是主色 |
| 朱红 | **0.025** | 点睛用色，永远只落在嘴唇等一两处 |
| 墨线 | **0.078** | 极暗像素占比 |

**对照组**：月岡芳年边缘密度 18.467 / 纸底 0.064 —— 明治末的线密影重；
山河秀峰纸底 0.169，介于两者之间。**判定时先看纸底和边缘密度这两个数。**

## 工作流

1. **定分型** —— T1 / T2 / T3，别混写。
2. **读 references/style-bible.md** —— 造型骨架 + 各画师专属特征。
3. **读 references/prompt-library.md** —— 挑分型的提示词模板，直接改。
4. **出片** —— 负向词**整段复制**，别删。
5. **过 references/qa-checklist.md** —— 先过审词闸口，再过人眼 QA 表。
6. **出片不对** —— 看 references/pitfalls.md 按症状反查。

## 提示词骨架（最短可用版 · T1）

```
Taisho era Japanese illustration, watercolour on cream paper,
pale brown thin soft line with broken contour, no heavy black outline,
large round eyes, barely visible fine brows, tiny round vermilion lips, soft peach blush,
hair as a single flat silhouette mass,
warm cream paper left unpainted, large areas of bare paper,
indigo blue, ochre yellow, vermilion red and dark green only,
shading as one darker tone of the same hue, no grey shadow,
pattern motifs drawn with thin same-tone lines instead of shading,
hand-drawn still, printed rather than digital

no thick black outline, no cel shading, no glossy highlight, no airbrush gradient,
no bloom, no 3D render, no plastic skin, no photographic background,
no cluttered background, no text, no watermark
```

## 标题字专项（大正的招牌，模型几乎做不对）

大正插画的标题字是**画上去的**：汉字用毛笔感行书，英文用大写手绘字，常带手绘外框。

**实测结论（2026-11-27，与旧结论相反）**：模型**能**画出手写感的汉字标题。
关键是措辞要写死「形状」而不是「内容」——

    a hand-brushed japanese title in large uneven brush-written kanji characters
    inside a rough open rectangle drawn in a single unsteady stroke

这样出的标题**是真汉字**（语义是模型编的，但字形与手写感对），
**可以后期把字替换成正确文案**，省掉整块排版工。
需要文案完全准确时，仍建议正文写 no text, no letters，标题留空后期自己排。

## 为二次元服务（交付形态）

目标不是做旧，是**把大正的美抽出来给二次元用**。三条硬规矩：

1. **不做旧**：不要茶渍、不要 foxing 斑点、不要泛黄脏色。
   纸底只要 clean fresh cream paper with a soft warm ivory tone and fine fibre texture，
   负向写 no stains, no foxing spots, no dirty tones。
2. **线条要干净**：dry brush pale brown line, thin, clean and graceful ——
   梦二的美靠**线条与留白**，不靠脏。
3. **交付形态分三层**（手书管线要能直接用）：
   - 干净底立绘：plain background, no title, no petals —— 抠图用
   - 带版式成品：题字/花瓣/留白 —— 直接当插画用
   - 标题字单独一层：PNG 带 alpha，后期排文案

抠图方法：用你本地的图像工具或抠图库（如 rembg / OpenCV）做纸底去除。
也可按“从四边洪水填充抠掉纸底 → 腐蚀+羽化 → 输出带 alpha 的 PNG”流程自行实现。

**但抠图版要单独出一张纯白底图，不要从纸底成品上抠**（见 pitfalls 21）。

## 参考

- 本包仅含文本风格规格，不附竹久梦二等原作的图片、参考板或样张（请自行从公版渠道准备并确认授权）。
- 像素实测指标口径见 `references/qa-checklist.md`。