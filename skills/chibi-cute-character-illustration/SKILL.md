---
name: chibi-cute-character-illustration
description: >-
  用 AI 生成可爱小人（Q 版 / chibi / 超级变形 / 大头娃娃 / 萌系吉祥物）画风的二次元手书插画、
  角色立绘、头像、表情差分、Q 版场景与线稿底本，并把「可爱」翻译成可执行的参数与提示词。
  Use this skill when the user asks to 生成/画 Q版、chibi、ちびキャラ、超级变形、super-deformed、
  大头娃娃、SD 角色、萌系小人、萌系吉祥物、Q版立绘、Q版头像、Q版表情差分、Q版场景、
  手绘萌系角色，或要为这种画风写提示词、配色规格、头身比规范与质检表，
  或要把二次元手书转成 Q 版、把 Q 版当线稿底本再上色。
  本 skill 的参数全部来自 129 张通过视觉模型复核的参考图本地像素实测，不是文献引用。
---

# 可爱小人（Q 版 chibi）出片

## 这个 skill 解决什么

模型对「可爱」的理解默认是**幼儿向的圆润卡通**：大头、圆脸、腮红、高饱和糖果色、
外加一堆装饰星星和闪光。这种东西**不可爱，只是萌**——它没有角色、没有结构、也没有画风。

实测 129 张真正的 Q 版小人图，可爱来自三件很具体的事：

1. **头身比压到 2.0~2.5 头身**（不是 1.5 也不是 3.5）；
2. **眼睛占脸高 35%~45%**，上眼睑压住虹膜上缘；
3. **低彩度 + 明确的明暗分区**——主体彩度中位只有 **0.21**，可爱靠明度差撑，不靠鲜艳。

其余（腮红、星星、闪光）全是修饰，加多了反而降格。

## 最重要的四条（违反了基本就白出）

1. **必须写头身比数字**：`2.4 head-tall proportions, head about 40 percent of body height`。
   只写 "chibi" 模型会给 3~4 头身的普通萌系；不给数字它就自由发挥。
2. **必须写 `eyes occupying about 40 percent of face height`**。
   眼睛一小，"可爱"立刻掉一半——这是最常见的返工点。
3. **必须写 `muted low-saturation palette`**。
   模型默认给高饱和糖果色（实测参考图主体彩度中位仅 0.21，p90 才 0.50）。
4. **嘴巴只给 1~2 笔**：`a minimal mouth drawn with one short stroke`。
   写了 "detailed face" / "expressive mouth" 模型就会给你画嘴唇和鼻孔。

## 实测基线（129 张复核参考图，主体像素口径）

> 主体像素口径 = 只统计 `val<0.93` 的非白像素。全图中位数会被大白底吃掉，不能用。

| 指标 | 实测中位 | 含义 |
|---|---|---|
| 头身比 | **2.2 头身**（p10 1.5 / p90 2.5） | 主线区间 |
| 主体彩度 | **0.21**（p90 0.50） | 低饱和是常态 |
| 主体明度 | **0.75** | 整体亮，靠明度差撑结构 |
| 暗部占比 | **11.5%**（p90 70%） | 分软萌 / 暗黑萌 / 线稿三档 |
| 边缘密度 | **8.3** | 描边量比想象中少 |
| 高光面积 | **7.5%** | 暗黑萌档必须 < 3% |
| 白底占比 | **39%** | 差分组必须统一白底 |

上色方式分布：**赛璐璐平涂 74%**、线稿 9%、水彩 2%、厚涂 3%、其余为混合。

## 七支分型（先选型，别混写）

| 型 | 名字 | 头身比 | 彩度 | 暗部 | 边密度 | 干什么用 |
|---|---|---|---|---|---|---|
| **A** | Q 版全身立绘 | 2.4 | 0.20 | 21% | 9.0 | 角色主立绘 |
| **B** | 大头娃娃脸部 | 2.0 | 0.33 | 15% | 4.7 | 头像、贴纸 |
| **C** | 手绘淡彩质感 | 2.3 | 0.18 | 3.7% | 8.6 | **手书感来源** |
| **D** | Q 版场景插画 | 2.25 | 0.18 | 2.9% | 9.9 | 短片背景、绘本 |
| **E** | 表情差分 | 2.0 | 0.24 | 18% | 13.3 | 一套动作 / 表情库 |
| **F** | 萌系吉祥物 | 1.0 | 0.28 | 7.1% | 4.6 | 符号化角色、图标 |
| **G** | 线稿底本 | 2.5 | 0.18 | 45% | 7.5 | **描线底本，先线后色** |

> **本 skill 的模板经 3 轮实跑校准**（H3 / 2K / 3:4，7 张样张 + 主体像素实测），
> 校准台账见 `references/prompt-library.md` 末尾（样张图片未随包分发）。

## 工作流

1. **定分型** —— A~G 选一支；要做"角色 + 场景"就 A 的角色 + D 的背景，分开出。
2. **读 `references/style-bible.md`** —— 造型骨架、脸、手、服装、配色分区。
3. **读 `references/prompt-library.md`** —— 挑模板直接改，负向词整段复制别删。
4. **出片** —— 提示词里**必须带数字**（头身比、眼睛占比）。
5. **过 `references/qa-checklist.md`** —— 先过审词闸口，再过人眼 QA 表。
6. **出片不对** —— 按 `references/pitfalls.md` 的症状反查。
7. **要转译**（手书 ↔ Q 版 ↔ 线稿）—— 查 `references/anime-translation.md`。

## 提示词骨架（最短可用版）

```
a cute chibi super-deformed character, 2.4 head-tall proportions, head about 40 percent of body height,
large round eyes with a soft upper eyelid line occupying about 40 percent of the face height,
a minimal mouth drawn with one short stroke, tiny simplified hands,
flat cel-shaded anime illustration, clean closed line art,
muted low-saturation palette, plain white background, full body standing pose,
no photorealistic shading, no 3D render, no glossy specular highlights,
no heavy black outline, no extra limbs, no long realistic legs on a chibi body,
no wide horizontal props, no sparkle stickers, no text, no watermark
```

## 参考

- `references/style-bible.md` —— 风格圣经：头身比 / 脸 / 手 / 服装 / 配色分区 / 七型色板
- `references/prompt-library.md` —— 提示词库：七型模板 + 暗黑萌档变体 + 排除句 + 微调旋钮
- `references/qa-checklist.md` —— QA 表：像素阈值 + 人眼 QA + 审词闸口
- `references/pitfalls.md` —— 坑清单：十种典型失败与修法 + 版权边界
- `references/anime-translation.md` —— 转译表：赛璐璐 ↔ 手绘淡彩 ↔ 线稿底本 ↔ 暗黑萌
- 参考样本：129 张参考图实测中位（原始图片与索引表未随包附带，参考样本请自行准备）
