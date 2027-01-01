---
name: cel-gits-citypop-illustration
description: >-
  用 AI 生成赛璐璐（cel）/ 攻壳机动队 / City Pop 复古风 的插画、背景美术、角色立绘与唱片封面，
  并把这三套视觉语法转译成二次元手书的可执行规格（阴影阶调、高光形状、冷暗部色相、渐变禁区、
  背景信息密度、色板结构）。
  Use this skill when the user asks to 生成/画 赛璐璐、赛璐璐原画、cel animation、cel shading、
  攻壳机动队、Ghost in the Shell、City Pop、城市 pop、80 年代日式赛璐璐、OVA 背景美术、
  唱片封面风格、二次元手书转译，或要为这些风格写提示词、风格圣经、配色与质检表。
  本 skill 的参数全部来自 534 张参考图 + 15 张实跑样张的本地像素实测，不是文献引用。
---

# 赛璐璐 × 攻壳机动队 × City Pop 出片

## 这个 skill 解决什么

三种风格不是三个独立风格，是一条生产链的三段：

| 段 | 负责 | 分型 |
|---|---|---|
| 工艺段 | 颜色怎么分层、阴影怎么落 | A 赛璐璐原画 |
| 光与场景段 | 光源怎么打、暗部去哪、背景怎么排 | B 攻壳机动队 |
| 色温与表面段 | 暖冷怎么对、金属怎么不发闷、高光什么形状 | C City Pop |

**三支只能选一支，混写必退化成现代插画**（实测：混写对照平涂率 5.3%，正确提示词 20–45%）。

## 最重要的三条（违反了基本就白出）

1. **高光先定形状再定颜色**。赛璐璐＝小而硬的点/斜切块；AI 默认＝大面积柔镜面。
   必写：`small hard-edged highlight chips, no mirror-like sheen`。要出得来还得给数量与位置：
   `exactly four small hard-edged highlight chips on the water tank rim`。
2. **阴影必须是独立的一层、硬转折、冷暗部**。必写：`hard shadow terminator line, two discrete shadow steps` +
   `shadows are cool blue-violet only inside the shadow shapes, the base local color of every surface stays its own color`。
   不写后半句会通体蓝紫（实测 coolsh 90.4%，真实参考图只有 3–18%）。
3. **渐变只给天空与海面**，且天空最好写成硬边色带（实测：改色带后平涂率 17.4% → 43.4%）。

## 提示词四段式（少一段就被现代默认值补上）

```
① 媒介 + 技法    medium + technique
② 审美           aesthetic reference（含年代锚点：1990s Japanese TV animation / 1995 anime film / 1980s pop sleeve）
③ 氛围           atmosphere
④ 硬性要求 + 负向  hard requirements + negatives
⑤ 尾部纸感三件套  ink misregistration, paper grain, visible halftone dots, slight color bleed
```

**背景写成独立字段**：`background: flat solid #F4F0E6, no gradient, no vignette`
（塞进 negative 无效，模型会照做）。

**永远要写的负向块**：禁渐变柔光 / 禁灰暗部 / 禁现代渲染 / **禁伪文字** / 禁标志 / 禁镜面高光。

## 快速工作流

```
① 选分型（A/B/C）
② 写死光源方向与色温对位
③ 装配四段式提示词
④ ◆ 闸口1：出片前审词（媒介词在不在？负向够不够？背景是不是独立字段？）
⑤ 批量出片（单批 ≤ 8，2K）
⑥ 实测体检（11 项像素指标 vs 分组基线）
⑦ ◆ 闸口2：人眼过 QA 五维表（数值只报警，不判定）
⑧ 一次只改一个变量，返工记 v1→v2→v3
```

## 出片工具

```bash
image-gen-tool generate_image --args-file req.json
# req.json = {"requests":[{"prompt":"...","aspect_ratio":"16:9","resolution":"2K","output_file":"x.jpg"}]}
# 成功后：image-gen-tool get_asset_url <node_id> → curl 下载
```

## 交付前的硬性自检

- [ ] 没有伪文字/伪汉字（标题块、招牌都要看）
- [ ] 高光是小硬点，不是柔镜面
- [ ] 阴影边界是硬转折，不是渐变
- [ ] 固有色没被冷色污染
- [ ] 背景没有糊成噪点
- [ ] 画面边缘有颗粒与套印偏移

## 参考资料

| 文件 | 内容 |
|---|---|
| `references/style-bible.md` | 色板（实测 k-means）、阴影/高光/渐变/密度规则、手绘转译表 |
| `references/prompt-library.md` | 3 套完整模板 + 负向词库 + 分型选择表 |
| `references/qa-checklist.md` | QA 五维评分表 + 11 项指标定义 + 阈值参考线 |
| `references/pitfalls.md` | 15 条坑（全部来自实跑，含 v1→v2→v3 修正链） |

外部参考板、原图包与实测样张未随本包附带，参考样本请自行准备。
