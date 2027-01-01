# 因循村怪談 · 实测踩坑（19 条）

> 每条都是本轮**实跑撞到**的，不是设想。括号内是本轮的实测值。

## A. 提示词语义

1. **抽象词会被模型发明成别的东西** —— 写"诡异的巫女"会给一个泛二次元少女。必须点名形状。
2. **面帘会连整张脸一起遮掉**（本轮 miko-portrait）—— 只写"只露出下半张脸"，模型把五官全遮了，面帘变成一盏灯罩。
   要露就得写全：`the chin, the lips and the tip of the nose are visible below the veil`。
3. **面帘会画成蕾丝纱/半透明** —— 补 `the veil is an opaque heavy cloth`。
4. **"title block" 会招来伪日文汉字** —— 要么写死确切汉字（本轮「因循村」命中率 100%），要么写
   `blank geometric shape with no letterforms, no characters, no writing`。
5. **道具上的伪字压不住** —— 牌匾/石灯笼/鸟居注记一律写 `all inscriptions are unreadable ink blots, no writing, no kana, no characters`。
6. **反向对照组也必须写负向词** —— 现代组漏写 `no caption`，模型在左下角自动生成一条中文字幕条。
   负向词要写全：`no text, no watermark, no signature, no caption bar, no subtitle`。
7. **背景不能塞进负向词** —— 必须独立字段 `background: flat solid #1B2340, no gradient, no vignette`。
8. **负向词必须反写** —— `no smooth gradient` 会被读成"要柔"；对照组写
   `deliberately smooth gradient shading` + `deliberately no flat opaque color fills`。
9. **编号要用汉字写死** —— 否则模型写 1. 2. 3. 或乱序。

## B. 色彩与光

10. **冷暗部写太重 → 通体蓝紫**（本轮 house-interior：coolsh 99.4，固有色全丢）——
    修法：`the cool shadow applies only to shadow faces` + `keep the base colors true` + `do not tint the whole scene blue`。
11. **红物会泛滥**（本轮 cover-keyvisual：redsh 19.4）—— 限定唯一一处 + `under 8% of the frame`。
12. **大面积亮天空会污染高光指标**（本轮 higanbana-field：hlblob 9697px）——
    写 `the sky is not brighter than the flowers, no large bright sky area`。
13. **渐变天空会毁掉平涂率** —— 天空写成 2–3 条硬边色带。
14. **暖光过曝会毁掉冷暗部** —— 暖色限一处并限面积（`a single warm lantern, under 8% of the frame`）。

## C. 构图与符号

15. **人物太大就没有压迫感** —— 写死 `the figure is no taller than one eighth of the image height`。
16. **符号堆砌会变成 cosplay 拼盘** —— 一张图只给 2 个符号。
17. **高光只写形状模型干脆不给** —— 写数量 + 位置（`exactly three small hard highlight dots on the water tank rim`）。
18. **混写画风必退化** —— 本轮混写组 coolsh 9.8，画面变成没有风格的现代插画。一次只写一套画风。

## D. 测量与流程

19. **平涂率不能单独判画风** —— 本轮现代反向对照 flat 67.0 > 手书正稿中位 48.5（柔渐变局部色差极小也算"平"）。
    判别组合：`edge`（≥15）+ `lstd` + `hlblob`。
20. **实拍参考不能当合格线** —— 实拍有噪点与压缩，flat 偏低 edge 偏高；AI 干净图相反，只能相对比较。
21. **coolsh 是光源属性不是风格属性** —— 室内 1.75 / 剧场 6.15 / 背光 22.97 / 舞台影子 24.86 / 夜景 70–99，跨场景不可比。
22. **下载进程被 kill 会丢元数据缓冲** —— 文件在磁盘上但 `rows.jsonl` 没有对应行 → 参考板少图。
    修法：下载时同步持久化元数据，或用 URL 哈希从文件名反查回原始 URL 重建元数据（文件命名 `组_哈希.jpg` 正是为此设计）。
23. **并发下载必须用 URL 内容哈希命名** —— 用列表长度派生文件名会撞名丢图；
    且查重/命名/落盘/追加要同临界区。
24. **搜图连接器 5 条一批最稳** —— 10 条必失败；整批失败要退避重试并逐条补跑。
25. **未校验的下载会存进 HTML 错误页** —— 批量下载后必须 PIL `Image.verify()` 全量校验。
26. **测地写 Python 里的 shift() 会把已移位数据覆盖** —— 必须 `np.pad` 后切片；
    自己写邻域差分时 3×3 padding 的 stop 索引要写成 `1+dy+H`（否则形状变成 H-1）。
27. **不能用 f-string 拼大段 CSS/JS** —— 花括号会炸；用纯模板 + `@@token@@` 占位符。
28. **base64 内嵌图不要加 loading="lazy"** —— 零网络收益，还会因解码时序让锚点落错位置；
    要稳定布局就设固定 CSS 尺寸或直接去掉 lazy。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 模板末尾若重复引用通用追加句里的 background / 纸感句，注意拼接后别让两个不同 hex 值的背景色同时出现在一条提示词里。发送前检查 background 与 hex 值，只保留一个目标背景色并统一纸感句。
- 人物占比建议写清「只到腰部的半身立绘，头顶到腰约占画面高度 55%」，避免只写百分比或只写半身导致全身入镜或人物缩得过小。
- 覆面巫女的面帘、彼岸花反翘花瓣等符号写明不透光材质与形状约束，降低被画成普通可爱巫女的概率。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
