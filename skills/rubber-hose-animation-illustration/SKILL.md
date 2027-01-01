---
name: rubber-hose-animation-illustration
description: >-
  用 AI 生成上世纪动画 / 橡皮管动画（rubber hose）风格的插画、角色立绘、背景美术与分镜，
  并把这套 1920s-30s 视觉语法转译成二次元手书的可执行规格（无关节肢体、饼眼、黑鼻、白手套、
  圆手圆脚、形变幅度、硬边色块、色数上限、背景信息密度）。
  Use this skill when the user asks to 生成/画 橡皮管动画、rubber hose、上世纪动画风格、
  1930s cartoon、1920s cartoon、弗莱姆线、inkblot、菲利克斯猫、Felix the Cat、奥斯华、
  Oswald、贝蒂娃娃、Betty Boop、大力水手、Popeye、墨水点动画、teacup head 茶杯头风格，
  或要为这些风格写提示词、风格圣经、配色、造型骨架与质检表，或要把橡皮管造型迁到二次元手书。
  本 skill 的参数全部来自 150 张参考图 + 82 帧动作序列的本地像素实测，不是文献引用。
---

# 橡皮管动画出片（上世纪动画 / Rubber Hose）

## 这个 skill 解决什么

上世纪动画（橡皮管）不是"复古滤镜"，是一套**可拆解的造型与动作语法**。
AI 对 "1930s cartoon" 的默认理解是**棕褐色调 + 老照片质感**，这两样都不是风格本质。

本 skill 把风格拆成三层，让提示词能精确命中：

| 层 | 负责 | 关键抓手 |
|---|---|---|
| 造型层 | 角色长什么样 | 无关节肢体 · 饼眼 · 黑鼻 · 白手套 · 圆手圆脚 |
| 动作层 | 角色怎么动 | 拉伸沿轴向 · 压缩垂直轴向 · 省略预备与跟随 |
| 工艺层 | 画面怎么上色 | 硬边色块 · 色数 ≤ 5 · 渐变只给天空 · 背景低密度 |

## 最重要的三条（违反了基本就白出）

1. **肢体必须真的无关节**。这是橡皮管与一切现代卡通的分水岭。
   必写：`jointless noodle limbs with no elbows and no knees, bending like soft rubber tubing`。
   不写，AI 一定给你画一个"关节正常但有点夸张"的普通卡通角色。

2. **饼眼 + 黑鼻 + 白手套三件套必须一起写**。缺一个就退化成通用卡通。
   必写：`pie eyes, a solid round black nose, white four-finger gloves`。
   **白手套是工艺需求不是装饰**：黑色身体上画白手，动画师不必逐帧重画手部就能看清动作。

3. **要彩色就明说，别指望它懂**。早期橡皮管是**近乎无彩**的（实测 B/C 组饱和度中位仅
   0.058 / 0.078），色彩是弗莱舍与迪士尼彩色期才进来的。
   要传统黑白版：`flat monochrome, high contrast black and white, no color`。
   要彩色版：`flat color blocks with hard-edged two-step shading, limited palette of 4 colors`，
   **并且必须写 `no sepia, no aged photo tone`**，否则必跑棕调。

## 提示词五段式（少一段就被默认值补上）

```
① 媒介 + 年代锚点   medium + era anchor
② 造型骨架          the five-piece skeleton（见 style-bible）
③ 动作意图          action intent + squash/stretch 方向
④ 工艺与色板        flat color blocks / 色数 / 阴影阶调 / 渐变禁区
⑤ 负向 + 纸感尾巴   negatives + film grain tail
```

**背景写成独立字段**：`background: flat solid cream, no gradient, no vignette, simplified shapes`
（塞进 negative 无效，模型会照做）。

**永远要写的负向**：`realistic anatomy, visible elbows and knees, detailed fingers,
3d render, soft shading, gradient, sepia tone, aged photo, photorealistic, lens flare`。

## 快速工作流

```
① 选变体（传统黑白 / 彩色赛璐璐 / 当代复兴）
② 抄造型五件套 + 指定 squash/stretch 方向
③ 装配五段式提示词
④ ◆ 闸口1：出片前审词（五件套齐吗？负向有没有禁 sepia？背景是不是独立字段？）
⑤ 批量出片（单批 ≤ 8，2K）
⑥ 实测体检（11 项像素指标 vs 分组基线，见 qa-checklist）
⑦ ◆ 闸口2：人眼过 QA 表（数值只报警，不判定）
⑧ 一次只改一个变量，返工记 v1→v2→v3
```

## 出片工具

以下命令仅为通用占位示例，请把 `image-gen-tool` 换成你自己的图像生成工具或 API 客户端：

```bash
image-gen-tool generate_image --args-file req.json
# req.json = {"requests":[{"prompt":"...","aspect_ratio":"16:9","resolution":"2K","output_file":"x.jpg"}]}
# 成功后：用你自己的工具查询产物下载 URL 并 curl 下载到本地
```

## 交付前的硬性自检

- [ ] 肘膝位置看不到关节折角（看轮廓线，不是看暗示）
- [ ] 眼睛是饼眼（全黑 + 一道白切口），不是普通卡通的豆豆眼
- [ ] 鼻子是实心黑圆点，不是褐色小球
- [ ] 手是纯白四指套，没被阴影染灰
- [ ] 色数 ≤ 5，阴影是硬边两块
- [ ] 没有棕褐色调（除非你要的就是黑白版）
- [ ] 形变方向与动作意图一致（拉伸沿肢体轴向）

## 参考资料

| 文件 | 内容 |
|---|---|
| `references/style-bible.md` | 造型五件套、9 组实测色板、分组基线指标、转译表 |
| `references/prompt-library.md` | 3 套完整模板 + 负向词库 + 变体选择表 |
| `references/qa-checklist.md` | QA 评分表 + 11 项指标定义 + 分组阈值参考线 |
| `references/pitfalls.md` | 踩过的坑（Commons 采集实战 + 风格误读） |

配套外部规划书、参考板与动作序列素材未随包附带，参考样本请自行准备。

