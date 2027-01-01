# QA 五维验收清单 · 少女漫画

每张出片都要过这五维。**任一维不达标就退回改 prompt**，只改那一维对应的那一段。

---

## 快速判定表

| 维度 | 指标 | M1 彩页 | M2 黑白 | M3 手书 |
|---|---|---|---|---|
| Q1 结构 | edge | 45–70 | 40–55 | 15–35 |
| | 眼睛双高光 | 目视必查 | 目视必查 | 目视必查 |
| | 上睫毛最重 | 目视必查 | 目视必查 | 目视必查 |
| | 分格白缝 8–12px | 有分格时查 | 必查 | — |
| Q2 材质 | gray | ≤ 15（印刷扫描基线）/ **≤ 55（AI 出片含网点）** | ≥ 95 | 0–20 |
| | span | 150–190 | 170–215 | 120–170 |
| | lstd | ≤ 60 | ≤ 95 | ≤ 80 |
| | 网点 2–3 阶硬边 | 必查 | 必查 | 用排线替代 |
| Q3 色彩 | sat | 70–90 | ≤ 5 | 5–25 |
| | hueent | 0.5–0.7 | ≤ 0.3 | 0.4–0.65 |
| | coolsh | ≤ 8 | ≤ 2 | ≤ 5 |
| | blush | 12–20 | 0 | 3–12 |
| | 暗部色相 220–260° | 必查 | — | 必查 |
| Q4 情绪 | 特效符号密度 | 4–12 个/页 | 8–12 个/符号页 | 2–5 个 |
| | 符号是图形不是光效 | 必查 | 必查 | 必查 |
| Q5 手写 | paper | 2–8 | 45–70 | **35–70** |
| | hlblob | 1–3 px | 1–3 px | 1–3 px |
| | 有效色数 | 8–16 | 1–2 | ≤ 8 |
| | 补色比 7:3 | 必查 | — | 必查 |

**参考板基线（333 张真实图分组中位）**

| | gray | sat | hueent | blush | hlblob | coolsh | paper | span | edge | lstd |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 彩页 (n=157) | 7.0 | 81.3 | 0.60 | 15.5 | 2.0 | 2.7 | 3.8 | 167.1 | 59.6 | 42.3 |
| M2 黑白 (n=84) | 98.5 | 3.0 | 0.20 | 0.0 | 2.0 | 0.0 | 60.3 | 193.6 | 45.3 | 79.2 |
| M3 手书 (n=10) | 100.0 | 0.0 | 0.00 | 0.0 | 2.0 | 0.0 | 39.0 | 151.5 | 47.6 | 73.3 |

---

## 逐维退回规则

### Q1 结构不达标
- 眼睛是柔光团 → prompt 补 `exactly two catchlights (one large round highlight at the upper left of
  the iris, one small dot at the lower right)`。
- 睫毛不够重 → 补 `the eyelashes are the heaviest line in the drawing, 3-5px equivalent`。
- 格子太碎 / 超过 5 格 → 补 `at most five panels, clean white gutters of about 10 pixels`。
- edge 偏高（线太碎）→ 补 `simplified clean linework, fewer fine details`。

### Q2 材质不达标
- gray 偏高（漏色）→ M2 补 `strictly monochrome, absolutely no color tint`。
- gray 偏低（该黑不黑）→ M2 补 `pure black ink, strong contrast between line and paper`。
- span 过大（对比过硬 / 网点过重）→ 补 `light airy ink weight, no heavy black tone, keep at least
  40 percent of the page pure white`。
- lstd 过高（厚涂 / 糙墨）→ 补 `flat clean shapes, crisp edges, no painterly brushwork`。
- **screentone 完全没画出来** → 把 `visible halftone dot screentone in the shadow areas with only
  three dot densities` 提到 `[媒介+技法]` 段首，并换用**带网点的高清彩页**作参考图。

### Q3 色彩不达标
- sat 偏低（M1）→ 补 `clearly saturated flat colors` + `avoid muted desaturated palette`；
  并检查是不是参考图把模型拽向复古低彩。
- hueent 过高且 sat≈0（M2）→ 是灰阶抖动不是真彩，补 `no gray gradient shading, solid black on
  clean white`。
- coolsh 偏高 → 暗部写成 `cool violet #7B68A8 used ONLY inside shadow shapes, the base colors stay
  pure` + `do not tint the whole scene blue`。
- blush 偏高 → 腮红透明度降一档。

### Q4 情绪不达标
- 符号变成光效 → 补 `drawn as flat graphic symbols with hard edges, not as light effects`。
- 符号太少 → 明确数量 `five flower petals, three four-point sparkles, one heart`。
- 符号太密太俗 → 补 `keep the symbol count under twelve`。

### Q5 手写不达标
- paper > 75（画面近空）→ 主体占比写成 `fills about one third of the canvas`；
  把 `keep at least half of the canvas empty` 改成 `keep at least a third of the canvas empty`。
- hlblob > 10（柔镜面）→ 补 `small hard point highlights, each no bigger than a pinhead`。
- 有效色 > 8 → 补 `only six colors, no shading gradients`。
- 出现日文/伪字 → 补 `the only text is the English word MEMOIR, no other text, no Japanese characters`。
- 出现自造标题文案 → 同上，必须写死英文词 + `no other text`。

---

## 出片前后动作清单

**出片前**
1. 声明分型（M1 / M2 / M3），确认没混。
2. 挑 1–2 张**同分型**参考图；参考图 ≤ 2 张；prompt 末尾写 `do not reproduce any lettering from the
   references`。
3. prompt 四段式齐全，尾部有纸感句。
4. 高光写了数量 + 位置；暗部写了「只在阴影面」；背景独立成句。

**出片后**
5. 14 项指标实测，对比基线表。
6. 五维逐项判定，记录不达标项。
7. 只改不达标维度的对应 prompt 段；优先换参考图。
8. 复测同分型连续 3 张全过 → 定稿。

**交付**
9. 样张按 `<分型>-<主题>.jpg` 命名落到你本地的 `samples/shoujo-manga/` 目录。
10. 附对照组（现代反向 + 混写退化）证明指标可区分。
11. 附联系表 `_contact.png` 与回执 `receipt.json`。

---

## gray 指标口径修正（v2 实测）★

含网点的图，网点边缘是连续灰阶 + JPEG 压缩 → 大量近灰像素 → **gray 被抬高**。

- 印刷扫描原图（网点被印刷/扫描阈值化成纯黑纯白）：彩页基线 gray **7.0**，门槛 ≤ 15。
- AI 出片（网点是连续色调）：实测 **42.5 / 54.4**，门槛放宽到 ≤ 55。

**gray 不能跨「AI 出片」与「印刷扫描原图」直接比较。**
M1 的主判据改成「目视网点密度 + 饱和度」，gray 只做异常报警。

## 冷暗部面积约束（v2 实测）★

写 `cool violet #7B68A8 used ONLY inside shadow shapes` 仍会通体偏紫（实测 coolsh 13.3 vs 基线 2.7）。
必须加**面积约束**：

```
cool violet ... used ONLY inside the shadow shapes and covering no more than 15 percent of the image
```

这是既有分支「冷暗部写太重 → 通体蓝紫」老坑在本线的复现。
