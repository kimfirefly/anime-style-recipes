---
name: christmas-illustration
description: 用 AI 生成圣诞节元素风格的插画、背景美术、角色立绘、贺卡与手书封面，并把这套「红绿对位 + 硬边分层 + 光晕三件套」的圣诞视觉语法转译成二次元手书的可执行规格（分层参数、硬边高光尺寸、局部暖边界、红绿补色比、纸面三件套、手书标题结构）。Use this skill when the user asks to 生成/画 圣诞节、圣诞树、圣诞贺卡、圣诞插画、Christmas card、Christmas illustration、xmas、winter holiday、圣诞手书、圣诞水彩、圣诞毛笔标题、圣诞赛璐璐、chirstmas cel、holiday greeting card，或要为圣诞场景写提示词/做二次元手书转译稿时使用。Triggers on 圣诞, 圣诞节, Christmas, Xmas, 圣诞树, 圣诞贺卡, 冬日节日, holiday card, 节日插画, 手写贺卡, 毛笔圣诞.
---

# 圣诞元素 · 二次元手书画风

本 skill 是「二次元手书」学习线的**第八条支线**。前七条（苏联 / 绘本 / Y2K / 梵高 / 赛璐璐·攻壳·CityPop / 木偶戏 / 原神 / 少女漫画）已各自成册，本支线补齐**圣诞元素**这一块。

核心判断只有一句：**圣诞元素本身不难，难在「元素一多就退化成现代插画」**。所以本 skill 的重点不是「画得像圣诞」，而是「用硬边分层把圣诞元素钉死在赛璐璐语法里」。

## 分型（三支，只能选一支）

| 型号 | 名称 | 骨架 | 适用 |
|---|---|---|---|
| **C1** | 赛璐璐圣诞主视觉 | 分层硬边 + 小硬点高光 + 光晕三件套 | 树/礼物/角色/夜景 |
| **C2** | 手书贺卡封面 | 纸面 + 毛笔标题 + 印章 + 少元素 | 贺卡/贺图/节气卡 |
| **C3** | 复古印刷贺卡 | 限色套印 + 粗描线 + 平涂 + 半调 | 复古/印刷/60–80s |

**混写必退化**：C1 写「手绘笔触 + 渐变光晕」会退化成现代插画；C2 写「赛璐璐硬边 + 高光点」会退化成游戏 UI；C3 写「纸纹 + 笔触」会退化成 C2。
实测（见 `references/qa-checklist.md`）：正向组 flat 中位 80.8% / edge 4.6%，现代对照组 flat 57.5% / edge 11.6% —— flat 高且 edge 低才是赛璐璐。

## 铁律（12 条）

1. **分层即体积**：任何立体物（树、球、礼物、蜡烛、驯鹿）切成 2–3 块**硬边**色面。没有例外。
2. **高光是小硬点**，不是亮斑。球上 ≤ 球径 1/8；脸上 ≤ 脸宽 1/12。必须写数量和位置。
3. **光晕三件套**：外晕大圆低透明 → 内晕小圆中透明 → 实心核心点。**绝不 radial-gradient**。
4. **局部暖不是全局暖**：冷蓝底 + 暖黄点。光只照亮光源邻近，全局暖黄滤镜是错的。
5. **红绿对位**：绿多红少（70:30），金点睛 < 8%。同面积会打架。
6. **暗部冷紫** `#4A3F63` 混入固有色，**不混纯黑**，不丢固有色。
7. **背景写独立字段** `background: flat solid #xxx, no gradient, no vignette` —— 塞进 negative 无效，写「in an empty room」会被主体覆盖。
8. **纸感三件套**：`paper texture` + `visible brush strokes` + `warm off-white paper`，放提示词尾部。
9. **负向词要反写**：要硬边就写 `no smooth gradient`；对照组要柔就写 `deliberately smooth gradient shading` + `no flat opaque color fills`。
10. **元素数量上限**：圣诞元素天生爱堆砌，必须写 `no more than four decorative elements`。
11. **雪景天空必须硬边平涂**（或 2–3 条硬边色带），绝不用渐变。
12. **树不对称**：`slightly asymmetric, uneven tier spacing`，否则一眼假。

## 四段式提示词结构

```
媒介与技法：cel-shaded anime illustration, flat opaque color fills, hard-edged shadows, no gradient shading.
审美与年代锚点：mid-2000s Japanese game key visual, crisp cel animation craft.
氛围：cozy Christmas Eve night, deep blue-violet shadows, warm window light.
硬性要求：<数量 + 位置 + 形状，越具体越好>
负向：no smooth gradient, no soft glow bloom, no photorealistic rendering, ...
纸感三件套：paper texture, visible brush strokes, warm off-white paper.
background: flat solid #xxxxxx, no gradient, no vignette.
```

完整可抄的 5 套提示词见 `references/prompt-library.md`。

## 手书转译规格（可落笔）

- **树**：3 层三角，层高比约 2 : 1.7 : 1.4，层间距不等，底边微弧。
- **球**：正圆 + 1 条硬边弧分两阶 + 1 个高光小硬点（径 1/8）。
- **缎带**：两个花瓣各切一刀露出背光折面 + 中心小结 + 两条 S 形垂尾；受光 2 条、背光 2 条。
- **烛焰**：外焰（低透明）→ 内焰 → 白芯三层，左右不对称。
- **雪花**：六角多边形实心白，**不是**六臂星线。
- **雪景四层**：天空（最亮最灰）→ 远山 → 中景 → 前景雪堆（最暗最蓝）。
- **手书标题**：藏锋起 / 中锋行 / 回锋收；飞白只在收笔前 1/4；印章压角。
- **配色卡**：深红 `#A32020` / 圣诞绿 `#2E5D46` / 暖白 `#F5EAD8` / 金 `#C9A227` / 冷紫 `#4A3F63` / 墨 `#241C1C`。

## 工作流程（7 阶段 2 闸口）

1. **定分型** → 闸口 1：写不写清楚「只选一支」？混写即退。
2. **列元素**（≤4 个）→ 写死数量。
3. **写提示词**（四段式 + 纸感三件套 + 背景独立字段）。
4. **出图** → 闸口 2：跑像素实测，对照 `qa-checklist.md` 的区间。
5. **返修**（只改失败的那一项，别整张重写）。
6. **成组交付**（同组同构图，便于横向比）。
7. **归档**（记录实测值当下一轮基线）。

## 质检

用 `references/qa-checklist.md` 的 15 项指标跑本地像素实测。三个最灵的判别项：

- **flat（平涂率）**：赛璐璐应显著高于现代插画。
- **edge（边缘密度）**：赛璐璐应显著低于现代插画。
- **hledge（高光边缘硬度）**：赛璐璐接近满值（硬边高光）。

**注意**：`coolsh` 是**光源属性**不是风格属性，跨场景不可比 —— 这条已在七条支线里复现过五次，圣诞夜景尤其明显。

## 目录

- `references/style-bible.md` —— 风格圣经：元素几何、可落笔参数、色板、实测基线
- `references/prompt-library.md` —— 5 套完整提示词 + 反向对照 + 参数变体
- `references/qa-checklist.md` —— 15 项指标定义、合格区间、排查树
- `references/pitfalls.md` —— 抓图/出片踩坑与修法

## 配套资源

- 外部参考板、原图包与规划书未随本包附带。参考样本请自行准备，本包提供完整的色板、分层参数与提示词模板。
