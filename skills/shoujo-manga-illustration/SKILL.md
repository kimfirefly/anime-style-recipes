---
name: shoujo-manga-illustration
description: >-
  用 AI 生成少女漫画（shōjo manga / 少女漫画）风格的插画、扉页、封面、分镜页、黑白网点页、
  角色立绘与二次元手书转译稿，并把这套「网点 + 大眼 + 特效符号 + 硬边阴影」的视觉语法
  翻译成二次元手书能落笔的规格（眼睛构造、网点阶数、特效符号集、分镜排布、对话框语气、
  六色配色卡、手写标题排版）。Use this skill when the user asks to 生成/画 少女漫画、少女漫画风、
  少女漫画扉页、少女漫画封面、shoujo manga、少女漫画分镜、网点纸漫画、shojo 角色立绘、
  二次元手书转译、少女漫画黑白页、漫画花瓣特效；或要为该风格写提示词、做风格拆解与参数规格。

  内含 14 项像素实测指标基线与分型提示词规格；参考图板与外部样张未随本包附带。
---

# 少女漫画画风生产（AI 出片 + 二次元手书转译）

少女漫画不是风格标签，是**五层技术叠出来的合成物**：

```
结构层（分镜/格子） → 造型层（大眼/脸型） → 材质层（网点/硬边阴影）
     → 情绪层（表情/特效符号） → 文字层（对话框/手写标题）
```

模型默认走「现代日系插画」近路（柔焦、厚涂、大面积渐变）。本 skill 的全部工作，就是把每一层
写成可验证的参数，再用像素指标卡住它。

## 第一步：选分型（一次只能选一支，混写必退化）

| 分型 | 名称 | 交付物 | 一句话判据 |
|---|---|---|---|
| **M1** | 少女漫画彩页 | 成品页 / 扉页 / 封面 | 「纸上印的漫画」，不是「屏幕上画的插画」（网点是分水岭） |
| **M2** | 黑白网点页 | 分镜页 / 线稿 / 表情表 | 「只有黑、白、灰」，墨要细 |
| **M3** | 二次元手书转译 | 手账页 / 立绘 / 标题版式 | 「能拿笔手写复刻出来」 |

**绝不在一个 prompt 里混两支。** 实测：M1+M3 混写产出「现代厚涂脸 + 手写标题」的拼接体，
M2+M3 混写产出「线稿里混进半调上色」；两者都不像。需要跨分型时走两段式（先出 M1/M2 成品，
再单独走 M3 转译）。

用户没明说分型时，按交付物反问一句：「要印刷彩页、黑白分镜页，还是手账页风格？」
——这个选择会改变全部后续参数，不能猜。

## 第二步：取参考图

- 参考图必须**同分型**，从参考板 16 组里挑 1–2 张真图。
- 参考图 ≤ 2 张（3 张以上模型会拼贴，风格被平均掉）。
- 参考图里的文字一律不复现，prompt 末尾要写 `do not reproduce any lettering, logo or word from the references`。
- **已知副作用**：1982 年《りぼん》原刊封面会把 M1 拽向低彩复古印刷路线（实测 sat 81 → 45）。
  做 M1 时优先用**高彩平涂彩页**做参考，不要用老旧扫描件。

## 第三步：写 prompt（四段式）

```
[媒介+技法]  媒介 / 线重 / 阴影法 / 画幅
[审美+年代]  配色 / 年代锚点 / 工艺特征
[氛围]      画面在发生什么
[构图]      主体位置 / 留白 / 格子结构
[硬性要求]  可验证硬指标（数量、位置、比例、色值）
[负向]      明确排除（同一段内）
[纸感]      印刷页: fine paper grain, subtle print texture on off-white paper.
            手写页: paper texture, visible brush strokes, warm off-white paper.
```

关键写法（完整清单见 `references/prompt-library.md`）：

- 高光必须写**数量 + 位置**：`exactly two catchlights (one large round highlight at the upper left of the iris, one small dot at the lower right)`
- 冷暗部：`cool violet #7B68A8 used ONLY inside shadow shapes, the base colors stay pure` + `do not tint the whole scene blue`
- 背景**独立成句**：`background: flat solid #FBF3EA, no gradient, no vignette`（塞进负向段无效）
- 目标风格用正向形态描述 + `avoid`；**反向对照组要反写**：`deliberately smooth gradient shading` + `no flat opaque color fills`
- 文字：写死英文词 + `any Japanese characters` 一律禁 + `no other text`（否则模型自造文案）
- 留白：`keep at least half of the canvas empty` 必须与「主体占画面 ≥ 1/3」同时写，否则画面近空

## 第四步：出片

- `generate_image`，一次 ≤ 10 条，`area` 用 `2K`，`aspect_ratio` 3:4（页）/ 4:3（横版）。
- 参考图先 `image-gen-tool upload_temp_url` 上传，再写进每条 request 的 `reference_images`。
- 批量模板：可直接复用 `references/prompt-library.md` 中的模板组装请求数组。

## 第五步：量片（不要凭感觉验收）

按 `references/qa-checklist.md` 的 14 项指标定义自行编写统计脚本，量每一张图并对比下方基线（基线来自历史 333 张真实图的分组中位）：

| 维度 | 指标 | M1 | M2 | M3 |
|---|---|---|---|---|
| Q1 结构 | edge | 45–70 | 40–55 | 15–35 |
| Q2 材质 | gray | ≤ 15（印刷扫描）/ ≤ 55（AI 含网点） | ≥ 95 | 0–20 |
| | span | 150–190 | 170–215 | 120–170 |
| | lstd | ≤ 60 | ≤ 95 | ≤ 80 |
| Q3 色彩 | sat | 70–90 | ≤ 5 | 5–25 |
| | hueent | 0.5–0.7 | ≤ 0.3 | 0.4–0.65 |
| | coolsh | ≤ 8 | ≤ 2 | ≤ 5 |
| | blush | 12–20 | 0 | 3–12 |
| Q4 情绪 | 特效符号密度 | 4–12 个/页 | 8–12 个/符号页 | 2–5 个 |
| Q5 手写 | paper | 2–8 | 45–70 | **35–70** |
| | hlblob | 1–3 px | 1–3 px | 1–3 px |

**任一维不过就退回改 prompt，只改那一维对应的那一段**，不要整段重写（会把已经对的维度一起改坏）。
**改指令通常比换参考图有效**（实测：加饱和指令 sat 51.8 > 换高彩锚 sat 43.5）。
参考锚负责结构与年代，饱和度只能靠指令压。

⚠️ gray 指标不能跨素材类型比较：AI 出的网点图 gray 42–54，印刷扫描基线只有 7.0
（网点边缘连续灰阶 + JPEG 产生近灰像素）。M1 主判据用「目视网点密度 + 饱和度」。

完整验收清单见 `references/qa-checklist.md`。

## 第六步：交付

- 样张落到你本地的输出目录（如 `samples/shoujo-manga/`），命名 `<分型>-<主题>.jpg`（如 `m1-splash.jpg`）。
- 同时给出**对照组**（现代插画反向对照 + 混写退化对照），证明这套指标能区分三者。
- 附一张联系表 `_contact.png`。
- 保留生成回执 `receipt.json`（node_id ↔ 文件名）。

## 二次元手书转译（M3 落地规格）

见 `references/handletter-translation.md`。要点：

- 背景砍掉 50% 信息，**留白 ≥ 35% 但不许 > 70%**；
- 颜色降到 6 色以内（`#FBF3EA #F7D9C0 #FF4FA3 #7B68A8 #2B3A67 #FFFFFF`），补色比 7:3；
- 阴影只用 2 阶，暗部色相锁 220–260°，禁纯黑灰；
- 高光是**小硬点**（面积 ≤ 脸宽 1/12），不是柔光团；
- 线只勾轮廓，宽度 ≈ 高光直径 × 1.2；
- 标题手写：先淡墨定字距 → 加粗描边 2–3px 冷紫 → 整体倾斜 −3°~−6° → 压住画面一角不居中。

## 参考文件

- `references/style-bible.md` — 风格圣经（眼睛规格、网点阶数、特效符号表、分镜四式、对话框语气、六色卡、构图三条）
- `references/prompt-library.md` — 12 套提示词模板 + 负向词失效清单
- `references/qa-checklist.md` — 五维验收清单（含量化门槛与退回规则）
- `references/pitfalls.md` — 实测踩坑（含本轮 15 张实跑的具体数字）
- `references/handletter-translation.md` — 二次元手书落笔规格
