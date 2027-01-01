# 提示词库 · 可爱小人（Q 版 chibi）

> 模板经 **3 轮实跑校准**（H3 / 2K / 3:4），每轮都按主体像素口径实测过，不是纸上谈兵。
> 校准台账见文末《校准台账》（样张图片未随包分发）。

## 通用负向词（每次都带）

```
no photorealistic shading, no 3D render, no glossy specular highlights,
no heavy black outline, no extra limbs, no long realistic legs on a chibi body,
no wide horizontal props held in front of the body,
no sparkle stickers, no floating hearts, no bubblegum candy colours,
no detailed facial features, no visible nose, no lips,
no blank white eyes, no empty eye ovals,
no bald head, no missing hair,
no text, no watermark, no signature
```

**三条是实跑加上去的，别删：**

- `no blank white eyes, no empty eye ovals` —— 写 "large round eyes" 而不写虹膜，
  模型会给你**两只空白椭圆**，眼睛直接死掉（第一轮实测，样张 A1）。
- `no bald head, no missing hair` —— 不显式写发型，模型有概率**把头发画没**（第二轮实测，样张 A1v2）。
- `no sparkle stickers, no floating hearts` —— 模型爱用装饰替代造型，加了就降格成贴纸。

---

## A 型 · Q版全身立绘（角色主立绘）—— 已校准版

```
a cute chibi super-deformed character, 2.4 head-tall proportions, head about 40 percent of body height,
a short dark brown bob haircut with visible hair shading and a clear hairline,
large round eyes with a dark coloured iris and one bright white highlight in each eye,
a minimal mouth drawn with one short stroke, tiny simplified mitten-like hands,
flat cel-shaded anime illustration, clean closed line art,
medium-saturation mid-tone colours, one darker accent area, clear value separation,
not washed out, not overexposed, plain white background, full body standing pose
```
（后面接通用负向词整段）

**实跑结果**（历史实跑样张，图片未随包附带）：
sat 0.289 ✓、高光 14.2%（参考 A 型 13.7% ✓）、暗部 24.8%（参考 20.6% ✓）、白底 76.1% ✓、
头身比 ~2.5 ✓、眼睛有虹膜+高光 ✓、嘴 1 笔 ✓、手是团块 ✓。

**仍差两项（实测值 vs 参考板）**：明度 0.43（参考 0.68，偏暗）、边缘密度 3.4（参考 9.0，描边偏少）。
需要更亮或描边更重时，追加：

```
brighter mid-tones, soft ambient fill light, heavier even outline weight
```

## B 型 · 大头娃娃脸部（头像 / 贴纸）

```
a cute chibi character head close-up, eyes occupying about 40 percent of face height,
dark coloured iris with one bright white highlight in each eye,
soft low-saturation blush on the cheeks, a minimal mouth drawn with one short stroke,
round face shape, flat cel shading, thin even outlines,
low-saturation warm palette, plain white background
```

## C 型 · 手绘淡彩（手书感来源）

```
a hand-drawn cute chibi character, soft watercolor wash, visible paper texture,
uneven brush strokes, slightly broken and unclosed outlines,
pale warm off-white paper ground showing through the wash,
desaturated muted palette, minimal specular highlights, no photographic lighting
```

## D 型 · Q版场景插画

```
a chibi character standing in a quiet scene, character occupying about 30 percent of the frame height,
soft flat background with low detail, small character with a contact shadow at the feet,
muted desaturated palette, hand-drawn anime illustration, plain daylight
```

## E 型 · 表情差分（表情表）

```
a chibi character expression sheet, same character in six expressions,
consistent face proportions and consistent hair shape, only the eyes and mouth change,
plain white background, flat cel shading, clean line art, muted palette
```

## F 型 · 萌系吉祥物（符号化）

```
a super-deformed mascot character, 1.2 head-tall proportions, very simple silhouette,
no visible fingers, flat shapes, minimal colour blocks, soft pastel accents,
plain white background, flat vector-like anime illustration
```

## G 型 · 线稿底本（先线后色）—— 已校准版

```
a clean line-art drawing of a cute chibi character,
thick confident black ink outlines, bold even line weight, no grey lines,
no colour, no shading, no filled areas except the eyes, construction lines visible,
2.5 head-tall proportions, plain white paper
```
（后面接通用负向词整段 + `no thin pencil lines, no soft faint strokes`）

**实跑结果**（历史实跑样张，图片未随包附带）：线稿成立，黑色实心眼睛 + 淡灰辅助线 + 纸白底。
**注意：线稿档不要用像素指标判**——干净线稿的暗部只有 15.7%，远低于公版参考的 44.6%，
因为参考线稿更密更碎。**线稿只按人眼判**：是否只有线、线宽是否均匀、眼睛是否实心。

---

## 暗黑萌档变体（在 A 型基础上替换调子段）—— 已校准版

锚点样张实测：彩度 0.10 / 明度 0.50 / 暗部 31.4% / 高光 0.6%。这一档的可爱来自"闷"，不是"甜"。

```
desaturated muted palette with almost no colour accent,
minimal specular highlights, dark clothing areas forming the main structure,
plain white background, even soft lighting, subdued gentle expression,
no dark background, no night scene, no harsh rim light, still warm and gentle
```
（后面接通用负向词整段 + `no bright highlights, no candy colours, no cheerful pastel background`）

**实跑结果**（历史实跑样张，图片未随包附带）：sat 0.070 ✓、白底 49.7%（背景保住了）✓。
**仍偏暗**（明度 0.35 / 暗部 49.1%，目标 18%~35%）——第一轮没加 `no dark background` 时整张全黑（暗部 94.8%），
**这条负向词必须留着**。想再收暗部就调"服装暗块面积"，别动背景。

---

## 微调旋钮（出片不对时按这个调）

| 症状 | 加这一句 | 去掉哪一句 |
|---|---|---|
| 不够可爱（太成熟） | `younger-looking, rounder face, higher eye position` | `detailed face` |
| 眼睛是空白椭圆 | `dark coloured iris and one bright white highlight in each eye` | — |
| 头发被画没 | `a short dark brown bob haircut with visible hair shading` | — |
| 太艳 | `muted low-saturation palette` / `medium-saturation mid-tone colours` | — |
| 过曝（一片惨白） | `clear value separation, not washed out` | `soft cream and pale blue` |
| 欠曝（整张发闷） | `brighter mid-tones, soft ambient fill light` | `dark clothing blocks` |
| 太空（没有暗部） | `one darker accent area` | — |
| 描边太细 | `heavier even outline weight, bold clean line art` | — |
| 太高（不够 Q） | `1.8 head-tall proportions` | — |
| 道具撑宽剪影 | `no wide horizontal props`（负向） | 描述里的道具词 |
| 显得廉价 | `clean closed line art, minimal colour blocks` | `sparkle, hearts` |
| 没有手绘感 | `visible paper texture, uneven brush strokes, broken outlines` | `clean vector` |

---

## 校准台账（3 轮实跑，主体像素口径）

目标带来自 129 张参考图的实测中位；每轮 1~3 张，2K / 3:4。

| 轮次 | 样张 | sat | val | dark | hi | white | 结论 |
|---|---|---|---|---|---|---|---|
| 参考板 A 型 | —— | 0.195 | 0.684 | 20.6% | 13.7% | 53% | 目标带 |
| 第 1 轮 | A1 纯提示词 | 0.157 | 0.380 | 46.8% | 9.9% | 62% | 眼睛空白椭圆；整体过暗 |
| 第 1 轮 | A2 暗黑萌 | 0.167 | 0.259 | **94.8%** | 0.0% | 0% | 整张全黑，"dark background" 被执行 |
| 第 1 轮 | G1 线稿 | 0.005 | 0.847 | 1.6% | 10.9% | 0.1% | 线太细太淡，不是线稿底本 |
| 第 2 轮 | A1v2 | 0.131 | **0.980** | 10.4% | **74.2%** | 82.5% | 眼睛修好了；但过曝，且头发丢失 |
| 第 2 轮 | A2v2 | 0.070 | 0.353 | 49.1% | 9.6% | 49.7% | 背景保住 ✓；仍偏暗 |
| 第 2 轮 | G1v2 | 0.000 | 0.910 | 15.7% | 74.9% | 55.7% | 线稿成立 ✓（但线稿不能用像素指标判） |
| 第 3 轮 | **A1v3** | **0.289** | 0.431 | 24.8% | **14.2%** | 76.1% | sat/hi/dark/白底全部进带；头发回来了 ✓ |

**从台账里读出来的三条硬结论：**

1. **"dark clothing blocks" 属暗黑萌档，不属 A 型基线** —— 放基线会把明度从 0.68 压到 0.38。
2. **暗背景必须显式禁止** —— 不写 `no dark background`，模型会把整张画面压黑（暗部 94.8%）。
3. **像素指标只对"有色块"的分型有效** —— 线稿档（暗部 1.6%~15.7% vs 参考 44.6%）用指标判会误杀，
   线稿只按人眼判。

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · Q 版服装身长与眼皮锚点（实测：原基线 2.5 C 级 → 增补后 3.5 B 级）

正向提示词（千问增补）：

```text
a cute chibi-style character illustration, 2.4 head-tall proportions, head height occupies about 40 percent of total figure height while the body from chin to feet is clearly 1.4 head-heights long, wearing an oversized loose muted sage-green hoodie sweater with a front pocket, dark grey shorts, white crew socks and small brown shoes, visible torso and short legs clearly separated below the big head, a short dark brown bob haircut with a clear hairline, large eyes with upper eyelids lowered covering the top edge of the dark irises, eyes occupying about 40 percent of face height, small white catchlight in each dark iris, a tiny mouth drawn as one short line, small simple hands, flat cel-shaded illustration with clean closed dark-brown outlines, muted low-saturation palette, clear value separation, plain solid white background, full body standing front view
```

负向提示词（千问增补）：

```text
nude, naked, clothesless, bare skin body without clothes, skin-colored bodysuit, tiny body, head covering entire torso, long legs, wide staring white eyes, blank eye ovals, lips, nose detail, glossy 3d render, sparkle stickers, floating hearts, text, watermark
```

- 改善点：补齐卫衣短裤鞋袜、下巴到脚身长锚点、低饱和色板与上眼皮压住虹膜上缘的描述，并补负向禁裸体和空白眼，实测服装完整度与眼睛神态改善。
- 已知小瑕疵（如实说明）：千问实测人物仍落到约 2.1 头身，未达到目标 2.4，原因是 oversized 长卫衣遮住了腿；n=1 单样本结果。
- 未单测建议：把 oversized 长卫衣改写成合身短上衣以露出更多腿部比例（该进一步改法未单独复跑验证）；画幅如需竖版请改 API 的 size 参数而非只写比例文字。
