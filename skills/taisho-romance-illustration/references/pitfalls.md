# 坑清单 · 大正浪漫

> 出片时踩出来的，按症状反查。

---

## 1. 「泛昭和滤镜」不是大正

**症状**：泛黄滤镜 + 描边 + 毛笔字 + 灯笼围巾，看着怀旧。
**原因**：模型把「昭和/大正」当成年代氛围标签。
**解法**：写工艺不写氛围——pale brown thin soft line、broken contour、paper left unpainted、one darker tone of the same hue。

## 2. 粗黑描边一加就变现代动漫

**症状**：角色像赛璐璐立绘，只有颜色像大正。
**原因**：模型默认给「日系插画」上黑边。
**解法**：pale brown thin soft line, broken contour, no heavy black outline。
实测边缘密度只有 7.091，**模型给的黑边能差出三到四倍**。

## 3. 写 flat / cel shading 会跑偏

**症状**：出图是干净的赛璐璐平涂，不像手绘水彩。
**原因**：凭印象以为大正复古 = 平涂。**实测平涂率只有 0.093。**
**解法**：watercolour wash, soft bled edges, printed rather than digital。

## 4. 留白会被模型填满

**症状**：画面塞满，没有呼吸感。
**原因**：模型天生爱填满。
**解法**：把留白写成数字——at least 35 percent of the canvas is empty warm paper, no busy background，并加排除句。

## 5. 标题字必出乱码

**症状**：标题位置是看不懂的假字。
**原因**：模型写不对日文与手绘英文字。
**解法**：出图时写 no text, no letters，标题留空**后期自己排**；
或用图生图把已有手写标题当底图。

## 6. 主色写错：靛蓝不是主色

**症状**：大片冷蓝，像「蓝调大正」。
**原因**：凭印象写靛蓝主色。**实测靛蓝只占 0.021。**
**解法**：主色写暖米白纸底系，冷色与红色都写成小面积点缀。

## 7. 阴影写成灰色会变现代插画

**症状**：有标准的灰阴影和体积感。
**原因**：模型默认用灰阶阴影。
**解法**：shading as one darker tone of the same hue, no grey shadow。

## 8. 脸型不能照抄成现代动漫

**症状**：脸变圆润少女漫。
**原因**：只抄了眼睛没抄脸型。
**解法**：large round eyes 配 small pointed chin、barely visible fine brows、tiny round vermilion lips，三件一起写。

## 9. 本机环境坑（采集侧）

- **Commons 最小缩略桶是 960px**：请求 640/800 会被顶回 960，PNG 原图 3.5MB 起。
- **429 限流**：共享 IP 下高频请求必吃 429，需指数退避，并发别超过 3。
- **分类名有坑**：Category:Takehisa Yumeji 是空壳（0 文件），正确的是 Category:Yumeji Takehisa；中原悌二郎 / 恩地孝四郎 / 松樹光 / 冨本憲吉 的分类名**根本不存在**，
  只能走 generator=search 兜底。**空分类先探名再采。**
- **分类里混着博物馆照片、纪念碑、温泉照**：靠 BAD 词表过滤。
- **情色画必须硬过滤**：梦二分类里有春画，靠 SHUNGA 词表挡掉。

## 10. 角色参考图会抢身份特征（实测 · 角色试片 2026-11-27）

- **瞳色漂移**：粉瞳被画成灰蓝或金黄。**正文写了 pink irimes 也会被参考图压过**。
  **解法**：颜色类身份必须**显式反写** —— 正文写 PINK irises，
  负向写 no golden eyes, no blue eyes, no grey eyes。两轮实测有效。
- **制服被染色**：允许色里写了 dark green，模型就把绿给了本该蓝白的衣服。
  **解法**：允许色只留三支（靛蓝/藤黄/朱红，去掉 green），
  并写死 her uniform is white with indigo blue trim。
- **多传画风图反而救角色**：双图（角色+画风）瞳色错，三图（角色+画风×2）瞳色对。
  推测：画风参考变多后模型注意力偏向画风，角色图只影响造型不影响细节。值得再验。

## 11. 背景会被填成冷白而不是暖纸底（实测）

- **症状**：写了 warm cream paper，背景仍是均匀冷白，明度中位 0.99（原作 0.74），
  暖纸底占比 0.03（原作 0.31）。
- **解法**：写更硬 —— aged warm ivory handmade paper, beige, NOT white，
  负向加 no pure white canvas，正文补 paper grain and fibre texture visible across the whole sheet。

## 12. 单角色立绘不能用大场景基线判废（实测）

- **症状**：拿原作混合组的平涂率/饱和度去卡单角色立绘，怎么看都不合格。
- **实情**：单角色画面天然平涂率高、饱和低，**指标不可横向比**。
- **解法**：阈值先建同构图对照池再判。单角色**只判边缘密度（线松紧）
  与朱红占比（点睛色）**—— 实测这两项对得上就算过。

## 13. MiniMax 通道画风偏矢量平涂

- **实测**：试片平涂率 0.44-0.64，原作 0.09。水彩词（pigment granulation、
  overlapping transparent washes）加了仍压不下去。
- **解法**：这是通道特性不是提示词问题。要真水彩叠色质感，需换通道
  （gpt-image-2）或走 img2img 后期叠纸纹与颗粒。

## 14. 纸底暖化：写形状不写形容词（实测有效）

- **有效措辞**：the sheet is aged warm ivory handmade paper, tea-stained beige with
  faint foxing specks and visible fibre texture, the paper is NOT white。
  出来的背景是真暖米色带斑点，视觉上立刻是「纸上画」。
- **无效措辞**：只写 warm cream paper —— 出来是均匀冷白，明度中位 0.99（原作 0.74）。
- **兜底**：出图后做**乘法叠印**后处理（白 → 暖米纸底 + 纸纹 + foxing），
  比在提示词里反复挣扎可靠。

## 15. 身份特征要每次都写（我自己踩过）

- **症状**：某轮漏写粉瞳，瞳色立刻漂成灰褐。
- **结论**：角色锚点里的**每一项身份特征每轮都要重写**，
  不要因为「上一轮写过了」就省。改 prompt 时最容易丢的就是这一条。

## 17. 画风参考图挂多张最准（实测）

- **症状**：只挂 1 张画风参考时，模型会把这张图的**具体内容**（脸、年龄、姿态）当特征学走。
- **实测**：挂 3 张同画师不同作品（布禪 + 青海 + Dressed Girl）后，
  画风明显更接近画师本人，且角色脸不再被画风图带跑。
- **解法**：**同一画师挂 3 张以上不同题材**，让模型取「共同笔法」而不是「单张内容」。

## 21. 抠图必须在纯白底上单独出（实测踩坑）

- **症状**：在带纸纹的成品上抠图，洪水填充被颗粒打散成斑块，
  洋红底校验图上是一片一片的洞；发丝和裙边处洋红漏进角色。
- **原因**：纸纹的逐像素噪声超出洪水填充容差，填充沿噪声缝隙乱窜。
- **解法**：**为抠图层单独出一张图**，提示词写
  completely plain solid pure white background, flat even white backdrop,
  no paper texture, no grain, no vignette。白底平涂后洪水填充一次过。
  抠完再补洞（把前景内部没被填到的空洞补回不透明）。

## 19. 做旧不等于大正的美（实测）

- **症状**：后处理加了 foxing 老化斑点，画面像旧照片，脏。
- **判断**：目标是「吸收大正的美，为二次元服务」，不是复制一张百年旧纸。
  **斑点一律去掉**，纸底只保留暖米色 + 纸纤维。
- **修法**：后处理里 foxing 强度设为 0；纸底色调亮到 (245,237,221)；
  提示词里去掉 tea-stained / foxing specks，改成 clean fresh cream paper。

## 20. 为二次元服务的三层交付

- 干净底立绘（抠图层）：plain background, no title, no petals。
- 带版式成品（插画层）：题字 + 花瓣 + 留白。
- 标题字单独一层：模型出的手写汉字可以后期替换文案，
  所以成品层里题字可以留着，抠图层里必须没有。

## 18. 梦二的两个签名道具（实测提升明显）

- **竖排手写题字**：写 vertical column of hand-brushed japanese characters brushed in
  dark brown sumi ink in the empty upper right，出的就是梦二式的竖排题字位。
- **飘落樱花**：写 a few cherry blossom petals drifting in the air，
  一句话就把「泛和风」变成「梦二」，比写任何画风形容词都有效。

## 16. 允许色会染色到不该染的地方

- 允许色里有 ochre → 模型把**白粉色的头发染成金黄**。
- 允许色里有 dark green → 模型把**蓝白制服染成橄榄绿**。
- **解法**：给角色的关键部位单独锁色（her hair is silver-white, her uniform is white
  with indigo blue trim），并在负向写 NOT green / NOT golden hair。
