# 坑 · 千年紀 / EVA

> 分两类：**风格误读**（提示词层面）与**素材采集**（做参考板时真踩的）。
> 第二类是实战教训，本工作区其他画派 skill 直接可用。

---

## A. 风格误读类

### A1. "EVA = 蓝紫赛璐璐" —— 错的（最常见的坑）
实测 EVA 抽帧组暗部 B−R = **−0.063**，是**偏暖的深褐紫**；
色板实测是纸白 45% + 各级灰 40%，彩色只有暗褐紫 7.6%。
蓝紫是二次元的**通感印象**，不是实测。

→ 必写 `shadow in deep muted maroon-brown, never pure black`；
负向加 `no blue-violet shadow`。

### A2. "EVA 更艳" —— 也是错的
实测彩度：EVA 抽帧 0.378 / 千年紀 POPOTAN 0.310 / ナディア 0.424 / Gunbuster 0.377。
**EVA 是灰 + 亮，千年紀 是暖 + 满**。EVA 靠平色块与大块高光取胜，不是靠饱和色。

→ 想要 EVA 的冷峻，是**压彩度 + 加大平色块**，不是加蓝加紫。

### A3. 拿静态原画当色感目标 —— 输出灰稿
EVA 静态组 sat 中位仅 **0.063**，抽帧组 **0.378**，差 6 倍。
静态组是**白纸铅笔原画**（val 0.903、高光面积 60.3%），不是成片。

→ **静态组学线/影/构图，抽帧组定色感**。别混用。

### A4. 柔与硬混写 —— 两头不靠
把「千禧年日漫的柔」和「EVA 的硬」写进同一句，
模型会退化成「软阴影 + 高饱和 + 现代插画」。

→ **四支分型只能选一支**。要混合就分两张做后期合成。

### A5. 千年紀的"柔"容易滑向"现代插画"
不写 `cel animation production still` + `flat painted background` +
`no gradients except sky`，就会变成手绘风插画而不是赛璐璐动画。

### A6. 背景塞进 negative 无效
模型会照做 negative 里的每一条。`background: no clutter` 会被理解成「不要背景」或照字面画杂物。

→ 背景写成独立字段（见 prompt-library §7）。

### A7. 暗部写成"深色阴影"会被压成纯黑
EVA 的冷峻来自**暗部有颜色**，不是暗部够黑。

→ 必写 `never pure black` + 具体色相（maroon-brown / matched to base color）。

### A8. 高光泛泛写 `highlights` 会变成柔光晕
赛璐璐的高光是**小硬点**，柔了就变现代插画。

→ 写 `small hard-edged specular highlights the size of a fingernail`。

### A9. 伪文字
EVA 的广告牌、Gunbuster 的标题板都容易长出乱码字符。

→ 负向必写 `no text, no letters, no signage, no watermark`。

### A10. 阈值跨组套用会全线误报
EVA 的高光面积上限与其他组差 3 倍（9.7% vs 26.7%）。
拿 A 型的 hi_area 阈值去判 EVA 会全判失败。

→ 像素阈值必须**同分型对照**。

---

## B. 素材采集类（做参考板时的实战教训）

### B1. 本机网络：Pixiv / X / 维基百科全挡
2026-11-08 实测不可达：pixiv.net、x.com、pinterest.com、en/ja/zh.wikipedia.org、
danbooru、gelbooru、archive.org、youtube、deviantart、artstation、duckduckgo、google。

可达：commons.wikimedia.org、sakugabooru.com、www.bing.com/images、myanimelist.net、
i0.hdslb.com、api.bilibili.com、raw.githubusercontent.com。

→ **日漫图片参考走 sakugabooru**，不要浪费时间试 Pixiv。

### B2. Bing 网页搜索对日文查询降级严重
搜「千年紀 ぽぽたん」返回的是百度百科「千」、千图网；
搜「Millennium Works anime」返回剑桥词典。**完全跑偏。**

→ 但 **Bing 图片搜索可用**：解析 iusc 元素的 `murl` / `purl` / `t` 字段
（HTML 里是 `&quot;` 转义），能拿到直链与来源页。

### B3. Commons 对当代日漫基本无料
搜 Evangelion 原画/色指定/layout 全是 cosplay 照片、logo、学术 PDF。
Commons 只适合**公有领域素材**（老动画、迪士尼、橡皮管那一类）。

→ 当代日漫参考**别指望 Commons**，走 sakugabooru。

### B4. sakugabooru 的投稿量严重偏向大厂热门作
EVA 静态 97 张、FLCL 66、まほろまほろ 69、玲音 30；
而千年紀系（POPOTAN / シュガーシュ / 紅）静态合计**只有 2 张**。

→ 千年紀的参考价值在**动作序列抽帧**（每部 56 帧），不在静态稿。
这不是采集缺陷，是源站分布实况。

### B5. cv2 不能用含中日文的路径
`cv2.VideoCapture` 与 `cv2.imwrite` 在含中文、日文等非 ASCII 字符的 Windows 路径下可能报 WinError 2。

→ 视频与帧都先走 `%TEMP%` 纯 ASCII 目录，再 `shutil.move` 回工作区。

### B6. GIF 下载完要转 JPG
`os.remove` 会因 PIL 仍持有句柄报 WinError 32，整个采集任务会崩。

→ 先 `im.close()` 再删，或直接转存 jpg；删除包 try 兜底。

### B7. sakugabooru API 的分页与排序
`/post/index.json?tags=<tag>&limit=40&page=N` 返回 JSON；
标签要用下划线形式（`neon_genesis_evangelion`）。
视频的 `sample_url` 指向 mp4 本身，`preview_url` 是 150px 缩略图。

### B8. 静态图与抽帧要分开测
两组的 sat 中位差一个数量级（0.063 vs 0.378）。
合并统计会得出「EVA 是低彩度风格」的**错误结论**。

→ manifest 分两个文件写，pixel_probe 合并读入但**按 kind 分组统计**。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 白色衣服的暗部建议写具体暖色相（如暖褐紫、暖灰紫），千问在白衣服上容易直接给冷灰或冷蓝阴影，偏离千年紀系的暖调暗部。
- QA 表指标口径提醒：若走高光小硬点路线，QA 表里的 hi_area 高光面积阈值可适度放宽——小硬点高光本来面积很小，别套用大高光带的阈值误杀。
- A 系柔调与 B 系硬边直线的阴影终止线规则不要混写，一次选定一支分型写透。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
