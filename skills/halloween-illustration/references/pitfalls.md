# 踩坑清单（万圣节分支实跑得出）

不是二手经验，全部是本地实跑撞出来的。

---

## 一、提示词层

**1. 「exactly N 个高光点」不被遵守，但「形状类别」被遵守。**
h4 写 `exactly four small hard highlight dots` 实际给了 7–8 点；h5 写 `exactly three` 实际只给 1 点。
但两者都准确画出了「小硬点」而不是柔镜面。
→ **数量只能靠提示词描述位置去逼近（`on the upper left of every lobe`）或后期裁剪；形状可以靠提示词锁定。**

**2. 白色主体上的白色高光点肉眼看不清。**
h5 的纯白幽灵上，高光点直接消失（`hlblob` 17 / `hledge` 8，指标同步偏低）。
→ 高光必须落在**有色面**上，或给高光加一圈深色描边（`short white crescents with a thin dark outline around them`），才读得出来。

**3. 「阴影是一块」会被画成主体旁边一个独立的紫色色块。**
h4 的冷紫阴影跑到南瓜后面变成一块独立叶子形状。
→ 必须加 `the shadow is painted INSIDE the same silhouette, it is not a separate shape behind the character`。
实测 v2 改完后紫块回到南瓜本体上，`hledge` 从 37.1 升到 76.5，`hlblob` 从 67.0 降到 7.0。

**4. 抽象恐怖词会被读成通用滤镜。**
`scary` / `spooky` / `eerie` 会让模型降饱和 + 加雾 + 加暗，画出来是烂片。
→ 恐怖要落在结构上：`silhouette`、`one flat shadow block`、`no light source`、`narrow rim light`。

**5. 伪字压不住。**
`no readable text` 挡不住道具上的伪日文汉字。题头带 / 招牌 / 符纸要写成描述句：
`a blank empty rectangular cartouche, plain colored shapes only, no writing, no letterforms, no characters`。

**6. 背景渐变禁不掉，除非写成独立字段。**
必须写 `background: flat solid #F5EFE3, no gradient, no vignette`。塞进 negative 无效。

**7. 反向对照组必须反写负向词。**
`no smooth gradient` 会被读成「要柔」。正确写法：`deliberately smooth gradient shading` + `no flat opaque color fills` + `no flat cel shading` + `no hard shadow boundary`。
本轮实测该对照组稳定出柔镜面渲染，与手书面差异一眼可辨。

**8. 纸感三件套缺一个，整张图就滑向「AI 味」。**
`paper texture` + `visible halftone dots` + `ink misregistration`（或 `visible brush strokes`）要写全。

---

## 二、指标层

**9. `hledge`（高光硬边占比）跨底色不可比。**
深底赛璐璐 37–48、浅底平涂手书 2–8、极简剪影 100。
→ 判别必须在**同一底色内**比，否则会得出「手书没有硬高光」的错误结论。

**10. `flat`（平涂率）区分不了赛璐璐与现代渲染。**
赛璐璐样张 84.0、现代对照 64.4，区间重叠。
→ 真正的判据是 **`flat` 高 + `edge` 低**：平涂手书面 flat 77–96 且 edge 7–20；现代对照 edge 28.6、复杂场景 43。

**11. `coolsh` 是光源属性不是风格属性。**
本轮夜景样张 coolsh 45–76、浅底手书 0.2–1.6。这是「目标区间要按场景修正」这条教训的第六次复现。

**12. `hlblob` 会被大面积浅色污染。**
h5v2 的幽灵整只白，`hlblob` 直接冲到 172.5。→ 白色主体上不能用 hlblob 判定。

**13. 指标是异常报警器，不是合格判定器。**
本轮出现过「指标全达标但肉眼是彩虹色假万圣节」的同类情形。QA ①分型纯度 与 ⑤材质真实必须人眼看。

**14. 单张对照无法归因。**
v1/v2 各 n=1 时，种子噪声与提示词改动混淆。→ 数值归因需 n≥3。

---

## 三、管线层

**15. `search_images` 单条或两条查询必报 `connector_tool_error(latency_ms=0)`，≥3 条同批才稳、5 条一批最稳。**
本轮 124 条查询分 25 批跑完。上限和下限都是实测。

**16. bash 调用超时后 `nohup` 进程不会自动死。**
补丁前的旧进程与补丁后的新进程抢写同一个 manifest，导致分组字段全是 `?`，同时把连接器打到 `connector_tool_error`。
→ 必须按 PID 精确 kill。**不要用 `pkill -f`**，它会连执行命令的 shell 一起匹配掉（本轮踩过）。

**17. `generate_image` 有每分钟配额，429 时短退避无效。**
连续 3 轮 8 秒退避全部 429；改成 70 秒后一次通过。
→ 重跑前必须先按「文件已存在」过滤，否则会把已出的图再生成一遍白烧配额（本轮白烧 5 张 2K 图，直接导致后两批全 429）。

**18. 抓图三路兜底实测占比：直连 60% / weserv 代理 32% / i0.wp 8%。**
`images.weserv.nl` 与 `i0.wp.com` 能救回本地封禁的图源；但带 `x-oss-process` 之类 query 的 URL 经 weserv 会 400，必须三路都试。
→ 下不到、只能做外链推荐的域名：`lookaside.instagram` / `i.pinimg` / `lookaside.fbsbx` / `www.shutterstock` / `media.istockphoto` / `www.tiktok` / `i.redd.it` / `upload.wikimedia` / `i.pximg` / `dreamstime` 主站。

**19. 标题级 JUNK 正则要带商品词。**
`print on demand` / `clipart bundle` / `royalty free` / `ai prompt` / `brush set` / `typography` 等，否则参考板被商品广告图和 AI 提示词站配图污染。

**20. 英文 query 命中真实画师作品与教程，中文 query 多命中模板站。**
万圣节这类西方民俗题材尤其明显。

---

## 四、代码层（通用，会反复踩）

**21. 连通域标签归并的 remap 必须按【原始标签】索引，不能按并查集根索引。**
按根索引时 `remap[labels[nz]]` 查表落空返回 0，整块像素被打成背景，连通域面积只剩 1 行（实测 6×6 方块面积算成 6 而不是 36）。

**22. numpy 邻域移位必须 `np.pad` 后切片。**
自己写的 shift 里「边缘填充」那两行会覆盖掉已移位的数据 → 整张图变噪声。

**23. 改完度量模块要删 `__pycache__` 再测。**
Python 按 (mtime, size) 判定缓存有效性，同秒内改文件容易读到旧模块，本轮因此误判「修复无效」。

**24. 色相分箱要先除再取整。**
`(h/360.0).astype(int) % 36` 会把全部色相塞进 0 号箱，熵恒为 0。正确：`(h.astype(int)//10) % 36`。

**25. f-string 写大段 CSS/JS 会因花括号转义炸掉，页面模板一律用 `@@TOKEN@@` 占位符注入。**
本轮 `svg style` 里的 `width:100%` 就直接把 %-格式化打炸了。

**26. 注入后必须校验占位符是否全部消费。**
本轮就是靠这个校验抓出模板里的 `@@DATA__` 与代码里的 `@@DATA@@` 拼写不一致 —— 症状是整页 JS 静默失效（筛选、灯箱、踩坑全死），而页面看起来完全正常。
→ 校验要按**已知占位符清单**做，不能用泛正则（正文里可能出现字面量 `@@TOKEN@@` 这样的说明文字）。

**27. 大体量单页不要用 `content-visibility:auto`。**
固有尺寸估算与实际不符会让锚点导航落错位置，改用 `loading="lazy"`。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- P1 模板建议对齐 SKILL 铁律里的 INSIDE 阴影完整句：明确阴影块画在角色轮廓线之内（inside the silhouette / contained within the outline），避免阴影变成角色后方的独立深色形状。
- 把 hand-lettered 理解为排版风格需求而非让模型直接手写出准确文字；标题文字建议后期排版，或在模型里只放极少量指定字符并人工复核。
- 光源写清一个主方向：南瓜灯底光与月光顶光同时强写会产生两套矛盾阴影，建议突出其中一盏主灯。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
