# 当代后现代 / Postmodern · 提示词库

> 四段式骨架：**媒介 + 技法 + 审美 + 氛围 + 负向词**
> 少一段 AI 就补现代默认值：少技法→平滑渐变；少负向→默认写实。
> 负向词是**本画派专属**，不可跨画派借用。

## A. 主干模板

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface
```

```
negative: no harmonious single style, no coherent palette, no clean vector, no photorealistic render
```

## B. 八个变体

### B1 · 人物主体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, single figure occupying the left third, facing right, mid-ground scenery compressed behind
```

### B2 · 场景主体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, wide environmental scene, no dominant figure, deep spatial layers, foreground framing element
```

### B3 · 静物主体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, still life arrangement on a plain surface, three objects maximum, strong directional light
```

### B4 · 构图变体

```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, centred symmetrical composition, subject at exact centre, generous equal margin on all sides
```

### B5 · 色彩变体（限定色板）
```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, restricted palette of exactly four colours, no colour outside the specified set
```

### B6 · 材质变体
```
postmodern collage painting, appropriation of classical and mass media imagery, mismatched eras placed side by side, ironic pastiche, scrawled raw brushwork over printed reproduction, deliberately incoherent palette, high contrast clash, mixed media surface, visible paper grain and canvas weave through the surface, slight registration offset
```

### B7 · 二次元转译
```
anime background painting, hand painted, two eras of printed imagery collaged side by side with misregistration offset, flat colour blocks, one diagonal load-bearing axis, cold blue-violet shadows instead of black, 12fps animation feel, visible paper grain
```
```
negative: no 3d render, no photorealistic, no smooth gradient, no pure black shadow, no grey shadow, no airbrush
```

### B8 · 反例（用来验证模型是否真懂这一派）

```
cohesive single style painting, unified palette, clean confident brushwork, no collage
```

出图后应当**明显不像**本画派——若看着像，说明模型没吃到本派特征，需回主干模板。

## C. 数量与比例要写死

`sparse vivid colour accents` 不如 `vivid accents on 15 percent of the canvas` 稳。
`three identical` 比 `some` 稳。

## D. 通用尾巴（所有支都加，不可省）

```
ink misregistration, paper grain, visible halftone dots
```

**图「太干净」是 AI 味的主因。**这三个词能显著压掉塑料感。

## E. 锚点参考

| 编号 | 作品 | 样本状态 |
|---|---|---|
| `R030` | Crown Hotel on Lime Street.jpg | 原作图自备（未随包附带） |
| `R031` | Crown Hotel on Skelhorne Street.jpg | 原作图自备（未随包附带） |
| `R048` | Julian Schnabel - Aktion Paintings 1985-2017, ARoS.jpg | 原作图自备（未随包附带） |

---

## 附录 · 千问 qwen-image-3.0 实测优化增补版（可选 · 上方原模板保持不变）

> 以下为千问 qwen-image-3.0 实测增补模板（参数：size 1024*1024、prompt_extend=false、watermark=false）。
> 测试口径：单样本对照（n=1），人工看图按 SKILL/QA 要点复核。已满意的模型和场景请继续用上方原模板。

### 千问增补 · 异质剪贴碎片后现代（实测：原基线 2.0 D 级 → 增补后 4.5 A 级）

正向提示词（千问增补）：

```text
postmodern mixed-media paper collage, appropriation across eras: a scissor-cut piece of a classical marble bust photograph pasted crookedly over a torn vintage comic-book panel and a fragment of a black-and-white halftone newspaper advertisement for a retro appliance, overlapping printed scraps with visibly different print textures, jagged torn white paper edges, masking tape strips and smudged glue marks, crude black ink marker scribbles and a bright red flat acrylic shape drawn directly across the collage, off-register screenprint overlay on one corner, deliberately clashing ink colors and mixed scales on a plain flat off-white backing sheet All comic panels are completely wordless with empty blank white speech bubbles containing zero letters or marks, newspaper headlines and captions are blank solid grey bars with no glyphs or letters, a purely graphic text-free collage.
```

负向提示词（千问增补）：

```text
text, letters, words, lettering, typography, alphabet, glyphs, calligraphy, signature, watermark, harmonious single oil painting, classical unified landscape background, realistic portrait painting, single-point perspective scenery, smooth blending between elements, neat clean layout, pastel palette, glossy finish, 3d render
```

- 改善点：用大理石半身像剪片、撕裂漫画格、黑白网点广告碎片等具体异质材料替换抽象后现代概念词，补上锯齿纸边、胶带胶痕、马克笔涂鸦与套印错位，实测拼贴层次明显提升。
- 已知小瑕疵：剪贴碎片里的报纸图案仍可能出现不可读印刷纹样，商用前建议检查细节；结果来自 n=1 单样本。
- 画幅提示：实测在 size 1024*1024 下完成；改比例请直接修改 API 的 size 参数，同时核对碎片排布描述是否与新画幅匹配。

**复跑补充（2027-01-01 第二轮随机种子实测）**：该模板直接点名漫画格与报纸广告，在千问上容易带出对话框伪英文大标题。因此上述增补版已在正句补入「空白对白框 / 空白实色标题栏（zero letters）」、负向补入 `text, letters, words, lettering` 等词。两轮随机复跑显示：主要对白框与标题栏留空显著改善；报纸正文仍可能残留极细的仿印刷纹理微字（属纸张材质纹理，一般不影响拼贴观感）。
