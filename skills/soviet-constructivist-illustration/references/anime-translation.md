# 二次元手书转译规格

把苏联平面语法装进赛璐璐手绘生产。本文件只讲转译；通用风格参数见 `style-bible.md`。

---

## 1. 先解决冲突

苏联平面语言与赛璐璐上色的四项冲突，必须逐条处理，否则风格会互相抵消：

| 苏式平面语言 | 赛璐璐上色要求 | 处理 |
|---|---|---|
| 硬边、无渐变 | 平滑过渡的两段色 | **保留硬边** —— 这正是苏联写实的光逻辑 |
| 纯几何、无体积 | 角色要有体积 | 角色用 1–2 阶硬边阴影给体积；**背景用纯色块，不给体积** |
| 无光 | 需要打光 | 只给**一个方向**的硬边阴影，**不给高光点** |
| 印刷网点 | 赛璐璐是纯平涂 | 网点**只给背景与照片碎片**，角色用平涂 |

> 提示词里 `cel shading` 与 `flat vector` **不要同时出现**，模型只能二选一，结果不可控。
> 要硬边就写 `hard-edged 2-tone cel shading`。

---

## 2. 手书规格

| 项 | 规格 | 备注 |
|---|---|---|
| 帧率 | 12fps，二拍／三拍 | 关键帧上 ones（sakuga 帧），其余 twos／threes |
| 线条 | 外轮廓 : 结构 ≈ 2.5 : 1 | 允许 ±10% 手抖，别做成矢量完美线 |
| 阴影 | 硬边 1–2 阶 | 不用渐变、不用柔边 |
| 色板 | ≤ 5 色 + 强调色 ≤ 15% | 角色色与背景色共用同一套，不各开一套 |
| 构图 | 每镜一条 30°–45° 承重轴 | 背景美术先定轴，摄影跟着轴走 |
| 背景 | 色块 + 网点 + 招牌字 | 招牌走宝街式硬边字，不用圆体 |
| 颗粒 | 2–4% | 套印偏移只给背景层，角色轮廓保持干净 |

**线条沸腾（line boil）是手书的头号破绽**：连续帧的外轮廓必须基本吻合，允许位移不允许逐帧变形。
数字批量出图最容易出这个问题 —— 逐帧做背景动画时背景层要锁死，角色层单独处理。

---

## 3. 提示词改写示例

把一条 B 支（写实）提示词改到手书：

```
[媒介] hand-drawn anime cel, animation keyframe, clean lineart on paper texture, 1990s OVA
[技法] hard-edged 2-tone cel shading, bold varied line weight (outer contour roughly 2.5x
       internal lines), flat limited palette of vermilion red, ink black, cream, mustard yellow
       and industrial grey, 35-degree diagonal composition, background signage rendered as
       geometric colour blocks with halftone dots
[审美] Soviet constructivist graphic language inside anime production; Tekkonkinkreet street
       signage meets Akira poster geometry; heavy angular shapes; printed-poster grain
[氛围] 1980s Eastern Bloc retro-futurism, printed-poster grain, optimistic industrial mood
[负向] 3d render, gradient shadow, soft airbrush, glossy, photorealistic skin, chibi moe eyes,
       corporate clean vector, neon, modern electronics
```

对照改写要点：

| 原（平面/写实） | 改（手书） |
|---|---|
| `oil painting` | `hand-drawn anime cel, animation keyframe` |
| `academic realism, rounded monumental figures` | `hard-edged 2-tone cel shading, bold varied line weight` |
| `flat vector print` | 删掉，换 `cel shading`（二选一） |
| `dramatic single hard key light` | `single direction hard-edged shadow, no highlight spots` |
| `photomontage` | `halftone dot shading on background elements only` |

---

## 4. 生产资产清单

做一段手书要准备的东西，缺一项风格就会散：

1. **风格锚图** —— 一张定了色板与质感的定稿，后面所有资产向它对齐
2. **色板卡** —— hex + 颜色名 + 面积占比，角色与背景共用
3. **角色设定表** —— 正面／四分之三侧／侧面／背面／表情表，角色描述逐字复制
4. **背景 3 张** —— 每张先定 30–45° 承重轴，招牌与色块为主体
5. **构图轴草案** —— 每镜一条轴，摄影据此定机位
6. **线稿规范表** —— 线重比例、阴影阶数、允许抖动范围

---

## 5. 已验证的转译样本

对照原作看比看模仿图快：

| 作品 | 年份 | 重点看 |
|---|---|---|
| 《黑魔 M-66》 | 1987 | 片头题字字形与画面轴线的关系；照片被硬切成几何块的剪法 |
| 《阿基拉》 | 1988 | 街头海报墙；红色在暗蓝环境里的占比；大面积硬边平涂 |
| 《攻壳机动队 2 INNOCENCE》 | 1995 | 低饱和场景里唯一暖色的位置；背景色块如何切碎写实摄影 |
| 《铁人 28 号 / TEKKONKINKREET》 | 2006 | 招牌与建筑上那些手写体、贴纸感的图形语言；黑白角色与彩色环境的对比 |
| 《死亡代理人 ERGO PROXY》 | 2006 | 城市天际线的几何秩序；全息广告牌上有限色板的使用方式 |
| 《Strike Witches》 | 2016 | logo 字体与红色占比；背景里苏联建筑的还原精度 |

---

## 6. 排期（10 秒样片倒推）

| 周 | 产出 |
|---|---|
| W1 | 三分支样张各 3 张 + 风格圣经定稿（闸口一：分支与色板锁定） |
| W2 | 主角设定表 5 张 + 色板卡 |
| W3 | 背景 3 张，每张先定承重轴 |
| W4 | 关键帧 6 张（对角构图 + 硬边阴影 + 平涂色板） |
| W5 | 样片 10 秒（12fps 二/三拍，含 1 个 sakuga 帧） |
