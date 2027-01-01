# 坑 · 橡皮管动画

> 分两类：**风格误读**（提示词层面）与**素材采集**（做参考板时真踩的）。
> 第二类是实战教训，本工作区其他画派 skill 直接可用。

---

## A. 风格误读类

### A1. "彩色鲜艳 = 橡皮管" —— 错的
实测：早期菲利克斯猫组 sat_med 只有 **0.058**，迪士尼早期组 **0.078**。
**早期橡皮管是近乎纯黑白单色的**，色彩是弗莱舍与迪士尼彩色期（1930s）才进来的。

→ **默认走黑白版**，要彩色必须显式写色板并写 `no sepia`。

### A2. "复古棕调 = 上世纪" —— 错的
棕调来自**胶片衰减**，不是风格特征。要的是**形变 + 少色 + 硬边**。
→ 负向必写 `no sepia, no aged photo tone, no yellowed paper`。

### A3. 关节正常只是"有点夸张" —— 不算橡皮管
无关节肢体是分水岭。AI 很容易给一个"普通卡通 + 夸张姿势"。

→ 必写 `jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing`。

### A4. 白手套被阴影染灰
黑身体上的白手套是**工艺需求**（不用逐帧重画手部），不是装饰。
→ 必写 `pure white gloves, clean white`。

### A5. 形变方向写反
「拉伸」不是「变大」，是**沿肢体轴向拉长**；「压缩」是**垂直轴向压扁**。
→ 必写方向：`body stretched vertically while leaping, feet flattened on impact`。

### A6. 背景塞进 negative 无效
模型会照做 negative 里的每一条，`background: no clutter` 会被理解成"不要任何背景"或照字面画杂物。

→ 背景写成**独立字段**：`background: flat solid cream, simplified shapes, no gradient`。

### A7. 三套变体混写
"1930s" + "modern anime" + "flat colors"一起写 → 出一个普通卡通。

→ 三套锚点只选一套（传统黑白 / 彩色赛璐璐 / 当代复兴）。

### A8. 别拿设定稿当成品色板
G 组 val_med **0.957**、dark_ratio **0.037**——设定稿是白底铅笔稿，几乎没暗部。
→ 设定稿只用来学造型规范，不用来配色。

### A9. 当代复兴借的是造型不是配色
F 组 sat_med **0.397**，是弗莱舍（D 组 0.250）的 1.6 倍。

→ 想做"致敬 1930s"，**造型走橡皮管，配色按当代走**，别两样都要。

### A10. 伪文字
招牌、标题块、报刊版面都容易长出乱码字符。

→ 负向必写 `no text, no letters, no signage, no watermark`。

---

## B. 素材采集类（做参考板时的实战教训）

### B1. Commons 搜索是**语义匹配**，不是文件名匹配
搜 `Cuphead official art`（精确意图）→ 召回一堆 19 世纪手稿与音乐会照片。
搜单个词 `Cuphead` + `filetype:bitmap` → **反而准**（27 条里大部分是想要的）。

→ **多关键词组合会让召回归零**。搜 `Popeye drawing`、`animation model sheet` 都返回 0，
   换成 `Popeye the Sailor 1930s` 才 1 条。**一次只搜一两个词**。

### B2. 要精确素材必须走「白名单验存在」
最有效的做法：**已知文件名 → 直接查文件是否存在**（`action=query&titles=File:...`）。
一批试下来 23/30 命中，MISS 的就是真不存在。

→ 用「白名单逐个验证存在」这个模式，别指望搜索能精确命中。

### B3. 批量下载必须限速 + 规范 UA
10 并发 + 无 UA → 立刻 **429 Too Many Requests**。
UA 里带联系 URL + Referer 头 + 全局 0.5s 间隔 → 稳。

→ 在自建下载脚本里固化限速器（throttle）+ 并发信号量控制。

### B4. 缩略图宽度必须用 Commons 标准档位
自定义宽度（1280 勉强可用，1024 以下要试）会 429。
标准档：**320 / 640 / 800 / 1024 / 1280 / 2560**。

### B5. thumburl 带 utm 参数会 400
API 返回的 `thumburl` 后面挂着 `?utm_source=commons.wikimedia.org&...`，
**要剥掉查询串**再用，否则可能 400 或拿不到正确图。

### B6. 语义搜索一定会混进无关素材
实测混进过：音乐会现场照片、真人剧照、雕像、干草雕、主题乐园建筑、轮胎雕塑、
活人扮演 cosplay、报纸剪报。**第一轮 221 张里 70 张是废物**。

→ 必须有清洗层。用**标题语义黑名单**（人工审阅过的具体清单，别做泛化猜测），
   221 → 121 → 肉眼复验 → 增补 29 张高价值原画 → 150 张。

### B7. 关键词黑名单会误杀
`"fans"` 会误杀 `Bideermann` 类德文词；`"bird"` 会误杀真实动画里的鸟。

→ 用**强信号白名单**兜底（model sheet / title card / storyboard / production drawing /
   filmstrip / screenshot / poster），命中强信号的免检。

### B8. 分类 API 基本没用
`Category:Felix the Cat` 之类的老分类名全是空；
`Category:Winsor McCay`、`Category:Little Nemo` 反而有货。
→ **与其猜分类名，不如搜关键词 + 白名单**。

### B9. 抽帧要跳过片头
从短片均匀抽帧时，片头 logo 卡和黑场会占掉前 10%。
→ 采样区间取 **10%–92%**。

### B10. 帧数够用，不必多
每部短片抽 **10–12 帧**就够学一个动作节奏。82 帧覆盖 7 部片已经够看。

### B11. OpenCV 能解 webm/ogv（本机无 ffmpeg）
本机 PATH 里没有 ffmpeg/ffprobe，但 **cv2 4.12 自带视频解码**，直接读 webm/ogv 没问题。
→ 用 cv2 抽帧，别去装 ffmpeg。

### B12. PNG 帧是体积刺客
82 帧 720×480 PNG = 268MB；转 JPEG(q88) 后大幅缩小。
最终参考板 89MB（原 375MB）。
→ 出片前统一转 JPEG q86–88，长边限 1400。

### B13. HTML 引用路径要对齐实际目录
manifest 里的 `local` 是相对路径，但 HTML 在 `board/` 里，`_raw/x.jpg` 找不到，
要写 `raw_jpg/x.jpg`。**改目录结构后必须重新校验所有 src 是否存在**。

→ 校验脚本：`set(re.findall(r"src='([^']+)'", html))` 逐个 `os.path.exists`。

### B14. 动作条文件名别用 hash()
`hash()` 在不同进程/不同 PYTHONHASHSEED 下结果不同 → 每次重建文件名都变，
旧的留下、新的对不上。
→ 用**稳定索引**：`motion_I_%02d.jpg % idx`。

---

## C. 出片实测坑（2026-11-08 实跑 16 张）

### C1. 第一版提示词几乎全军覆没
用 skill 原始"变体 B"模板出 4 张，**4 张全不通过**：鼻子紫/红、眼睛豆豆眼、阴影带渐变、形变没出来。
→ 模板写得再完整，**必须实跑验证**。本 skill 的模板是实测校准后的版本。

### C2. 单写 "black nose" 会出紫鼻/红鼻
模型从整体语汇取色。→ 必须写排除法：
`absolutely black, not red, not purple, not brown`。

### C3. 只写 "no gradients" 不够
模型会在肢体上补一档柔和高光。→ 要逐个点名：
`no airbrush shading, no gradient on any limb, no soft glow, no glossy highlight`。

### C4. 形变不能用百分比
`150 percent of its normal height` 实测无效——模型没有长度参照系。
→ 写剪影方向：`clearly taller than wide` / `the whole silhouette reads as a stretched rubber tube`。

### C5. 动作要三层叠加
大写起势标签（`MID-AIR LEAP`）+ 身体方向（`leans forward at thirty degrees`）
+ 线条方向（`a strong diagonal line`）。缺前两层 → 走路帧躯干完全没倾斜。

### C6. 像素阈值必须同构图
拿大场景组阈值判单角色特写 → 10/10 项全报警，全是误报。
→ 从参考板按构图筛同构图池（实测 18 张），再取 p10~p90。

### C7. "超标"可能是好超标
flat_ratio 高于上限 = 平涂更彻底（加分）；hue_diversity 超 1 = 背景多个色相（可接受）。
→ 先判断这个指标高了更好还是低了更好，再决定改不改。

### C8. 出图命令行工具不在 PATH（本机配置记录）
当出图 CLI 未加入系统 PATH 时，直接敲短命令会 command not found。
→ 用你自己本地出图工具的可执行文件路径调用，通用占位示例：`image-gen-tool generate --prompt "..."`（请把前缀替换成你本地工具的绝对路径）。

### C9. generate_image 的 output_file 只是文件名
`output_file` 只接受**基础文件名**，目录部分会被忽略（schema 明写）。
→ 出图后要先用你自己的工具查询产物下载 URL，再 curl 下载到目标目录。

### C10. 签名 URL 别写进工作区文档
`get_asset_url` 返回的是带 OSSAccessKeyId + Signature 的临时直链。
→ 只用于当场 curl 下载，**不要写进 md / 清单 / 群里**。
