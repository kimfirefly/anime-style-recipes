# 踩坑清单 · 木偶戏 × 二次元手书

> 12 条全部来自本轮实跑（65 条搜索查询 / 497 张参考图 / 16 张 AI 样张 / 154 张馆藏）。
> 标 ✅ 的已在出图中验证修好；标 ⚠️ 的是制度性限制，只能靠流程绕开。

---

## 抓图侧

### 1 · 搜图源大面积被封（实测 245 张候选挂 107 张）⚠️

**被封**（SSL rc=35 / 超时 rc=28）：
`lookaside.fbsbx.com`（Facebook，13/13 全挂）· `i.pinimg.com`（Pinterest，11/11）·
`lookaside.instagram.com`（10/10）· `www.shutterstock.com`（6/6）· `www.tiktok.com`（4/4）·
`cdnb/artstation.com`（7/7）· `t3/t4.ftcdn.net`（Fastly，8/8）· `i.redd.it`（3/3）·
`upload.wikimedia.org`（3/3）· `www.wikihow.com`（3/3）· `wepa.unima.org`（8/8）

**可用**：
`i.etsystatic.com`（16/16）· `c8.alamy.com`（12/12）· `images.stockcake.com`（15/17）·
`thumbs.dreamstime.com`（6/6）· `images.squarespace-cdn.com`（4/4）· 各 WordPress 站 ·
`www.marionettes.cz`（4/4）· `www.axamarionettes.com`（3/3）·
`openaccess-cdn.clevelandart.org` · `images.metmuseum.org`

**对策**：每批下载后用 PIL `Image.verify()` 全量校验，失败逐条重试而不是整批放弃。
降级策略：先跑通 `search_images` 拿到候选，再用馆藏 API 补量（本轮 154 张全中）。

### 2 · `search_images` 必须 5 条一批 ⚠️

10 条一批必报 `connector_tool_error: Connector tool execution failed (latency_ms=0)`。
对策：5 条一批 + 退避重试（4 次，间隔 4/8/12s）+ 整批失败则逐条补跑。
本轮 65 条查询（25+25+15）全部命中，无一条最终失败。

### 3 · 大都会 API 的 search 已退役 ⚠️

`/public/collection/v1/search` 于 **2026-10-01** 下线，返回：
`use /public/collection/v1.1/search, which is Elastic-backed and paginated via offset and limit`。
必须改用 `v1.1`。

同时被挡的：
- `api.artic.edu` → Cloudflare「Just a moment...」
- `collection.cooperhewitt.org` → Smithsonian request verification
- `iiif.wellcomecollection.org/presentation/v3/search` → `No IIIF resource found`
- `collectionapi.metmuseum.org` 可用（301 → 需 `-L` 跟随）
- `openaccess-api.clevelandart.org` 可用 ✅

### 4 · 文件前缀不一致会让清单写空 ✅

下载函数写 `MET_<id>.jpg`，清单检查 `id.jpg` → 过滤后 **0 条**，
但 154 个文件其实都在磁盘上（`ls images | wc -l` 显示正常）。
**命名必须统一 `id.jpg`**，改完重跑清单。

### 5 · 函数名拼写错 → 全量测量报废 ✅

`laplaceian`（应为 `laplacian`）→ 481 张全部抛 `NameError`，白跑一轮。
**教训**：长脚本先用一个样本跑通再批量。

### 6 · `zipfile.write()` 不能写 bytes ✅

`z.write(reencode(p), name)` 报 `embedded null character in path` ——
`write()` 只接受文件名。写内存数据必须用 `z.writestr(name, data)`。

---

## 出片侧

### 7 · 抽象词会被 AI 自己发明形状 ✅

写「magical puppet」→ 出来是布娃娃或幽灵。
必须点名真实物件：`hand-painted wooden marionette`、
`carved wooden limbs with visible pegged joints`、`control bar`。

### 8 · 不点名就会丢掉「线」✅

只写 marionette，模型常画出没有线的木偶。
线要写全：`thin cotton strings running from her wrists, shoulders and head up out of the top of the frame` ——
连「线出框」都要写。

### 9 · 背景独立字段会被主体覆盖 ✅

写了 `background: flat solid #EFE9DE, no gradient, no vignette`，
但主体写 `in an empty theatre` 时，模型仍画满了背景（见 `m1-puppet-girl` 实测）。
**对策**：主体描述里不要出现会被展开成场景的词（empty theatre / indoor / stage），
改成 `against a plain paper backdrop` 或 `in an empty studio`。

### 10 · 现代对照组必须反写负向词 ✅

做对照时若仍写 `no gradient / hard-edged`，模型照样画赛璐璐。
对照版改写：`deliberately smooth gradient shading and large soft glossy highlights`
＋ `no flat opaque color fills, no hard terminator line, no paper texture, no halftone dots`。
**验证**：本轮 `m1-modern-compare` 出来是柔渐变 + 大镜面高光 + 发光边缘，对照成立。

### 11 · 皮影题材易滑向「中国剪纸」✅

必须写 `pierced leather shadow puppet`、`elaborate headdress`、
`seen only as a crisp dark silhouette on the backlit screen`，否则出红纸剪纸或春联。

### 12 · 「木偶」易被读成布娃娃 ✅

同时写 `carved wood`、`pegged joints`、`visible strings`、`stiff straight wooden posture`，
四件套齐了才不会被画成毛绒玩具。

---

## 附：本轮暴露的指标局限

1. **极小高光在 256×256 采样下量不到** —— A 组 hlblob 中位数只有 **2.11px**，
   K 组 **1.34px**。说明绝大多数参考图的高光是「点」不是「面」，
   判断赛璐璐高光形状必须看原图，不能只看聚合数值。
2. **馆藏棚拍基线不能当合格线** —— K 组 hledge 85.6%、hlblob 1.34，
   是因为棚拍硬光没有环境反弹；AI 出片必然比它「软」。基线只做相对比较。
3. **参考板混了三类图**（实拍 / 扫描件 / AI）—— 分组均值是混合统计，
   跨组比较时注意 G 组里 16 张 AI 图与 48 张插画实拍混在一起。

---

## 附：工具链坑（非风格）

- `Write` 工具写中文长文本会截断多字节字符 → 交付前必须全文扫 `\ufffd`
  （本轮 index.html / README.md / CSV / 脚本全部为 0）。
- Playwright 的 chromium 在 `/root/.cache/ms-playwright/chromium-1243/chrome-linux/chrome`，
  需显式传 `executable_path`，否则报缺 `chromium_headless_shell`。
- **`content-visibility: auto` + `contain-intrinsic-size` 会让文档高度在滚动时变化** ——
  固有尺寸估算与实际不符时，锚点导航会落错位置（实测 `#palettes` 偏 5.7k px）。
  基数大的参考板（497 张图）不要用这个优化，改用 `loading="lazy"`。
- f-string 里写大段 CSS/JS 会因花括号转义炸掉 → 用纯模板 + `@@token@@` 占位符替换，
  不要用 f-string。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- M1 角色立绘里的 background art 年代锚点容易被千问按字面理解成多画场景美术；建议明确理解为角色的赛璐璐质感锚点，并把背景写为平色或极简底。
- 角色材质建议补上 wood grain（木纹）与 control bar（操纵横杆，见 SKILL 铁律 1），否则容易画成普通二次元人物而缺少提线木偶识别点。
- 空剧场排练厅、舞台侧幕等场景词会与平色背景要求冲突，走立绘分支时建议删掉或弱化这类场景词。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
