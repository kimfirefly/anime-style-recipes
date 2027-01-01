# 圣诞元素 · 踩坑与修法

> 全部为**本支线实测**（抓图层 = 网络检索实测；出片层 = AI 实跑对比实测）。不是经验推测。

---

## 一、抓图层（搜参考图）

### 1. 英文 query 命中真实画师作品，中文 query 命中模板站 / 网文配图
- **现象**：`圣诞树插画` 返回一堆「网文配图 / 电商主图 / 模板素材」；`christmas tree illustration` 才返回可用画作。
- **修法**：检索一律用英文；中文只用于后续人工检索补充。

### 2. 商品图 / 笔刷字体广告污染参考库
- **现象**：搜「手书 Christmas」大量返回 brush set、font、typography、commissions。
- **修法**：按标题正则剔除 `clipart bundle / font / brush set / digital download / royalty free / printable / mockup / template / commission / tutorial`。

### 3. 沙箱内下不到的图源
- **实测被封**：`i.pinimg.com`（Pinterest）· `lookaside.fbsbx.com`（Facebook）· `lookaside.instagram.com` · `i.redd.it` · `t3/t4.ftcdn.net` · `upload.wikimedia.org` · `i.pximg.net` · `cdn.artstation.com` · `shutterstock.com` · `alamy` · `gettyimages` · `dreamstime` · `pexels` · `wallpaper*` 站。
- **实测可下**：`i.etsystatic.com` · 各 WordPress 站 · `images.weserv.nl` 代理 · `i0.wp.com` 代理 · `images.squarespace-cdn.com` · `c8.alamy.com`（少数）。
- **修法**：三级兜底 —— 直连 → `https://images.weserv.nl/?url=<host+path>&w=1600&output=jpg` → `https://i0.wp.com/<host+path>?ssl=1`。三路都失败就丢弃。
- **陷阱**：带 `x-oss-process` query 的 URL 经代理会 400，直连正常 → **必须三路都试**，不能试一次就换源。

### 4. 命名必须用 URL 内容哈希，不能用序号
- **现象**：用 `g_0001.jpg` 序号命名，补抓一轮查询后新图覆盖旧图（实测覆盖掉 154 张）。
- **修法**：`group_<sha1(url)前10>.jpg`。补抓查询不打乱已有文件。

### 5. 并发下载的文件名不能由共享列表长度派生
- **现象**：多线程同时用 `len(list)` 当序号 → 撞名丢图（实测丢 16 张）。
- **修法**：查重 + 命名 + 落盘 + 记账放在**同一个临界区**。

### 6. 搜索结果必须全量 PIL 校验
- **现象**：HTTP 错误页被存成 .jpg，浏览器只显示 broken image。
- **修法**：`Image.verify()` + 尺寸下限（< 300px 丢弃）。

---

## 二、出片层（AI 实跑）

### 7. 渐变天空（雪景第一大坑）
- **现象**：雪景天空被画成渐变，一眼从赛璐璐滑回现代插画。
- **修法**：① `background: flat solid #xxxxxx, no gradient, no vignette` 独立字段；② 正文写 `the sky is a flat single color band with no gradient at all`；③ 渐变天空改成 2–3 条硬边色带。

### 8. 光晕退化成 radial-gradient
- **现象**：写 `warm glowing lights`，模型给径向渐变光斑。
- **修法**：写死三层实心圆 `three solid-color halo circles per bulb: outer halo solid circle, inner halo solid circle, and a small solid core dot — never a radial gradient`。

### 9. 缎带退化成渐变圆柱布条
- **现象**：缎带画成有高光条和阴影的软布条，没有折面。
- **修法**：`the ribbon is faceted, not cylindrical: two lit edges drawn as bright curved strokes and two shaded folds as flat cool-violet shapes`。

### 10. 全画面暖黄滤镜
- **现象**：圣诞夜景整体泛黄，冷暖对比消失。
- **修法**：`the rest of the room stays cold blue and does not receive warm light` + 负向 `no global warm filter, no sepia cast`。

### 11. 元素堆砌
- **现象**：树 + 雪人 + 驯鹿 + 礼物 + 蜡烛 + 姜饼人全塞一画面，主体读不出来。
- **修法**：明写上限 `no more than four decorative elements on the whole card` / `exactly four elements`。

### 12. 树画得过于对称
- **现象**：三层三角完全等距对称，假的。
- **修法**：`slightly asymmetric, uneven tier spacing`。

### 13. 暗部用纯黑 / 固有色丢失
- **现象**：暗面直接压黑，红变褐、绿变墨。
- **修法**：`shadow side tinted cool violet #4A3F63 with the original hue kept`。

### 14. 高光给成弥散亮斑
- **现象**：球上是柔和亮区不是硬点。
- **修法**：给尺寸 `no larger than one twelfth of the face width` + 给形状 `small hard-edged highlight dot` + 给数量 `exactly one`。

### 15. 背景被主体覆盖
- **现象**：正文写 `in an empty room` / `with a plain background`，模型照画满背景。
- **修法**：背景写成**独立字段** `background: flat solid #xxxxxx, no gradient, no vignette, no props.`，并把「不要道具」也放进这个字段。

### 16. 伪字 / 伪假名压不住
- **现象**：道具招牌上出现乱码字符或伪日文。
- **修法**：否定词无效，要改成**描述句**：`all signs are plain colored rectangles, no writing, no kana`；或干脆要求 `a blank geometric shape with no letterforms, no characters, no writing`。

### 17. 手写标题写成通用字体
- **现象**：标题是干净的印刷体，没有笔压。
- **修法**：`brushed by hand with visible brush strokes and ink texture` + 写死尺寸 `occupying about one quarter of the card width` + 位置 `in the upper area` + 印章 `One square vermilion seal stamp sits in the lower right corner`。

### 18. 负向词方向性错误
- **现象**：写 `no smooth gradient` 模型反而给柔。
- **修法**：**反写**。要硬边就写 `no smooth gradient shading, no airbrush`；对照组要柔就写 `deliberately smooth gradient shading` + `no flat opaque color fills`。两组必须都跑，差值才是判别依据。

---

## 三、指标口径的坑

### 19. `coolsh` 是光源属性，不是风格属性
- **现象**：本支线夜景组 `coolsh` 冲到 20+（蓝天空占满冷暗区），而明亮室内组只有 2–5。同一提示词换背景就翻倍。
- **修法**：`coolsh` **只在同一场景内比较**。这是「目标区间要按场景修正」这条教训的第六次复现。

### 20. `flat` 高不等于赛璐璐
- **现象**：现代插画对照组 `flat` 反而可能高于赛璐璐组（平涂矢量风天然 flat 高）。
- **修法**：`flat` 必须和 `edge` 一起看。**`flat` 高 + `edge` 低** 才是赛璐璐。

### 21. 面积/亮度类指标受压缩污染
- **现象**：`hlblob`、`hls` 在网络压缩图上量不准（噪点抬高阈值、大面积浅色污染高光块）。
- **修法**：`hlblob` 剔除 >1200px 的大块（浅色背景会被当成高光团）；`hls` 加局部反差条件。

### 22. 参考库基线 ≠ 合格线
- **现象**：网络参考图里有大量实拍照、3D 渲染、商品图。
- **修法**：基线只用于**相对比较**和**反向对照**，不能拿绝对值当合格线。

---

## 四、管线坑

### 23. `search_images` 单批上限会变
- **实测**：2026-11 早先 5 条/批最稳、10 条必失败；本轮 **5 条/批连续失败、3 条/批稳定**。
- **修法**：别信记忆里的批大小。**3 条一批 + 退避重试（4/8/12s）+ 整批失败降级为单条**，这条管线在两个批次下都稳。

### 24. f-string 装大段 CSS/JS 会炸
- **现象**：CSS 的 `{}` 和 JS 的 `${}` 被当占位符 → 直接抛异常。
- **修法**：纯模板 + `@@token@@` 占位替换；或用 `str.replace()`。

### 25. 大体量单页不要用 `content-visibility:auto`
- **现象**：`contain-intrinsic-size` 估算与实际不符 → 文档高度在滚动中变化 → 锚点导航落错位置（实测偏 5.7k px）。
- **修法**：改用 `loading="lazy"`。

### 26. Write 工具写长中文会截断成 U+FFFD
- **现象**：写长 Markdown/HTML 时多字节字符被截断。
- **修法**：**交付前全文扫 `\ufffd`**，命中就改用分块写入。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 纸感与平涂冲突：铁律 8 的「纸感笔触 / 暖纸白」与 C1 平涂要求同时写时，模型容易在四周留出纸白边框并给树叶加渐变。建议按分型二选一：走 C1 平涂路线就弱化纸纹并写纯色满铺背景，走纸感路线再保留纸纹。
- 挂饰与灯串混淆：挂饰球与灯串在千问里容易混成同心圆灯泡并长出蓝青色灯。建议分开写清挂饰球的颜色数量与灯串的暖黄小灯泡形态，删掉重复的环形套叠描述。
- 背景口径冲突：同时写「暗房窗户」与「平涂底色」会让模型折中成奇怪的半场景半纯色背景。建议选定一种写透，另一种留作可选分支再拼接。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
