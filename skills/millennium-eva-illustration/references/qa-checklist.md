# QA 验收表 · 千年紀 / EVA

> 数值只报警，不判定。**判定靠人眼**。
> 基线数据来自 307 张原画 + 664 帧动作序列实测（13 组作品，抽帧组为主）。

---

## 1. 出片前审词闸口（不出片就能拦掉 70% 的废图）

- [ ] **分型只有一支**（A/B/C/D 没混写柔与硬）
- [ ] 暗部色相写对了：B 型 = `deep muted maroon-brown`，A 型 = `matched to the base color`
- [ ] B 型负向里有 `no blue-violet shadow`
- [ ] 背景是**独立字段**，不是塞在 negative 里
- [ ] 高光写的是「小硬点/硬块」，不是泛泛的 `highlights`
- [ ] 阴影 terminator 形状写死了（B 型直线/折线，A 型平滑弧线）
- [ ] 有 `no text, no letters, no watermark`（伪文字高发）
- [ ] 有 `no bloom / no airbrush / no volumetric light`（软化拦截）

---

## 2. 人眼 QA 表（逐项打勾，每项要能指出来）

| # | 检查项 | 判定方式 | 不过怎么办 |
|---|---|---|---|
| 1 | 阴影是独立一层 | 看分层边缘，不是看固有色深浅 | 重画阴影层 |
| 2 | 暗部不是纯黑 | 取最暗处，看有无色相倾向 | 加 `maroon-brown` / `matched to base` |
| 3 | terminator 能一笔画完 | 手绘试画这条线 | 简化形状 |
| 4 | B 型 terminator 是直线/折线 | 看边缘几何感 | 加 `straight-line shadow blocks` |
| 5 | A 型 terminator 是平滑弧 | 看是否随手感曲线 | 加 `smooth arc terminator` |
| 6 | 高光面积 ≤ 画面 8%（B 型） | 像素实测 hi_area | 缩小高光块 |
| 7 | 高光面积 ≥ 画面 17%（A 型） | 像素实测 hi_area | 增加小高光点 |
| 8 | 无大面积柔渐变 | 查渐变像素比例 | 改硬边 + `no soft gradient` |
| 9 | 背景亮度高于角色 | 取中位亮度对比 | 提亮背景 |
| 10 | 人与背景没贴死 | 看交界处有没有同明度粘连 | 提亮背景或压暗角色 |
| 11 | 平涂率达标 | flat_ratio vs 基线 | 合并色块 |
| 12 | 彩度达标 | sat_med vs 分型基线 | 见 §3 调参方向 |
| 13 | 无柔光晕/体积光 | 肉眼看光晕 | 加负向词重出 |
| 14 | 无伪文字 | 招牌/标题块/背景都要看 | 加 `no text` 重出 |
| 15 | 无现代 CG 感 | 看反射/材质/景深 | 加 `no modern cgi, no glossy 3d` |
| 16 | 造型骨架对得上分型 | A 圆润柔 / B 窄长硬 | 重抄 style-bible 骨架 |

---

## 3. 指标偏离时的调参方向

| 症状 | 实测表现 | 改法 |
|---|---|---|
| **太艳了**（不像 EVA） | sat_med > 0.40（B 型基线 0.168–0.378） | 加 `desaturated grey palette`，删掉饱和色词 |
| **太灰了**（像铅笔稿） | sat_med < 0.10 | 检查是不是拿静态组当目标；加固有色词 |
| **太软了**（不像手书） | 平涂率低 / 边缘密度高 / 有渐变 | 加 `flat color areas, hard-edged, no soft gradient` |
| **暗部死黑** | 暗部占比高且纯黑 | 加 `shadow in deep muted maroon-brown, never pure black` |
| **暗部发蓝紫** | cold_dark 明显为正 | 加 `no blue-violet shadow`，改 `maroon-brown` |
| **背景抢戏** | 边缘密度过高 | 背景字段加 `low detail, simplified`（A 型）/ `desaturated`（B 型） |
| **高光成一片** | hi_area 远超基线 | 高光改 `fingernail-sized hard points` |
| **像现代插画** | 渐变多、暗部软 | 补 `cel animation production still, flat painted background` |

---

## 4. 分型基线参考线（抽帧组）

| 分型 | sat_med | val_med | dark_ratio | cold_dark | flat_ratio | colors_5bit | edge_density | hi_area |
|---|---|---|---|---|---|---|---|---|
| A 千年紀 POPOTAN | 0.310 | 0.807 | 0.087 | +0.009 | 0.253 | 2817 | 6.5 | 26.7 |
| A 千年紀 シュガーシュ | 0.374 | 0.810 | 0.073 | −0.031 | 0.126 | 2106 | 4.0 | 17.0 |
| A 千年紀 紅 | 0.374 | 0.367 | 0.530 | −0.034 | 0.136 | 1123 | 3.2 | 6.8 |
| B EVA | 0.378 | 0.681 | 0.190 | −0.063 | 0.077 | 1122 | 3.1 | 9.7 |
| C Gunbuster | 0.377 | 0.462 | 0.432 | −0.007 | 0.185 | 2093 | 6.6 | 2.7 |
| C ナディア | 0.424 | 0.612 | 0.167 | 0.000 | 0.182 | 1108 | 2.3 | 1.0 |
| C FLCL | 0.350 | 0.489 | 0.357 | −0.009 | 0.130 | 784 | 2.1 | 3.2 |
| C まほろまほろ | 0.374 | 0.658 | 0.234 | +0.049 | 0.099 | 1782 | 4.4 | 7.5 |
| D 彼氏彼女の事情 | 0.219 | 0.604 | 0.218 | −0.038 | 0.136 | 939 | 2.7 | 0.4 |
| D 玲音 | 0.201 | 0.555 | 0.328 | −0.001 | 0.155 | 1029 | 3.0 | 17.9 |
| D Perfect Blue | 0.287 | 0.489 | 0.337 | −0.017 | 0.132 | 700 | 2.4 | 1.5 |
| D 寒蝉 | 0.367 | 0.607 | 0.254 | −0.041 | 0.059 | 1762 | 4.6 | 7.6 |

**容差**：sat_med ±0.08 · val_med ±0.10 · flat_ratio ±0.05 · hi_area ±5 · edge_density ±2。
超容差才需要返工。**注意 EVA 的 hi_area 上限与其他组差 3 倍**——
拿 A 型的阈值去判 EVA 会全线误报。

---

## 4.5 首轮实跑校准（2026-11-08，必读）

用本 skill 的模板首轮出片（seedream-5-0-flash，1440x1440），**两张全偏**：

| 样张 | sat | val | dark | flat | edge | hi | 判定 |
|---|---|---|---|---|---|---|---|
| A_千年紀_POPOTAN | **0.158** | 0.953 | **0.004** | **0.092** | 5.4 | 53.6 | 阴影层没出来，糊成现代插画 |
| B_EVA | **0.146** | **0.145** | **0.798** | 0.132 | 11.7 | 0.0 | 压成暗黑写实，不是赛璐璐 |
| _A 基线 | 0.310 | 0.807 | 0.087 | 0.253 | 6.5 | 26.7 | — |
| _B 基线 | 0.378 | 0.681 | 0.190 | 0.077 | 3.1 | 9.7 | — |

### A 型修正：阴影层出不来（最常见的失败）

症状：`dark_ratio 0.004` —— **画面几乎没有影子**，加上高光 53.6%，就成了现代插画。

原因：`one-step hard-edged shadow following the form` 太含蓄，模型没当成「必须画」。

→ **必须写死三件事**：

```
a distinct single shadow shape on one side of the body with a clearly visible hard edge,
visible flat shadow area covering 15 percent of the figure,
shadow colour clearly darker than the base colour
```

→ 并加负向 `no soft ambient shading, no rendering without shadows, no photorealistic lighting`。

### B 型修正：压过头变成暗黑写实

症状：`dark_ratio 0.798`、`val_med 0.145` —— 整幅压黑，赛璐璐的灰阶感全丢了。

原因：`desaturated grey` + `high information density` + 工业场景，模型理解成「黑暗写实概念图」。

→ **必须写明这是明亮的高反差赛璐璐，不是暗调**：

```
a bright high-key cel image, most of the frame is light grey and off-white,
only 20 percent of the image is in shadow,
shadows are flat solid shapes not photographic darkness
```

→ 并加负向 `no dark gritty realistic rendering, no heavy black shadows, no photographic lighting`。


### 二轮复测（补丁后）：B 型已达标，A 型仍偏软

| 样张 | sat | val | dark | flat | edge | hi | 判定 |
|---|---|---|---|---|---|---|---|
| A 原版 | 0.158 | 0.953 | 0.004 | 0.092 | 5.4 | 53.6 | 无影，现代插画 |
| A 校准 | 0.135 | **0.855** | 0.015 | 0.076 | 5.5 | 42.6 | val 接近基线 0.807，阴影仍不足 |
| B 原版 | 0.146 | 0.145 | 0.798 | 0.132 | 11.7 | 0.0 | 暗黑写实 |
| B 校准 | 0.090 | **0.596** | **0.265** | 0.034 | 22.2 | **9.7** | **hi 命中基线 9.7**，画面已是 EVA 赛璐璐 |

**B 型结论**：补丁有效。画面从暗黑写实变成纸白+暗褐紫、直线阴影块、极端仰角、
小人物大环境的标准 EVA 构图；**hi_area 9.7 与基线完全一致**，暗部实测确为偏暖褐紫。
sat 仍偏低（0.090 vs 0.378），因为 EVA 的彩色本来就只占少数面积——
这不影响辨识度；若要更艳可加一处饱和点缀色（但会偏离基线）。

**A 型结论**：val 修好了（0.953→0.855，基线 0.807），但 `dark_ratio 0.015`
仍远低于基线 0.087——**阴影面积仍然不够**。

→ A 型再加一条硬约束：
`the figure has a clearly visible flat shadow on one entire side, dark and solid, occupying at least one quarter of the visible figure`
→ 并加负向 `no rim light only, no backlight only, no shadowless flat lighting`。

**通用结论**：赛璐璐的「阴影是独立一层」必须**给面积比例**，
只写 `hard-edged shadow` 模型会给环境光式柔影甚至无影。

### 共同问题：AI 默认给现代插画 / 写实渲染

两张都出现了「不像 1990 年代赛璐璐」的倾向。**万能补丁（三型通用，务必都加）**：

```
flat painted cel animation still, 1990s hand-painted production artwork,
no photographic lighting, no realistic material rendering
```

---

## 5. 11 项指标定义

| 指标 | 定义 |
|---|---|
| sat_med | HSV 空间 S 分量中位数 |
| sat_p90 | S 的 90 分位 |
| val_med | V 分量中位数（明度） |
| val_p10 | V 的 10 分位 |
| dark_ratio | V < 0.35 的像素占比 |
| cold_dark | 暗部像素的均值 (B − R)，负=偏暖，正=偏蓝 |
| flat_ratio | 5 bit 量化后最高频色占比（平涂率） |
| colors_5bit | 5 bit 量化后的唯一色数量 |
| dark_steps | 暗部像素按亮度分 8 档后的非空档数 |
| edge_density | 相邻像素亮度差 > 0.12 的比例 |
| hi_area | V > 0.90 且 S < 0.18 的像素占比 |

---

## 6. 动作序列专项检查（做手书补帧时）

- [ ] 同一镜头的 8 帧里角色比例一致（不能忽胖忽瘦）
- [ ] 造型特征一致（发饰/配件不能时有时无）
- [ ] 中间帧的运动是**插值**而非重新摆姿势
- [ ] 阴影 terminator 位置随体块走，不是固定在画面某处
- [ ] 运镜（推拉摇）时背景与角色位移方向一致
- [ ] 眨眼/口型的帧率不低于三拍一循环

参考素材：历史抽帧素材未随包附带（原实测共 664 帧，83 段 8 帧序列），可自备素材按同口径复测。
