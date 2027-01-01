# 二次元手书转译 · 重返金银岛（苏联 1988 动画《金银岛》）

> 把这套画风落到**动画作画**时要改三件事：排线、夸张度、节奏。
> 原片是单帧思维，动画是多帧思维。

---

## 1. 手书规格表（照抄）

| 项 | 本片原画 | 动画落地的值 | 理由 |
|---|---|---|---|
| 帧率 | 苏联电视电影 25fps | **12fps 二拍 / 三拍** | 这套造型帧成本高，二拍最稳 |
| 线重比 | 轮廓粗、内部细 | **2.5 : 1** | 轮廓承担识别，内部线只做结构 |
| 阴影阶数 | 硬边两阶 | **1–2 阶硬边** | 原片是两阶，动画省一阶做受光面 |
| 色板 | 六色（含底与轮廓） | **≤5 色** | 动画每帧要算色，少一色就省一遍 |
| 排线 | 全身/场景都可能带 | **只做选区**（木器、布纹、暗面） | 见 §2 |
| 高光 | 小硬块 | 同原片，不放大 | 放大就变塑料感 |
| 承重轴 | 前景夸张透视 | **每镜一条 30–45°** | 原片的船首斜角是轴 |

---

## 2. 排线在动画里会崩 —— 必须降级

单帧里的排线是"版画肌理"，连续帧里会变成**闪烁噪点**。

**改法**：

1. **限定对象**：只给木器、船舷、布纹褶皱、暗面，面部只给短胡茬线。
2. **限定镜头**：只在**静止或极缓推拉**的镜头里出现；有角色位移的镜头去掉排线。
3. **限定面积**：一镜里排线面积不超过画面 15%。
4. **降对比**：排线颜色用主色深版，不要用纯黑。

对应提示词追加：
```
minimal hatching only on wooden surfaces, limited to static shots,
no hatching on moving characters, no noisy texture
```

---

## 3. 夸张解剖在动画里会翻车

原片的静态造型可以很怪，但一让它动起来，变形会失控。

- **变形克制**：不要做大幅度 squash & stretch，这套造型靠**比例**不靠形变。
- **只做局部夸张**：走路时保持夸张步态（昂首挺胸），
  但不要让鼻子/下巴逐帧变形。
- **脸的表情走"呆"路线**：半闭眼睑 + 大嘴 + 固定微笑，
  这是本片的表演底色，别做成日漫式大情绪表情。
- **眼神是空的**：瞳孔小、眼白多，动画里保持"呆"，
  这是荒诞感的一半来源。

对应提示词追加：
```
restrained deformation, no exaggerated squash and stretch,
half-closed lazy eyes with small pupils, fixed wide grin
```

---

## 4. A 型提示词 → 赛璐璐作画提示词的改写规则

| 原 A 型写法 | 改成动画作画写法 |
|---|---|
| `dense short cross-hatching strokes on skin and wooden surfaces` | `minimal hatching on wooden surfaces only, no hatching on characters` |
| `flat saturated colour blocks` | `flat cel colour blocks, 2 tones maximum, hard terminator` |
| `heavy film grain` | `light film grain, keep line art crisp` |
| `anatomically exaggerated bulbous nose` | `caricature nose shape kept consistent across frames, no shape drift` |
| （无） | 加 `12fps animation, two poses per second` |
| （无） | 加 `consistent character model sheet, do not redesign between frames` |

---

## 5. 角色组怎么做

1. 先按 A 型出**一张三视图**（正/侧/背）作为模型基准 —— 这套片子本来就是电视动画，
   有设定稿逻辑。
2. 表情差分 6 张：固定微笑 / 得意 / 吃惊 / 谄媚 / 严肃 / 空呆。
   （本片的表情变化幅度很小，别做日漫式大跨度。）
3. 走位图：**昂首挺胸 + 大步**，是本片最强的动态符号；
   但只在角色组内部保留，不要连具体角色的走路姿势一起抄。
