# 踩坑清单 · 梵高 / 印象派 / 二次元转译

> 编号连续累积。**每一条都来自实测翻车，不是设想。**
> 本轮 8 张样张（7 分型 + 1 混写对照）的实际翻车记录见文末「§ 实测记录」。

---

## A. 分型与提示词结构

### 1. 三支混写 → 通用厚涂插画
`impressionist van Gogh style anime` 这种写法产出的是一张**两不像**的通用插画。
**必须一版一支**，分支声明写进 prompt。

### 2. 量化指标是必要条件，不是充分条件
**本轮最重要的发现。** 混写对照组实测：起伏 76.6 / 边缘 52.0 / 高彩 51.2，
数值上完全够「A 支梵高」区间——但肉眼看是一张彩虹色旋涡假梵高。

> **含义：不要只靠 measure() 判断一张图合格。**
> 指标能挡住"太灰""太糊""亮部不对"，挡不住"配色失控"。
> **①分型纯度 与 ⑤材质真实 两维必须靠眼睛。**

### 3. 绝对形容词无效
`artistic` `masterpiece` `award winning` `high quality` 对风格几乎没影响，
只会把画面拉向商业插画感。数字和具体物象才有用。

### 4. 数量与比例必须写数字
`half the canvas` 比 `lots of yellow` 稳，但**方向会反**——见坑 8。

---

## B. 颜色与光

### 5. 缺 `no smooth gradient blending` → 塑料感
印象派的头号翻车原因。AI 一接到"印象派"就给柔焦渐变。

### 6. 缺 `no pure black shadow, no grey shadow` → 彩色阴影消失
三支的暗部都是彩色的。黑灰阴影 = 降级成普通插画。

### 7. 背景渐变禁不掉 → 背景写成独立字段
不要塞进 negative，写成 `background: flat solid #F4F0E6, no gradient, no vignette`。

### 8. 饱和度**反向过冲**（实测）
写 `vivid saturated accents on half the canvas`，AI 给出的是 **88.3% 高彩区**（目标 42–58）。
写 `a quarter of the frame` 的冷暗部，AI 给出 **38.8%**（目标 2–6）。

> **AI 会把比例词朝"更极端"方向读。** 修正法：
> - 往下调：`half` → `about a third`，并加 `muted earth underpainting covering the rest`
> - 加"刹车"词：`restrained`, `subdued`, `earthy`
> - 冷暗部别写比例，改写位置：`cold shadows falling across the lower third`

### 9. "haze covering most of the frame" 会把画面按死灰
实测 B 支彩度掉到 **14.9**（目标 22–34）。
`haze` 的字面意思是灰雾，AI 真的给了灰雾。
改写：`soft low contrast palette, warm light on the sunlit surfaces`。

### 10. "cold shadows" 与 "warm lit" 不写比例会失衡
- C1：`cold blue-violet shadow blocks` + `warm lit windows` → 冷暗部 **54.1%**、亮部仅 **3.7%**，整张太冷
- C2：`soft warm light` + `cold shadows` → 冷暗部 **2.2%**、亮部 **47.9%**，整张太暖

> **修正：显式写平衡。**
> `equal areas of warm lit surfaces and cool shadow blocks`
> 或直接给数字：`cool shadow blocks covering about 20 percent of the frame`。
> 场景亮度决定冷暗部占比：**正午花园 ≤5%，黄昏街道 30–50%**。

### 11. 梵高风必禁 `no stars, no national emblem`
红圆 + 黑块会被读成国旗徽章。

### 12. 点彩的"三个明度层"不成立
实测 B2 亮部 **62.3%**、暗部 **0.0%**——AI 给的是"亮底 + 彩点"，不是"三层明度"。
加 `a dark foreground anchor in the lower third` 才有对比。

---

## C. 笔触与材质

### 13. 笔触词不具体 → 边缘糊
要有 `visible parallel brushstrokes`、`impasto ridges`、`directional`，
光写 `oil painting` 只会得到厚涂但没有笔向。

### 14. 画面太干净 = AI 味主因
尾巴固定：`ink misregistration, paper grain, visible halftone dots`。

### 15. 边缘密度对构图高度敏感，不能当风格指标死用
静物（向日葵）实测 **35.2**，风景（麦田/街景）普遍 **45–58**。
同一个 A 支，构图一变边缘密度就差一档。

> **用法修正：边缘密度只做同构图类型的相对比较，
> 跨构图类型比较时把带宽放宽到 ±30%，别用绝对区间卡。**
> 真正不受构图影响的是**高彩区占比、冷暗部占比、亮部占比**——这三个才是风格指纹。

### 16. 厚涂特写会画出画布边缘
实测 A3 右侧与下侧露出画布木边，`no frame` 没拦住。
**特写类必须额外写**：`full frame of paint, edge to edge, no canvas edge, no border, no stretcher`。

### 17. 正负向词自相矛盾
正文写"硬边光影"却在负向禁 `hard-edged shadow` → 约束互相抵消。
出图前逐条对一遍。

### 18. `flat graphic illustration with bold outline` 会被理解成现代卡通
（沿用前几轮经验）要"厚涂"就用 `oil painting, impasto`，
要"平涂"就用 `flat cel colour blocks`，别混。

---

## D. 批次与一致性

### 19. 单张不稳定度约 30%
不设闸口会批量产出三成废图。**闸口 2 必须存在。**

### 20. 主体句必须写死
`a girl` 会漂；`a young woman in a grey coat standing beside a canal` 不会。
数量也写死：`three identical small boats`。

### 21. 批次角色漂移
锁基准图 → `upload_temp_url` → 图生图，主体句统一以
`the same subject as in the reference image, same pose and same proportions` 开头。

### 22. 图生图会把参考图配色带过来
做"对照版本"时要在负向里**反向禁掉**参考图的特征词
（如做"无描线版"要禁 `ink line, outline`）。

---

## E. 工具与文件

### 23. shell 重定向早于脚本执行
`python3 x.py > /path/newdir/_log 2>&1` 在目录不存在时会**静默失败**（任务标记 failed 但无任何输出）。
先 `mkdir -p`，再跑。

### 24. `image-gen-tool` 批量上限
- `search_images`：**单次最多 10 条查询**，且要顺序跑（并发会触发 connector 错误）
- `generate_image`：单批 ≤ 8 张，必须包 `requests` 数组
- 成功后 `image-gen-tool get_asset_url <node_id>` 取短链再下载

### 25. Write 工具写中文长文本偶发截断
写入后必须全文扫 `\ufffd` 检查。

---

## § 实测记录（本轮 8 张样张）

生成于 2026-11-07，用 `analyze.py` 同一套指标回测：

| 样张 | 支 | 边缘 | 起伏 | 彩度 | 高彩 | 冷暗 | 暗部 | 亮部 | 熵 | 肉眼判定 |
|---|---|---|---|---|---|---|---|---|---|---|
| A1-yellow-dominant | A | 35.2 | 41.6 | 67.6 | 88.3 | 9.9 | 3.5 | 33.6 | 0.55 | **成功**，标准梵高向日葵；画布边缘可见 |
| A2-cold-night | A | 35.5 | 40.5 | 61.7 | 74.6 | 38.8 | 9.1 | 1.0 | 0.73 | **过饱和发糖果色**，橙块刺眼 |
| A3-impasto-macro | A | 69.5 | 68.8 | 65.7 | 78.5 | 7.4 | 13.1 | 43.1 | 0.42 | **笔脊完美**，但右侧露出画布木边 |
| B1-broken-colour | B | 41.2 | 39.0 | 14.9 | 6.2 | 26.2 | 1.8 | 11.7 | 0.74 | 断色到位，**整体按太灰**；冷暗部过蓝 |
| B2-pointillism | B | 51.3 | 50.8 | 39.6 | 33.7 | 0.1 | 0.0 | 62.3 | 0.52 | 彩点清楚，**亮部过高、无暗部锚点** |
| C1-anime-translation | C | 27.0 | 42.9 | 42.6 | 40.7 | 54.1 | 4.8 | 3.7 | 0.70 | 赛璐璐块面 + 斜势正确，**整体太冷太暗** |
| C2-anime-garden | C | 40.0 | 44.2 | 41.4 | 46.9 | 2.2 | 0.7 | 47.9 | 0.61 | 漂亮，**冷暗部几乎没有，太暖** |
| CTRL-mixed-branches | 对照 | 52.0 | **76.6** | 48.2 | 51.2 | 4.7 | 6.5 | 25.6 | 0.74 | **数值全部达标，肉眼是假梵高** |

### v2 修正回测（2026-11-07，同批重跑）

对 v1 翻车的 4 张按修正后的提示词重跑，**肉眼看四张全部比 v1 好**：

| 样张 | v1 肉眼 | v2 肉眼 | 数值变化 |
|---|---|---|---|
| A2 冷暗部夜 | 糖果色、橙块刺眼 | **标准梵高夜空果园** | 彩度 61.7→45.2 ✓、高彩 74.6→50.3 ✓、冷暗 38.8→58.9 |
| B1 断色 | 灰雾、发闷 | **莫奈式林荫道，斑驳光** | 彩度 14.9→26.5 ✓、高彩 6.2→7.5 ✓、冷暗 26.2→2.8 ✓、熵 0.74→0.52 ✓ |
| C1 二次元转译 | 扁平、缺细节 | **赛璐璐小镇夜景，暖窗对冷影** | 边缘 27.0→33.7 ✓、起伏 42.9→52.1 ✓ |
| C2 二次元花园 | 太暖、无冷影 | **长椅下与草地有蓝紫阴影** | 边缘 40.0→30.0 ✓、彩度 41.4→23.8 |

**但 v2 的数值反而比 v1 多 flagged —— 这暴露了指标的两个盲区：**

1. **目标区间是按支定的，但值还随场景变。**
   A2 v2 冷暗部 58.9% 被判超标，可它就是一张夜空——**夜空本来就该是大片冷暗**。
   我那个 2–6% 的区间是从以向日葵为主、白天为主的参考图推出来的，对夜景不适用。
   → **QA 必须加场景修正表**（日光 / 夜景 / 斑驳光各一套区间）。

2. **全局指标看不见小面积局部阴影，也看不见"该有的效果"。**
   C2 v2 冷暗部实测仅 0.8% 报 LOW，但画面里长椅下的蓝紫阴影清清楚楚；
   B1 v2 边缘密度 52.6 报 HIGH，但那是斑驳树影的真实效果。

> **修正后的原则：指标是异常报警器，不是合格判定器。**
> 先看是否异常（差得离谱），再判断它是不是这个场景本来就该有的值。

3. **单张对照无法归因。** v1/v2 各 n=1，随机种子噪声与提示词改动混在一起。
   上面"v2 更好"的结论**来自肉眼判断**，不是来自数值差。
   要做数值归因，每组至少 n=3。

### 从这轮学到的三件事

1. **A2 / B1 / C1 / C2 是"提示词力度过头"的典型**，不是 AI 能力问题——
   修正法见坑 8/9/10，都是加"刹车词"和把比例写具体。
2. **A3 的画布边缘**是新发现的失败模式（坑 16），特写类必查。
3. **CTRL 组对照证明：指标全绿也可能是废图。**
   QA 五维里的①分型纯度和⑤材质真实必须人眼看，不能自动化。
