# 踩坑记录 · 少女漫画（实测，非设想）

本轮 = 2026-11-13 首轮：15 张 AI 实跑（M1×4 / M2×3 / M3×5 / 对照×3）+ 333 张真实参考图同口径实测。

---

## A. 出图侧

### A1. 参考锚的副作用比 prompt 更大 ★
拿 1982 年《りぼん》原刊封面当 M1 参考 → 模型走复古降彩路线：
`m1-splash` gray **53.7**、`m1-fx` gray **66.9**（基线彩页 gray 7.0）。
**换参考图比改 prompt 更有效**：做 M1 要用高彩平涂彩页，别用老旧扫描件。

### A2. `screentone` 是当前最大未解点 ★
M1 四张全部**没画网点**，退化成现代厚涂。
下一版：把 `visible halftone dot screentone in the shadow areas with only three dot densities`
提到段首 + 参考图换成带网点的高清彩页。

### A3. 「留白 ≥ 一半」必须配「主体占比 ≥ 1/3」
只写留白 → 画面近空：`m3-title` span **3.8**（几乎纯白）、`m3-petite` paper **90.6**、
`m3-bg` paper **87.7**。
修法：加 `fills about one third of the canvas` / `the page must not be empty`。

### A4. `soft light blob` 会被画成实心圆
`m3-page` 的两个柔光斑变成实心粉色圆。
修法：`two very faint translucent pink circles at 15 percent opacity, almost invisible, no hard edge`。

### A5. 模型会自造标题文案 ★
prompt 只要求「英文手写标题」，模型把 `m3-petite` 的标题改成自编的
`Quiet Afternoon on the Windowsill`。
修法：写死英文词 + `no other text` + `any Japanese characters` 一律禁。

### A6. 模型会自造数字
`m2-panel` 排布示范页被自己加上 `60` / `30`。
修法：`no numbers, no captions`。

### A7. 负向词必须反写（反向对照组）★
`no smooth gradient` 会被读成「要柔」。
对照组要写 `deliberately smooth gradient shading` + `no flat opaque color fills`。
实测 `ctl-modern`：sat 95.7 / blush 43.9 / edge 81.0 —— 确实是现代插画，反向对照有效。

### A8. 混写必退化（实测两组对照）
| 样本 | gray | sat | hueent | lstd | 现象 |
|---|---|---|---|---|---|
| `ctl-mix1`（M1+M3） | 12.6 | 47.0 | 0.70 | 100.7 | 现代厚涂脸 + 手写标题拼接体 |
| `ctl-mix2`（M2+M3） | 87.6 | 9.1 | 0.30 | 107.6 | 黑白线稿里混进半调上色 |
两者都既不是目标分型，也不是"兼具优点"。

### A9. 英文 query 命中真实画师作品，中文 query 命中模板站
检索侧同一条结论（见参考板 README）：做参考图挑选时优先英文 query。

---

## B. 度量侧

### B1. `search_images` 单条或两条查询必报 `connector_tool_error(latency_ms=0)` ★
≥3 条同批才稳，5 条一批最稳。整批失败退避 4/8/12s 再逐条补跑。
（此前记忆只写了「10 条必失败」，下限这次踩到了。）

### B2. 平涂率 / 有效色数 / 阴影阶数三个指标在网络压缩图上不可用 ★
- 平涂率中位 0%（阈值放宽到 16 也只有 0.6%）：JPEG + 扫描噪点抬高 3×3 邻域色差。
- MEDIANCUT 量化色数：灰度图被噪点拆成 20+ 个假色阶。
- 直方图峰值计数（阴影阶数）：被线稿自身边缘峰淹没，实测全 0。
已换成 **blockdark（暗像素中 ≥50px 连通块占比）** 与 **span（灰度 p95−p5）**，两者可用。

### B3. numpy 邻域平移必须 np.pad 后切片 ★
自己写的 `shift()` 里「边缘填充」两行会覆盖已移位的数据 → 整张图变噪声。
影响：edge 中位假成 84.7（修正后 54.0）、拉普拉斯假成 256（修正后 52）。
**长脚本先用单样本跑通再批量跑。**

### B4. Sobel 阈值要按 0–255 写
归一到 0–1 会让 edge 恒 0。

### B5. 拉普拉斯用标准差不用方差
方差几千不可读；标准差落在 30–90 可读。

### B6. 下载后必须 PIL 全量校验
失败品常是 HTTP 错误页被存成 .jpg。命名必须与清单同一 `filename` 字段，
否则过滤后 0 条但文件全在盘上。

### B7. 近重复靠 dhash
同一张图在 stockcake / dreamstime / 699pic 反复出现，URL 去重挡不住。

---

## C. 工程侧

### C1. 大体量单页不要用 `content-visibility:auto` + `contain-intrinsic-size`
固有尺寸估算与实际不符会让锚点落错位置（实测偏 5.7k px）。改用 `loading="lazy"`。

### C2. f-string 里写大段 CSS/JS 会因花括号转义炸掉
用纯模板 + `@@token@@` 占位符替换。

### C3. Write 工具写中文长文本偶发把多字节字符截断成 U+FFFD
交付前必须全文扫 `\ufffd`。本轮规划书首次写入即扫过（0 处）。

### C4. 命名用 URL 内容哈希而非序号
`group_<sha1前10>.jpg` → 后续补抓查询不打乱已有文件。

---

## D. 出图工作流

### D1. `generate_image` 一次 ≤ 10 条
本轮 8 + 7 两批，15/15 全部成功，无失败项。

### D2. 参考图要单独上传
本地文件先 `image-gen-tool upload_temp_url`，再写进每条 request 的 `reference_images`；
prompt 里用「图1 / 图2」指代（schema 约定），并写明用途与「不要复现其中文字」。

### D3. `area=2K` 足够且稳
参考板原图只到 1200px，2K 绰绰有余；4K 会拖长批次、增大超时风险。

---

## E. v2 第二轮新增（2026-11-13）

### E1. 「网点画不出来」是写法问题，不是模型能力问题 ★
v1 用 `hand-drawn screentone` → 模型完全忽略，4 张 M1 全无网点。
v2 把下面这句提到 `[媒介+技法]` **段首并大写强调** → 网点立刻出现：

```
VISIBLE HALFTONE DOT SCREENTONE in every shadow area, drawn as three distinct dot densities
(light 10 percent, mid 30 percent, dark 60 percent) as visible round dots
```

### E2. gray 指标在含网点图上口径失真 ★
AI 出的网点图 gray 42–54，印刷扫描基线只有 7.0 —— 因为网点边缘是连续灰阶 + JPEG 产生近灰像素。
**跨素材类型直接比 gray 会误判。**（本轮第二次复现「目标区间要按素材性质修正」。）

### E3. 「换参考锚」不如「加指令」★
同样两张 M1：加饱和指令 sat 51.8，换高彩平涂锚 sat 43.5。
参考锚负责**结构与年代**，饱和度只能靠指令压。

### E4. 冷暗部面积必须显式约束 ★
只写 `used ONLY inside shadow shapes` 仍通体偏紫（coolsh 13.3 vs 基线 2.7）。
必须加 `covering no more than 15 percent of the image`。

### E5. `generate_image` 也会限流 ★
6 张一批时有 1 张返回 `request limit reached; retry in the next minute`（err_code 429）。
处理：等 60 秒，把失败项**单独**重发（1 条单独发即成功）。不要整批重发。

### E6. v2 有效修法一览（实测）
| 修法 | v1 → v2 |
|---|---|
| 黑白页轻墨 + 2 阶网点 | span 247.8 → 220.0，lstd 123.2 → 111.3 |
| 标题页加主体 | span 3.8 → 86.5 |
| 整页背景改平涂纸白 | paper 6.4 → 59.9 |
| 柔光斑 translucent 15% | 实心圆 → 淡粉半透明 |
| 小景主体占位 + no text | gray 5.9 → 36.1 |
| M1 加饱和指令 | sat 33.0 → 51.8 |

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 网点需要写清密度分级与作用部位（如皮肤浅层细疏点、阴影区中密点、深发色区粗密点），只写 screentone 容易被模型理解成整张均匀灰噪点。
- 原模板正文里内嵌的负向句建议拆出来放到 API 的独立负向参数里，避免负向混在正向中段被稀释或反向执行。
- 半透明花瓣特效叠加过多时会遮住脸部线条，建议给面部周围留出干净区域。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
