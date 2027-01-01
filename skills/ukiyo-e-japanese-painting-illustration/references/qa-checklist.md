# QA 验收表 · 浮世绘 / 日本画

> 数值只报警，不判定。**判定靠人眼**。
> 基线来自 258 张公有领域原作实测。

---

## 1. 出片前审词闸口（不出片就能拦掉 70% 的废图）

- [ ] **分型只有一支**（A/B/C/D/E 没混写）
- [ ] 负向里有 `no cast shadows`（**最关键的一条**）
- [ ] 负向里有 `no linear perspective`
- [ ] 正文写了 `flat colour areas` 或 `flat painted`
- [ ] 正文写了 `printed rather than painted`（防「画出来的东亚风景」）
- [ ] 正文写了 `black keyblock outline` 或 `continuous outline`
- [ ] 正文写了 `washi paper texture`（纸底是灵魂）
- [ ] 颜色写的是 **warm ochre and muted grey-brown dominant**（不是大面积靛蓝！）
- [ ] 靛蓝与朱红都写成 **small accent**
- [ ] B 型加了 `modern anime character proportions`
- [ ] 有 `no text, no letters, no watermark`（伪文字高发）
- [ ] 有 `no airbrush / no bloom / no soft gradient`

## 2. 人眼 QA 表（逐项打勾，每项要能指出来）

| # | 检查项 | 判定方式 | 不过怎么办 |
|---|---|---|---|
| 1 | 有没有投影 | 找画面里明确的落影 | 加 `no cast shadows` 重出 |
| 2 | 是不是平涂 | 同一色块内颜色是否恒定 | 加 `flat colour areas, no gradients` |
| 3 | 轮廓线是否连续 | 沿角色外轮廓走一圈 | 加 `continuous unbroken keyblock outline` |
| 4 | 纸底在不在 | 大面积是否读得出暖白 | 加 `visible washi paper texture` |
| 5 | 渐变是不是只有一处 | 数渐变区域的数量 | 减到一处（通常天空或水） |
| 6 | 颜色数是否超 | 5bit 色数 vs 基线 1005.992 | 减强调色 |
| 7 | 饱和是否过高 | sat_med vs 基线 0.247 | 压 `low saturation`，删饱和色词 |
| 8 | 朱红是否铺满 | vermilion_ratio vs 基线 0.025 | 把红收回到一个点 |
| 9 | 有没有透视 | 地平线上的平行线是否汇聚 | 加 `no linear perspective` |
| 10 | 角色脸是否变古装 | 头身比与脸型 | 加 `modern anime character proportions` |
| 11 | 线条是否过密 | 边缘密度 vs 基线 9.073 | 减细节，只留轮廓/褶皱/发际 |
| 12 | 是否像泛亚洲风 | 有无飘带/灯笼/毛笔字堆砌 | 删掉这些符号 |
| 13 | 有无伪文字 | 招牌/标题块/背景都要看 | 加 `no text` 重出 |
| 14 | 有无现代 CG 感 | 看反射/材质/景深 | 加 `no modern CGI, no glossy 3d` |
| 15 | **有没有白边** | 看画面四边有没有纯白空框 | seedream 常出白边，需后处理裁掉 |

## 3. 指标偏离时的调参方向

| 症状 | 实测表现 | 改法 |
|---|---|---|
| **太艳了** | sat_med > 0.30 | 加 `desaturated palette`，删饱和色词 |
| **太灰了** | sat_med < 0.08 | 检查是不是把素描稿当目标；加固有色词 |
| **有投影** | 暗部有明确落影形状 | 强化 `no cast shadows, no drop shadows` |
| **是厚涂不是版画** | 平涂率低、渐变多 | 加 `printed rather than painted, flat colour areas` |
| **靛蓝铺满** | 画面大片冷蓝 | 改 `warm ochre and muted grey-brown dominant palette with small indigo accents` |
| **白边** | 画面四周纯白空框 | 后处理裁掉（seedream 1440 方形常见） |
| **像日本风景画** | 有地平线汇聚 | 加 `high viewpoint, no linear perspective` |
| **像泛亚洲风** | 出现飘带/灯笼/书法 | 删这些符号，只留结构描述 |
| **纸底不见了** | 画面发冷发灰 | 加 `warm washi paper texture showing through` |
| **红铺满** | vermilion_ratio 远超基线 | 把红收回到一个点 |
| **角色脸古装** | 脸型偏古典 | 加 `modern anime character proportions, contemporary face design` |
| **细节糊** | 边缘密度远超基线 | 减细节，只保留三类线 |
