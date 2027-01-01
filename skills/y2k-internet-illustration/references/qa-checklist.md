# QA 五维评分表 · Y2K / 早期互联网

每项 0–2 分。**总分 ≥ 8 且无单项为 0** 才能进交付。

---

## 评分表

| 维度 | 0 分 | 1 分 | 2 分 |
|---|---|---|---|
| **年代正确性** | 明显现代（大圆角卡片、紫蓝渐变、柔和投影、响应式栅格） | 混进现代元素但整体成立 | 一眼是 1999 |
| **材质还原度** | 铬/全息/透明该硬边的地方糊了 | 部分对 | 色停、硬边、双线轮廓全对 |
| **栅格与像素** | 像素图有抗锯齿、尺寸乱 | 尺寸对像素糙 | 88×31、≤16 色、无 AA、平铺四方连续 |
| **手绘/印刷感** | 太干净、太 AI | 有纹理但假 | 有网点、错版、纸纹、油墨不匀 |
| **信息可读性** | 结构混乱 | 能看出意图 | 版式清晰、层次分明 |

**附加硬性项**（任一不满足直接返工，不进评分）
- 出现了可读的乱码英文大字（应留白后期加）
- 出现了现代物件（笔记本、触屏、扁平图标、无边框大卡片）
- 人像皮肤出现大面积柔和喷笔渐变（C 支）
- 硬边色块内部出现虹彩晕或柔光渗出（应为单色纯块）

**取色实测法**（比肉眼判分可靠）
- 硬边色块：抽每块中心区取色，纯色像素占比应 > 90%
- 链接蓝：指定 `#0000EE` 时成图常落在 ≈`#010088`，属印刷做旧正常偏差，**以实测为准，不要为追 hex 返工**
- 比对色值时一律取色实测，不信提示词里的 hex、不信记忆

---

## 返工决策树

**不要无脑堆负向词，也不要直接重摇同一提示词。** 按症状定位：

| 症状 | 根因 | 改法 |
|---|---|---|
| 整体像 2020 年代设计 | 负向词太笼统 | 把 `no modern` 换成具体禁用项：`no rounded corners, no soft shadow, no card grid, no responsive layout` |
| 铬字/全息糊成彩虹 | 没锁硬边 | 加 `posterized, hard-edged color zones, no smooth blend`，并把负向里的 `no smooth gradient rainbow` 提前到正向描述附近 |
| 透明塑料变成抽象形状 | 主体词太抽象 | 点名真实物件 + `internal parts visible through the shell` + 换媒介词为 `airbrushed product illustration` |
| 像素表像"桌上的一张纸" | 缺视角约束 | 加 `flat front-facing orthographic view, sheet fills the entire frame, no perspective, no paper edges` |
| 皮肤软渐变 | AI 默认审美 | 加 `flat two tone skin with a hard shadow boundary, no gradient inside the shadow` |
| 背景有渐变/暗角 | 背景塞进负向词无效 | 把背景写成独立字段：`background: flat solid #F4F0E6, no gradient, no vignette` |
| 画面太空、没信息 | 道具不足 | 补**带数量的道具清单**：`three identical 88x31 badges in a vertical column, a visitor counter box, a row of five beveled buttons` |
| 风格正确但太"干净" | 缺印刷感 | 补尾巴 `ink misregistration, paper grain, visible halftone dots`，或降低 resolution 让网点更粗 |
| 标题字拼写错 | AI 文字不可控 | 改成"标题区域留白"：`the title area left deliberately empty for clean lettering`，真字后期加 |
| 系列图彼此不一致 | 批量时改了模板 | 恢复同一模板，只换主体句；重跑偏差的那张，不重跑整批 |

---

## 跨图一致性检查（一组图必查）

- [ ] **色板一致**：同一组里主色不超过 5 个，跨图主色不换
- [ ] **栅格一致**：徽章都 88×31、≤16 色；平铺底纹四方连续
- [ ] **道具同款**：同一个物件（CRT、扭蛋机、翻盖机）在各图里造型一致
- [ ] **标题字一致**：写法、描边宽度、位置统一
- [ ] **线条与层数一致**：C 支所有图的上色层数相同（3 层还是 4 层不能混）
- [ ] **媒介一致**：不能一张印刷卡纸、一张 3D 渲染

---

## 交付前检查

- [ ] 每张都过了 5 维评分，总分 ≥ 8
- [ ] 文字已后期处理，或明确标注"文字待补"
- [ ] 生成记录已保存（提示词 + 参数），方便复用
- [ ] 已说明风格来源与使用范围：风格可学，**不得直接复用他人原图**；生成物建议加网点/错版做原创化处理
