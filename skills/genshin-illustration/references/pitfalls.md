# 踩坑清单

全部来自实跑（14 张 AI 样张 + 830 条搜图结果），不是设想。

## 一、风格层

### 1. 「原神风」默认不是原神
通用模型对「Genshin Impact style」的理解是「高饱和 + 赛璐璐 + 白底」三件套，
缺冷紫暗部、缺硬边高光点，出来是现代手游立绘。
**必须显式点名**：`flat opaque color fills` / `small hard highlight dots` / `cool purple shadows`。

### 2. 负向词必须反写
写 `no smooth gradient shading`，模型会读成「要柔」而不是「不要柔」。
对照组要写成肯定句：`deliberately smooth gradient shading` + `no flat opaque color fills`。
（实测对照组用反写后，才稳定产出柔镜面高光。）

### 3. 冷暗部写太重 → 通体蓝紫
曾实测到 coolsh 90.4%，固有色全丢，画面像滤镜。
修法三件套：冷暗部只落在阴影面 + 固有色保持本色 + `do not tint the whole scene blue`。

### 4. 冷暖一边塌
只写暗部 → 暖面全塌；只写亮部 → 冷面全塌。
必须写 `equal areas of warm lit surfaces and cool shadow blocks`。

### 5. 元素特效画过头，主体被淹没
实测 `g1-splash-element`：火焰形状铺满全幅，人物几乎读不出来，
指标全达标（hic 76.0）但画面是废的。
修法：写「特效形状占画面不超过三分之一，角色轮廓完整可见」。

### 6. 混写三支分型 → 退化
G1+G2+G3 一起写，模型回到现代插画。
（赛璐璐提示词 flat 20–45 / edge 23–38，混写后 flat 掉到 5.3 / edge 涨到 78.5。）

### 7. haze / mist / fog / dreamy 被字面执行
写 `grey blue haze covering most of the frame` 实测彩度压到 14.9%。
改写 `soft low contrast palette`。

### 8. 比例词朝更极端读
`half the canvas` → 高彩区实测 88.3%（目标 42–58）。
`a quarter of the frame` → 冷暗部实测 38.8%（目标 2–6）。
一律下调一档 + 补 `restrained, subdued, earthy`。

### 9. 厚涂特写会画出画布边缘
`no frame` 拦不住。必须写
`full frame of paint edge to edge, no canvas edge, no border, no stretcher`。

### 10. 标题 / 书法会招来伪汉字与假名
实测立绘里的符纸生成了不可读的伪字。
必须写 `no fake characters, no latin letters`；
招牌类要写成描述句 `all signs are plain colored rectangles, no writing, no kana`。

### 11. 背景必须独立成句
`background: flat solid #F2EDE3, no gradient, no vignette`
塞进 negative 无效。

### 12. 图生图不引用参考图 = 白给
必须写 `refer to 图1 for the character design`。

### 13. 抽象词会被模型发明
`magical puppet` 这类词会被理解成布娃娃。
要点名具体物 + 具体工艺（`hand-painted wooden marionette`、`carved wooden limbs with visible pegged joints`）。

## 二、指标层

### 14. coolsh 跨场景不可比
现代插画对照组换成夜景，coolsh 飙到 31.34%，比原神样张还高。
因为夜景的蓝天空本身就占满冷暗区（实测日景 0.04% vs 夜景 54.0%）。
**同场景 A/B 才有效。**

### 15. 量化是报警器不是判定器
起伏、边缘、高彩全达标，肉眼是「彩虹假原神」——真实发生过。

### 16. 单张对照无法归因
v1/v2 各 n=1，种子噪声与提示词改动混淆。
「v2 更好」只能靠肉眼；数值归因至少 n≥3。

### 17. hlblob 被大面积浅色污染
纸背景、天空会把高光团块中位数冲到 256 px。
必须剔除 >1200px 连通块后再比。

### 18. 小高光在 256×256 采样下量不到
hlblob 偏小时先确认不是采样问题。

### 19. 参考板基线含实拍照和现代插画
不能当合格线，只能相对比较。

## 三、工具层

### 20. Sobel 阈值写在 0–1 上 → 整套指标作废
图像归一化到 0–1 后，阈值 22 永远不过，边缘密度恒 0、平涂率恒 100。
Sobel 必须在 0–255 灰度上算。

### 21. numpy 负索引切片取空
算邻域必须先 `np.pad` 再移位。

### 22. 高光边界算成最外环 → 恒为 0
`hl & ~OR(shift(hl))` 错在膨胀时把中心像素并进去了。
正确：`对 ~hl 做 8 邻域膨胀，再与 hl 相交`。

### 23. 拉普拉斯方差不可读
几千的量级没法比。改用标准差，落在 10–90。

### 24. 大体量单页不要用 content-visibility:auto
固有尺寸估算与实际不符会让文档高度在滚动中变化，锚点导航落错位置（实测偏 5.7k px）。
改用 `loading="lazy"`。

### 25. f-string 写大段 CSS/JS 会炸
花括号转义问题。改纯模板 + `@@token@@` 占位符替换。

### 26. 写中文长文本会被截断成 U+FFFD
Write 工具写长中文偶发把一个多字节字符拆成两个替换字符（显示成「同一??角色」）。
**交付前必须全文扫 `\ufffd`。**

### 27. shell 重定向早于脚本执行
`python3 x.py > /newdir/_log`，目录不存在会静默失败（任务 failed 但零输出）。
先 mkdir。

### 28. 下载函数命名与清单检查不一致
下载写 `MET_<id>.jpg`、清单查 `id.jpg` → 过滤后 0 条，文件却都在磁盘上。命名必须统一。

### 29. zipfile.write() 不接受 bytes
写内存数据用 `z.writestr(name, data)`。

### 30. 并发下载的文件名不能由共享列表长度派生
多线程会撞名互相覆盖（实测丢 16 张）。
必须加锁把「查重 + 命名 + 保存 + 追加」放在同一个临界区。

### 31. 批量下载后必须用 PIL 全量校验
失败常是 HTTP 错误页被存成 .jpg，浏览器只显示 broken image。

## 四、抓图层（本轮实测）

### 32. 三路兜底才是正解
直连 + `https://images.weserv.nl/?url=<host+path>` + `https://i0.wp.com/<host+path>`。
实测 pixiv / deviantart / reddit / artstation / tumblr / pinterest 本地全被封，
但经服务端代理全部可下（tumblr 1.4MB、reddit 104KB 实测成功）。

### 33. 搜图连接器必须 5 条一批
10 条必报 `connector_tool_error`。对策：5 条一批 + 退避重试（4 次，间隔 4/8/12s）
+ 整批失败则逐条补跑。实测 93 条查询全部命中。

### 34. 出图连接器单次最多 10 条
超过返回 `requests may contain at most 10 entries`。分批发。

### 35. `images.weserv.nl` 对带 query 的 hoyolab URL 会 400
`upload-os-bbs.hoyolab.com/...?x-oss-process=...` 直接代理会失败，
但同一 URL 直连可下。**三路兜底要按顺序都试，不能只试代理。**
