---
name: marionette-puppet-illustration
description: >-
  用 AI 生成木偶戏 / 提线傀儡（marionette、string puppet、puppet theatre、影子戏/皮影、杖头木偶、手偶）风格的插画、背景美术、角色立绘与转译稿，并把这套「被线吊着的身体」的视觉语法转译成二次元手书的可执行规格（线的走法、关节转轴、硬边阴影、小硬点高光、追光与影子方向、镂空纹样、配色卡）。当用户提到 木偶戏、提线傀儡、提线木偶、marionette、string puppet、puppet theatre、布袋偶、手偶、皮影戏、影子戏、wayang、文楽、bunraku、傀儡戏，或要为这些题材写提示词、风格圣经、配色与线稿参数、风格一致性检查、把木偶题材落到动画作画时使用。Do NOT use for: 一般日系二次元／人像（改用 cel-gits-citypop-illustration）；苏联风（soviet-constructivist-illustration）；千禧年 Y2K（y2k-internet-illustration）。
---

# 木偶戏 × 二次元手书 出片

## 这个 skill 解决什么

木偶戏题材的视觉语言跟其他题材不一样，差别在三点：

| 差别 | 含义 | 出片时怎么用 |
|---|---|---|
| **动作不是肌肉做的，是线做的** | 姿态由线的松紧决定，不由肢体动作决定 | 提示词里必须写「线落到哪里」，否则模型只画一个悬空木偶 |
| **质感不是布料做的，是车削木做的** | 木纹、销钉、剥漆、绳结 | 写 `carved wood`、`pegged joints`、`visible strings` 四件套 |
| **光不是环境光，是一束追光做的** | 硬边光锥 + 拉长压扁的影子 | 写光位与影子方向，别写「cinematic lighting」 |

**学习顺序固定为：结构 → 高光形状 → 好看。**

---

## 最重要的四条（违反基本就白出）

1. **必须点名真实物件**，抽象词会被模型自己发明形状。
   `magical puppet` → 布娃娃或幽灵。必须写 `hand-painted wooden marionette`、
   `carved wooden limbs with visible pegged joints`、`control bar`。
2. **线要写全，否则会被丢掉**。
   `thin cotton strings running from her wrists, shoulders and head up out of the top of the frame` ——
   连「线出框」都要写出来。
3. **阴影是独立一层，硬转折，冷暗部**。
   `hard shadow terminator line, two discrete shadow steps, no third step` +
   `shadows are cool blue-violet only inside the shadow shapes, the base local color of every surface stays its own color`
   + `do not tint the whole scene blue`。不写后半句会通体蓝紫。
4. **高光先定形状再定颜色**。赛璐璐＝小而硬的点/斜切块；AI 默认＝大面积柔镜面。
   必写 `small hard-edged highlight chips, each smaller than a fingernail, no mirror-like sheen`，
   并给数量位置 `exactly four small hard-edged highlight chips on the puppet's shoulder and the wooden joints`。

---

## 提示词四段式（少一段就被现代默认值补上）

```
① 媒介 + 技法    medium + technique
② 审美           aesthetic reference（含年代锚点：1990s Japanese TV animation）
③ 氛围           atmosphere
④ 硬性要求 + 负向  hard requirements + negatives
⑤ 尾部纸感三件套  ink misregistration, paper grain, visible halftone dots, slight color bleed
```

**背景写成独立字段**：`background: flat solid #EFE9DE, no gradient, no vignette`
（塞进 negative 无效）。但注意：主体里写「in an empty theatre」时模型仍会画满背景 ——
主体描述里不要出现会被展开成场景的词。

**永远要写的负向块**：禁渐变柔光 / 禁灰暗部 / 禁现代渲染 / **禁伪文字** / 禁标志 / 禁镜面高光。

---

## 三支分型（只能选一支，混写必退化成现代插画）

| 分型 | 做什么 | 年代锚点词 |
|---|---|---|
| **M1 提线木偶角色** | 角色立绘、半身像、单人 | `1990s Japanese TV animation character cel` |
| **M2 剧场背景美术** | 台口、幕布、后台、观众席 | `1990s Japanese TV animation background art` |
| **M3 皮影剪影** | 背光屏上的镂空剪影 | `pierced leather shadow puppet` |

混写实测退化成现代霓虹插画（同赛璐璐支线：flat 5.3% vs 正确 20–45%）。

---

## 快速工作流

```
① 选分型（M1 / M2 / M3）
② 写死线的落点 / 光源方向
③ 装配四段式提示词
④ ◆ 闸口1：出片前审词（物件点名了吗？线写全了吗？负向够吗？背景是独立字段吗？）
⑤ 批量出片（单批 ≤ 8，2K）
⑥ 实测体检（11 项像素指标 vs 分组基线）
⑦ ◆ 闸口2：人眼过 QA 五维表（数值只报警，不判定）
⑧ 一次只改一个变量，返工记 v1→v2
```

---

## 出片工具

```bash
image-gen-tool generate_image --args-file req.json
# req.json = {"requests":[{"prompt":"...","aspect_ratio":"16:9","resolution":"2K","output_file":"a.jpg"}]}
# 成功后：image-gen-tool get_asset_url <node_id> → curl 下载
```

---

## 交付前的硬性自检

- [ ] 是**木偶**不是布娃娃（carved wood + pegged joints + visible strings + stiff posture 四件套齐）
- [ ] **线可见**，且写明出框
- [ ] 没有伪文字 / 伪汉字（招牌、标题块都要看）
- [ ] 高光是**小硬点**不是柔镜面
- [ ] 阴影边界是硬转折，不是渐变
- [ ] 固有色没被冷色污染（别通体蓝紫）
- [ ] 背景没有糊成噪点
- [ ] 画面边缘有颗粒与套印偏移

---

## 参考资料

| 文件 | 内容 |
|---|---|
| `references/style-bible.md` | 色板（实测 k-means）、线/关节/阴影/高光/光位规则、手绘转译表 |
| `references/prompt-library.md` | 3 套完整模板 + 现代对照组（负向反写）+ 负向词库 |
| `references/qa-checklist.md` | QA 五维评分表 + 11 项指标定义 + 分组基线 |
| `references/pitfalls.md` | 12 条坑（全部来自本轮实跑，含抓图侧） |

外部参考板、原图包与实测样张未随本包附带，参考样本请自行准备。
