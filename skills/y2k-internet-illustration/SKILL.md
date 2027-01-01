---
name: y2k-internet-illustration
description: |
  用 AI 生成千禧年（Y2K）/ 早期互联网（Web 1.0）风格的插画、平面稿、界面图与二次元手书场景，
  并把这套视觉语法转译成可执行的提示词与画面参数（铬金属色停、全息硬边色区、星芒、透明塑料、
  bevel 按钮、88×31 徽章、抖动网点、4 层赛璐珞）。
  Use this skill when the user asks to 生成/画 Y2K 风、千禧年海报、2000 年代风格插画、
  早期互联网/网页时代视觉、Y2K 二次元手书，或要为这些风格写提示词、风格圣经、配色与线稿参数、
  风格一致性检查、把某个年代感落到手绘手书上。
  Do NOT use for: 不含年代感的普通日系二次元插画、苏联构成主义风格、儿童绘本插画、中国古典画风、
  以及任何要求"现代简洁设计"的出图任务——那些场景各有一整套不同的参数，用本 skill 的色板会跑偏。
---

# Y2K / 早期互联网插画生成

## Inputs to collect

- **支**：A 材质平面稿 / B Web 1.0 界面 / C 二次元×早期互联网。选错支，后面所有参数都白写。
- **交付形态**：单张图 / 一组系列（同角色同道具） / 标题卡 / 背景美术。
- **尺寸与画幅**：`aspect_ratio` 与 `resolution`；用户没说要几组就按 1 组 4–6 张。
- **媒介**：默认印刷卡纸 / 赛璐珞手绘；用户说"3D"或"照片感"要确认是否真的想要写实。
- **是否已有参考图**：有的话走图生图（`input_urls`），风格锁定更稳。

缺 1、2 两项就问；其余可自行决定并在输出里写明。

## Procedure

1. **先定支，再写词。** 三支的媒介/技法/审美/氛围四个维度互不兼容，混着写 AI 会取平均，得到谁都不像的糊化风格。支的判据与特征见 `references/style-bible.md`。

2. **从模板抄，不要从零写。** `references/prompt-library.md` 里有三支的完整四段式模板（媒介+技法+审美+氛围+主体+色板+背景+负向词）。只改「主体句」和「色板」两处，其余原样保留——因为提示词里那些看似啰嗦的词（如 `posterized`、`no anti-aliasing`）都是踩过坑才加的。

3. **先单张 1K 试跑，再铺量。** 这套风格失败不是"差一点"，是"整个跑偏成另一种风格"（实测：透明塑料会变成抽象卡通块）。批量跑之前必须用一张确认方向，单张成本远低于一批全废。

   出图命令：
   ```bash
   image-gen-tool generate_image --args-file <json>
   ```
   参数在 `requests` 数组里，每项含 `prompt` / `aspect_ratio` / `resolution` / `output_file`。
   成功后用 `image-gen-tool get_asset_url <node_id>` 取下载链接再 curl 到本地。

4. **跑偏时定位根因，不要堆负向词。** 按 `references/pitfalls.md` 逐条对号（目前 16 条，每条都是实测出来的）：
   - 材质被画成卡通 → 换**媒介词**（`flat graphic illustration` → `airbrushed product illustration`）
   - 透明塑料变抽象块 → **点名真实物件**（rounded egg-shaped all-in-one computer / iMac G3），并写 `internal parts visible through the shell`
   - 像素表变成"桌上的纸" → 加 `flat front-facing orthographic view, sheet fills the entire frame`
   - 皮肤自动软渐变 → 写 `flat two tone skin with a hard shadow boundary`
   - 背景渐变禁不掉 → 把背景当独立字段写：`background: flat solid #F4F0E6, no gradient, no vignette`
   - 结构太空 → 加**道具清单和数量**（"three identical 88x31 badges in a vertical column"）
   - 文字乱 → 标题留白后期加，不要靠负向词

5. **方向确认后再批量。** 同一 `requests` 数组里放 4–8 个请求，一次调用。批量时提示词模板完全一致，只换主体句——否则批次间会风格漂移。

6. **跨图一致性检查。** 一组图必须核对：色板是否一致、栅格尺寸是否一致（徽章都得 88×31）、道具是否同款、标题字位置与写法是否统一。有偏差就单独重跑偏差的那张。

7. **文字一律后期加。** AI 的标题字拼写不可控。做法：提示词里要求"标题区域留空 / 装饰性伪字形"，出图后在排版软件或手写阶段补真字。徽章上的短英文例外——AI 在这类小字上偶尔能给出合理读数，属于加分项。

8. **要做上色练习或分层教学时，走「基准图 + 图生图」两步**：先出一张完成版基准图，再用 `input_urls` 传它、一次生成线稿 / 平铺 / 完成 / 现代对照四个阶段。主体句必须写 `same pose and same proportions as the reference`，否则锁不住人。模板见 `references/prompt-library.md` 的 C-3。

9. **跑 QA 五维评分。** 用 `references/qa-checklist.md` 的表，每项 0–2 分，总分 ≥ 8 且无单项为 0 才算过。低于线就走第 4 步定位返工，不要无脑重摇。

10. **交付时附上参数记录。** 哪句提示词生效了、哪句失效了，要写进交付说明——这是下一次复用时唯一值钱的东西。

## Output contract

一次交付包含三部分：
- **图**：文件路径 + 每张的支/主体/用途说明
- **参数记录**：本次生效的提示词片段、踩到的坑、对应修法（沉淀到 `references/pitfalls.md`）
- **可选补件**：风格圣经（色值/栅格/层数）更新、系列图的下一次批量模板

如果用户只要图，就只给图，但"参数记录"至少一句话说清用了哪支、哪个模板。

## Failure handling

- **连续两轮改词仍跑偏**：停下来换路径——把参考板里的目标图作为 `input_urls` 传进去做图生图，风格锁定比纯文字描述可靠得多。
- **AI 拒绝某种质感**（如严格的 4×4 像素）：降级为"点阵质感插画"，并在输出里说明这是降级方案。
- **批量中某张失败**：不重跑整批，单张重试；整批重跑会引入不可控漂移。
- **用户要的其实不是这套风格**（只是提到"2000 年代"）：先回问，别硬套——本 skill 的色板和参数对不上就全废。

## Examples

**例 1｜生成一张 2001 年个人主页**
输入："帮我画一张 2001 年的个人主页，要有徽章和访问计数器"
→ 选 B 支，抄 `prompt-library.md` 的 B-1 模板，改主体句为"personal homepage with left badge column and bottom visitor counter"，1K 1:1 试跑 → 命中即批量出 4 张不同配色版本 → 文字后期加 → 附参数记录。

**例 2｜把二次元角色放进那个年代**
输入："我想画一个穿着校服的女孩，站在她自己做的网页里，千禧年那种感觉"
→ 选 C 支，抄 C-1 模板；**加两个必写项**：`flat two tone skin with a hard shadow boundary`（防皮肤软渐变）、`no modern anime`（防现代萌系）；道具清单写死（导航条、像素徽章、访问计数器、角落 CRT）。
