# 坑清单 · 浮世绘 / 日本画

> 每条都是出片时踩出来的，按症状反查。

---

## 1. 「古风滤镜」不是浮世绘

**症状**：低饱和 + 描边 + 飞白 + 飘带 + 灯笼。
**原因**：模型把「浮世绘」当成「东亚古风」的同义词。
**解法**：写工艺不写风格——`printed rather than painted`、`one flat colour per area`、
`black keyblock outline`。装饰符号（灯笼、飘带、书法）**只是符号堆砌，不构成风格**。

## 2. 投影一加就垮

**症状**：画面出现明确落影，或暗部变成柔和的体积渐变。
**原因**：模型默认给「日式」加投影。
**解法**：`no cast shadows, no drop shadows, no soft shadow`。
浮世绘的体积感是**用色块假装出来的**——阴影要写成色块，不要写成影子。

## 3. 人物比例不能照抄

**症状**：角色变成「古装大头娃娃」，头身比和脸型都偏古典。
**原因**：学浮世绘时连造型一起抄了。
**解法**：只借姿态、构图、褶皱走向；角色比例保持现代。
B 型必须写 `modern anime character proportions, contemporary face design`。

## 4. 留白会被模型填满

**症状**：画面被塞满，没有呼吸感。
**原因**：模型天生爱填满画面。
**解法**：写排除句 + **把留白写成数字**：
`at least 40 percent of the canvas is empty warm paper, no busy background`。

## 5. 线稿密度不能照搬

**症状**：缩小后细节糊成一团。
**原因**：木版画是印刷品，线条缩小仍清晰；动画帧缩小 + 运动后会糊。
**解法**：搬到手书一律**减半**，优先保留轮廓线、褶皱线、发际线。

## 6. 颜色不是越多越好

**症状**：画面很热闹但没有版画感。
**原因**：木版一色一块，真实浮世绘常用色**三到五种**，其中大半是纸色和中性色。
**解法**：只给 `indigo blue and vermilion red as the only chromatic accents`，其余压成灰。

## 7. bokashi 要克制

**症状**：天空/背景到处是渐变，版画感全无。
**原因**：模型理解「渐变」是「高级」的。
**解法**：`one hand-wiped bokashi gradient in the sky` —— **指明位置且只给一处**。

## 8. 主色写错：靛蓝不是主色

**症状**：出图大片靛蓝，像「蓝调浮世绘」，跟原作的暖米黄完全不是一回事。
**原因**：凭印象写「靛蓝做主梁」。**实测：靛蓝只占 0.3%-9.2%。**
**解法**：写 `warm ochre and muted grey-brown dominant palette with small indigo blue accents`。
靛蓝是**冷部点缀**，朱红是**重点色点缀**，主色是纸底和中性色。

## 9. 追求「大平涂」是错的

**症状**：为了让画面「平」，把整片颜色涂成绝对纯色，结果像矢量图不像版画。
**原因**：凭印象以为浮世绘是大平涂。**实测平涂率只有 0.047-0.145。**
**解法**：原作是**多色块 + 块内细微浓淡**（木纹与印痕造成的）。
要的是**色块边界硬**，不是**块内绝对纯色**。

## 10. 投影：只写 no cast shadow gradients 不够

**实测**：B1 样张写了 `no cast shadow gradients`，**角色脚下仍然有投影**。
**解法**：必须写 `no cast shadows, no drop shadows`，角色类出片要专门再强调一次。

## 11. seedream 会出白边

**实测**：A2 白边 70.3%、B1 白边 65.5%，A1/C1 几乎为 0。
**解法**：出片后检查白边比例，必要时裁掉。

## 8. 本机环境坑

- **Commons 图床限流**：`upload.wikimedia.org` 在本机共享 IP 下频繁 429，
  `thumb.wikimedia.org` 更慢（30s 超时）。可行的只有 API 主机 + 缩略图 URL，
  且必须限速（API 锁 0.5s + 下载并发 <=6）。
- **`titles=` 拼 40 个文件名会 414**：改用 `generator=categorymembers` + `prop=imageinfo`。
- **`Category:Works by X` 是元数据小分类**：广重只有 1 个文件、丰国 0 个；必须用主分类。
- **分类里混着西方画与书籍扫描件**：靠 `artist` 字段 + `LicenseShortName` 过滤。
- **变音符分类名易空**：`Category:Kano school` 空，`Category:Kano school painters` 有；
  `Category:Sakai Hoitsu` 空，`Category:Sakai Hoitsu school` 有。**空分类先探名再采。**
- **春画占比不低**：`Category:Woodblock prints of the Edo period` 200 张里 30 张是情色画，
  `Category:Utagawa Kuniyoshi` 106 张里 8 张。**必须硬过滤词表。**
- **sakugabooru 图床本机不可达**：`file_url`/`sample_url`/`preview_url` 全部超时，
  和风动画生产画面这一组本轮未能采到。
