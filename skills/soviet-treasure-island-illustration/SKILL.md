---
name: soviet-treasure-island-illustration
description: |
  用 AI 生成苏联 1988 年动画电影《金银岛》（重返金银岛 / Остров сокровищ，
  导演 David Cherkasskiy，埃克兰厂，动画与真人实拍混拍）这套**猎奇搞怪的苏联动画**
  风格的插画、角色设定与二次元手书作画，并把它的视觉语法转译成可执行规格
  （粗黑轮廓线、饱和平涂、排线版画肌理、荒诞解剖、4:3 电视电影画幅）。
  Use this skill when the user asks to 生成/画 重返金银岛、金银岛 1988、
  苏联 1988 动画、Остров сокровищ、Soviet Treasure Island animation、
  李甫西医生/Ливси 风格，或要为这套风格写提示词、风格圣经、配色与线稿参数、
  风格一致性检查、把该画风落到动画作画。
  Do NOT use for: 迪士尼 1954 真人版《重返金银岛》(Return to Treasure Island)、
  迪士尼 2012《木偶奇遇记之金银岛》、迪士尼 2002《星际宝贝》——
  它们片名相同但画风完全不同；苏联构成主义/宣传海报（用 soviet-constructivist-illustration）；
  一般日系二次元／绘本／水彩插画；以及纯苏俄史实讲解。
---

# 重返金银岛（苏联 1988 动画《金银岛》）插画与手书转译

## 这套画风是什么

一部**动画与真人实拍混拍**的苏联电视电影（1988，埃克兰厂，导演 David Cherkasskiy），
2022 年后靠"李甫西医生走路"成为全网热梗。
它的画风一句话说清：

**粗黑轮廓线 + 饱和平涂 + 排线版画肌理 + 荒诞解剖（巨鼻小眼）+ 4:3 电视电影画幅。**

## Inputs to collect

出图前确认这四项，缺项就问；用户已经给全了不要重复问：

1. **分型**：A 角色造型 / B 场景道具 / C 夸张透视构图 / D 线稿底本。
   四支混写是废片首因。判据：要人物→A；要环境→B；要冲击力→C；要描线底本→D。
2. **用途**：成品插画／角色表／动画作画参考／配色卡。用途决定画幅与要不要留标题区。
3. **主体**：要出现什么（人物、器物、场景）。主体越具体越好，"一个英雄"不可用。
4. **交付格式**：单张／成套（角色表、背景组）／是否要后期加字。

## Procedure

1. **先读 `references/style-bible.md`，锁定色板与规格。**
   风格漂移几乎都发生在这一步没锁。色板要抄进每一条提示词，不是记在心里。

2. **按四段式写提示词：媒介 + 技法 + 审美 + 氛围，再加负向词。**
   详见 `references/prompt-library.md`。四段缺一段，模型就会往通用解漂。
   硬性要求：写明**色数与颜色名**（AI 不读 hex，读 "four-colour palette: vermilion red,
   ink black, cream paper, mustard gold"）、**画幅 4:3**、**负向词至少 8 条**。

3. **出样张 1–3 张，先只验两件事：色板是否成立、排线肌理是否在。**
   这两件不成立，后面全白搭。别在第一次就追求完美。

4. **用 `references/qa-checklist.md` 五维打分，任一维 ≤ 6 分或均分 < 70 就打回。**
   回炉时改**结构**（鼻子不够夸张就加 anatomically exaggerated bulbous nose，
   而不是堆形容词）。形容词堆砌会把图推到"设计模板感"。

5. **成组出图时用 `references/prompt-library.md` §4 的一致性做法**：
   固定种子 → 先出一张风格锚 → 后续全部承接构图 → 角色组逐字复制角色描述不改一个字。

6. **要落到二次元手书（动画作画）时，额外加载 `references/anime-translation.md`。**
   核心冲突只有一个：这套画风的"排线肌理"在动画里会变成脏。
   保留硬边和平涂，排线降级为**选区排线**（只给木器/布纹/阴影面），不要全身排线。

7. **标题一律留白后期加。** AI 写不好西里尔字母，也不写中文。

## Output contract

每次交付包含：

- **成品图**（生成结果本身，或用户提供的）
- **提示词全文**：四段式 + 负向词，可直接复用到下一次
- **参数**：分型、画幅（4:3）、分辨率档（1K/2K/4K）、种子
- **QA 五维分数**：每维分数 + 一句判定（≥85 终稿 / 70–84 进批量 / <70 回炉）
- **后期清单**：要加的字、要套的网点／颗粒、要裁的边

成套交付时，额外给一张**风格锚图**和一份**色板卡**（hex + 颜色名 + 面积占比）。

## Failure handling

- **出图变成干净的现代日漫脸（最常见）**：说明"荒诞解剖"没压住。
  补 `anatomically exaggerated bulbous nose, tiny half-closed eyes`，负向加
  `no big sparkling anime eyes, no clean vector art`。
- **出图变成苏联宣传海报/构成主义**：分型串了。
  补 `flat saturated cel shading with hard-edged two-tone shadows`，
  负向加 `no propaganda poster, no constructivist geometry, no photomontage`。
- **排线肌理不见了**：模型默认给干净平涂。
  必须写 `dense short cross-hatching strokes on skin and wooden surfaces`，
  并把 `hand-drawn` 提到句首。
- **出现渐变／柔影／发光**：负向词不足。
  加 `no soft gradient shading, no airbrush, no glossy specular highlight, no rim light`。
- **暗部发蓝发紫**：本片冷暗部实测只有 3.7–4.7（暖调主导）。
  负向加 `no cool blue shadows, no purple shadow tint`。
- **画面被字幕/水印带偏**：参考图带烧录字幕时，模型会学着画字幕。
  用无字幕参考图，或在负向里写 `no subtitles, no captions, no watermark`。
- **西里尔字母拼错 / 出现乱码**：正常现象，不是失败。改为留白占位，后期加字。

## Examples

**例 1 — 用户说"给我一张重返金银岛风格的角色"**

先问分型与主体。若答"随便"，按用途选 A 角色造型，
套 `prompt-library.md` §2.1 的骨架，主体填具体物（如"一个留白色络腮胡、穿深绿呢子大衣的高个医生"）。
出 2 张 → QA 打分 → 给提示词全文 + 参数 + 后期清单。

**例 2 — 用户说"我要用这个画风做动画"**

加载 `anime-translation.md`。重点交付：手书规格表（帧率 12fps 二/三拍、线重 2.5:1、
硬边 1–2 阶阴影、色板 ≤5 色、排线只做选区、每镜一条 30–45° 承重轴），
再给一条把 A 型提示词改写成赛璐璐作画提示词的改写规则。

**例 3 — 用户说"照着李甫西医生画一个我的角色"**

按 `references/pitfalls.md` §6 的边界处理：**只借手法，不借角色标识**——
保留"小眼 + 夸张鼻 + 大笑 + 军装"这类手法级特征，
不复制"钛合金大牙 + 马一样的笑容 + 骷髅头劝戒酒 + 六边形战士医生"这个可识别的具体形象。

---

*素材来源与实测口径见 `references/field-notes.md`。指标口径与 cel-gits-citypop-illustration 同源。*
