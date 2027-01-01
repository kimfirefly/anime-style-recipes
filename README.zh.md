# anime-style-recipes（画风配方与离线喂词器）

面向中文 / 二次元插画与手书创作者的**纯文本**画风仓库，包含两部分：

1. **`skills/`** —— **31 个纯文本画风 Skill**，采用 Agent Skills / Claude Code 兼容结构（`SKILL.md` + `references/*.md` 和 `references/*.json`）。每个 skill 都在 `references/` 下带有更细的提示词库、风格圣经/参数表、质检清单或转译与踩坑说明，**不附任何参考板或样张图片**。
2. **`style_mixer.py` + `data/styles.json`** —— 零第三方依赖、纯离线的 Python 喂词器 CLI：列出画风、导出结构化配方（spec）、把纯画风提示词与你自己的角色描述拼成最终提示词。内置配方库收录**全部 38 条配方**（ID 为 `E01`–`E38`，`count: 38`），每条带布尔 `verified` 实测标记。

### 31 个画风 Skill 与 38 条离线配方的关系

两者是互补的两套内容，**不是一一对应关系**：

- **31 个画风 Skill**：完整的 Agent Skill 包，除提示词模板外还有较长的 `references/` 文档（提示词库、参数规格、像素指标 QA 表、踩坑清单、跨画风转译表等），适合交给 Agent 或画师按流程查阅使用。
- **38 条离线配方**：`style_mixer.py` 内置配方库 `data/styles.json` 的完整条数（`E01`–`E38` 共 38 条）。每条是一段可直接与 `--character` 拼接的紧凑纯画风提示词。它们与部分 skill 题材有重叠，但文本粒度与整理批次不同——不是 38 条对应 31 个目录的逐条拆分。

两部分都在打包前做了清洗：画风 `prompt` 中内嵌的角色外貌段被剔除；外部参考板目录、本机路径、私有工具命令名与内部文件名已改成通用表述。全部文件为 UTF-8（无 BOM）、LF 行尾的纯文本，可离线运行，不调用任何外部生图接口。

## 目录

- [仓库结构](#仓库结构)
- [31 个画风 Skill 一览](#31-个画风-skill-一览)
- [喂词器 CLI 用法](#喂词器-cli-用法)
- [`verified` 标记含义](#verified-标记含义)
- [在 Agent 中使用 Skill](#在-agent-中使用-skill)
- [版权、图片与商标声明](#版权图片与商标声明)
- [测试方法](#测试方法)
- [启用 CI](#启用-ci)

## 仓库结构

```text
LICENSE
.gitattributes
.gitignore
README.md                  # 英文主档
README.zh.md               # 中文说明（本文件）
INDEX.csv                  # 31 个 Skill 索引（打包后文本文件数与总字节数）
style_mixer.py             # 离线 CLI（仅用标准库）
data/styles.json           # 全部 38 条离线画风配方（E01–E38）
ci/test.yml                # GitHub Actions workflow 模板（见“启用 CI”）
tests/test_recipes.py      # 标准库 unittest 测试
skills/<skill-name>/       # 31 个 skill 目录（SKILL.md + references/）
```

每个新收录的 skill 只打包 `SKILL.md` 和 `references/` 下的 `.md` / `.json` 文本；源目录里的脚本、`samples/`、`work/`、`output/`、`refs/` 和参考板图片一律不打包。`INDEX.csv` 列为 `skill,topic,category,file_count,total_bytes,description`，按 `skill` 名字典序排列，文件数与字节数按打包后的实际磁盘文件计算。

## 31 个画风 Skill 一览

按主题分组如下（31 个目录名各出现一次）：

### 1. 东方与传统书画（3 个）

| Skill 目录 | 主题 |
|---|---|
| `ai-guohua-style` | 中国古典画 / 国画（文人山水、工笔花鸟、水墨人物、青绿山水、二次元×国画） |
| `ukiyo-e-japanese-painting-illustration` | 江户浮世绘与日本画传统（主版墨线、一色一版平涂、琳派/狩野派等） |
| `taisho-romance-illustration` | 大正浪漫 / 竹久梦二风美人画与装饰版式 |

### 2. 西洋画派、装饰与现代艺术（11 个）

| Skill 目录 | 主题 |
|---|---|
| `van-gogh-impressionist-illustration` | 梵高厚涂 / 印象派（厚涂笔触、断色笔法、二次元转译） |
| `art-nouveau-illustration` | 新艺术派（鞭状曲线、蔓藤纹样、平面装饰海报） |
| `cubist-illustration` | 立体主义（几何切面、多视点重组） |
| `expressionist-illustration` | 表现主义（形体扭曲、焦躁笔触、冷暖冲撞） |
| `fauvist-illustration` | 野兽派（高饱和非自然色、大平涂色块） |
| `abstract-expressionist-illustration` | 抽象表现主义（滴洒行动绘画、色域色场） |
| `surrealist-illustration` | 超现实主义（梦境并置、异常透视、潜意识意象） |
| `dada-illustration` | 达达主义（现成品、拼贴蒙太奇、反艺术版式） |
| `pop-art-illustration` | 波普艺术（丝网印刷、网点、商业色与重复符号） |
| `postmodern-illustration` | 当代后现代（挪用、年代错置、混合媒介拼贴） |
| `conceptual-art-illustration` | 观念艺术（概念与文字优先、现成品逻辑） |

### 3. 日系动画、年代平面与苏联视觉（8 个）

| Skill 目录 | 主题 |
|---|---|
| `cel-gits-citypop-illustration` | 赛璐璐 / 科幻攻壳系 / City Pop 复古平面 |
| `genshin-illustration` | 原神风格手游立绘与场景插画语法 |
| `shoujo-manga-illustration` | 少女漫画（彩页、黑白网点页、手书转译） |
| `y2k-internet-illustration` | Y2K / Web 1.0 早期互联网平面视觉 |
| `millennium-eva-illustration` | 千禧年日漫（千年紀系）与 EVA / GAINAX 系赛璐璐语法 |
| `rubber-hose-animation-illustration` | 1920s–1930s 橡皮管动画（无关节肢体、饼眼、白手套） |
| `soviet-constructivist-illustration` | 苏联构成主义与太空时代宣传海报 |
| `soviet-treasure-island-illustration` | 1988 苏联动画电影《金银岛》（重返金银岛）粗黑线排线与猎奇造型 |

### 4. 绘本、Q 版、像素与民俗怪谈题材（9 个）

| Skill 目录 | 主题 |
|---|---|
| `ai-picture-book-illustration` | 儿童绘本（四段式配方与跨页一致性） |
| `chibi-cute-character-illustration` | Q 版可爱小人 / chibi（立绘、大头脸、淡彩、场景、表情、吉祥物、线稿七型） |
| `flora-illustration` | 植物花卉与图谱插画 |
| `christmas-illustration` | 圣诞元素与贺卡插画 |
| `halloween-illustration` | 万圣节与民俗纹样 |
| `marionette-puppet-illustration` | 木偶戏、提线傀儡与皮影剪影 |
| `pixel-minecraft-8bit-illustration` | 方块体素与 8-bit 像素画风 |
| `absurdist-illustration` | 荒诞主义插画（低饱和日常错位感） |
| `inun-mura-illustration` | 「因循村」民俗恐怖怪谈（覆面巫女、彼岸花、鸟居隧道、村规版式） |

## 喂词器 CLI 用法

需要 Python 3.10 及以上（已在 Python 3.12 实测），只用标准库。默认数据文件按 `style_mixer.py` 所在目录定位 `data/styles.json`，因此与当前工作目录无关。`--data PATH` 可指定自定义数据文件（放在子命令前或后都可以）。

### `list`：列出画风

```bash
python -B style_mixer.py list                  # 全部 38 条配方，文本行输出
python -B style_mixer.py list --verified       # 只看 verified=true
python -B style_mixer.py list --grep 水墨       # 关键字过滤（匹配 id/名称/族/类型/画风 prompt）
python -B style_mixer.py list --json           # 输出 JSON 数组
```

`python -B style_mixer.py list --verified` 真实输出：

```text
E02    verified=yes  竖 3:4     工笔花鸟  [东方传统]
E03    verified=yes  竖 3:4     水墨人物  [东方传统]
E04    verified=yes  横 16:9    青绿山水  [东方传统]
E05    verified=yes  竖 2:3     二次元 × 国画  [东方传统]
E08    verified=yes  横 3:2     City Pop  [复古平面与装饰]
E10    verified=yes  竖 3:4     儿童绘本  [漫画绘本与Q版]
E11    verified=yes  竖 2:3     Y2K 2001  [复古平面与装饰]
E14    verified=yes  竖 3:4     梵高厚涂  [油画流派]
E15    verified=yes  横 3:2     印象派  [油画流派]
E23    verified=yes  竖 3:4     苏联构成主义  [构成主义与波普]
E37    verified=yes  竖 3:4     因循村怪谈  [民俗怪谈插画]
E38    verified=yes  横 3:2     赛璐璐原画  [动画与赛璐璐]
12 shown (12 verified of 38 total)
```

### `spec`：导出结构化画风配方

输出某条画风的 JSON 配方（含元数据、纯画风 `prompt` 和 `N` 个镜头变体 prompt），镜头句会插在末尾排除句（`不要...` / `负向...`）之前。默认只把 JSON 打到 stdout；**只有显式传 `--out` 才写文件**，不会生成隐式 `_spec` 缓存目录，也绝不触发外部生图。

`python -B style_mixer.py spec E08 --variants 1 --json` 真实输出：

```json
{
  "id": "E08",
  "name": "City Pop",
  "type": "平面/封面",
  "family": "复古平面与装饰",
  "aspect": "横 3:2",
  "aspect_ratio": "3:2",
  "verified": true,
  "note": "",
  "prompt": "1980 年代日式 City Pop 唱片封面，丝网印刷与喷绘插画。\n镀铬件与高光用硬边色块，七阶金属色阶带，小面积硬边高光片，铬件下缘带次级反射光，天空与海面各分三条水平色带，其余一律平色块，标题区留空且不出现任何字形。\n怀旧巡游感。套色偏移、纸纹、可见网点、轻微颜色溢出。\n不要天空海面以外的渐变、不要镜面高光、不要现代车、不要可读文字、不要 logo、不要旗帜、不要多余人物。",
  "variants": [
    {
      "name": "E08_full-body",
      "prompt": "1980 年代日式 City Pop 唱片封面，丝网印刷与喷绘插画。\n镀铬件与高光用硬边色块，七阶金属色阶带，小面积硬边高光片，铬件下缘带次级反射光，天空与海面各分三条水平色带，其余一律平色块，标题区留空且不出现任何字形。\n怀旧巡游感。套色偏移、纸纹、可见网点、轻微颜色溢出。\n全身立绘构图，从头到脚完整入画，双脚不被画面下缘切掉，下缘留白。\n不要天空海面以外的渐变、不要镜面高光、不要现代车、不要可读文字、不要 logo、不要旗帜、不要多余人物。",
      "aspect_ratio": "3:2"
    }
  ]
}
```

加 `--out PATH` 可同时把配方写入指定文件（自动创建父目录）。

### `prompt`：拼接最终提示词

把 `data/styles.json` 里的纯画风 `prompt` 与可选 `--character`（默认为空）拼接输出到 stdout 或 `--out`。画风末尾换行会规范化，角色描述会插到负向排除句之前，保证排除句在最后。不传 `--character` 时只输出纯画风文本，不含角色外貌和任何角色名。

`python -B style_mixer.py prompt E03 --character "a silver-haired girl in a white beret"` 真实输出：

```text
中国水墨写意人物画，放笔皴擦，衣纹几笔交代，脸点到为止。
衣摆用几笔果断的枯笔写就，水墨渲染，笔触肌理，墨色由浓黑渐变到淡灰，湿墨在生宣上洇开并可见纤维，大面积留白，人物置于下三分之一，构图偏置，静谧雾气氛围，竖幅立轴。
a silver-haired girl in a white beret
不要饱和色、不要现代物件、不要文字、不要书法、不要落款、不要印章、不要边框、不要多余人物。
```

更多例子：

```bash
python -B style_mixer.py prompt E03
python -B style_mixer.py prompt E03 --character "角色描述" --out out/prompt.txt
```

## `verified` 标记含义

- `verified: true`（`list` 文本输出里显示 `verified=yes`）：配方有历史实跑出图并人工看图验收的记录，共 **12 条**。当年的实测是在特定生图模型和特定测试角色上完成的，该测试角色的外貌**没有**写进 `data/styles.json`。
- `verified: false`（`verified=no`）：配方按画风语法整理完成，但不在历史已验收批次里，共 **26 条**。换到你的目标模型上时建议先小样试跑、自己看图验收。

`note` 字段保留了实测经验提示（例如豆包 / Doubao 对汉字书法、色板约束的倾向，以及 E37 曾在 MiniMax-H3-Image 上跑通的说明）。模型名只是经验提示，本工具不会调用任何模型 API。E37 原配方依赖“角色参考图 + 画风参考图”双图输入，清洗后的纯文本 `prompt` 保留了媒介技法、墨线、阴影、色板、纸感与负向词规格，建议用 `--character` 传入角色描述。

## 在 Agent 中使用 Skill

`skills/` 下每个目录都是独立的 Agent Skill，带 YAML frontmatter（`name`、`description`）和 `references/` 参考资料。

在 Claude Code 或兼容的 Agent 中使用，把需要的目录复制进 skills 目录即可，例如：

```bash
mkdir -p .claude/skills
cp -r skills/your-chosen-skill .claude/skills/
```

说明：
- 文档命令示例里的 `image-gen-tool` 是占位命令名，请换成你自己的图像生成工具或 API 客户端（本仓库不附带生图程序）。
- 参考图、样张图片与辅助脚本均未随包附带。部分 Skill 文本引用了历史实测的像素指标阈值，本包保留了指标定义与基线数字；如需复算，请自行准备图片并实现同口径的统计脚本。

## 版权、图片与商标声明

- **不附带任何第三方图片。** 仓库内全部是文本文件（`.md`、`.json`、`.csv`、`.py`、`.yml` 及纯文本 dotfiles、`LICENSE`）。文档中提到的参考板、博物馆扫描图、游戏截图、动画截图、样张图片均**不在**本仓库分发。参考素材请自行准备并核对授权，商用前尤其要逐张确认；传统绘画类参考可优先用公版博物馆图库。
- **费用与外部服务说明。** 本仓库代码与文本以 MIT 许可证免费提供，CLI 离线可用；但实际调用外部生图模型或 API 可能产生服务方收取的费用，本仓库不含任何额度、价格或生图服务。
- **许可证范围。** `LICENSE` 的 MIT 许可证适用于本仓库的代码与原创文本说明。
- **风格与商标名仅作描述性参考。** 文中出现的《原神》（Genshin Impact）、《攻壳机动队》、EVA（新世纪福音战士）、Minecraft（我的世界）、POPOTAN（千年紀）以及 1988 苏联动画《金银岛》等名称仅用于描述视觉语法（线重、阴影、配色、肌理）以辅助写提示词，相关商标与知识产权归各自权利人所有（例如原神 / Genshin Impact 相关商标权归米哈游 / HoYoverse，Minecraft 归 Mojang / Microsoft，EVA 归其各权利方）。本项目**与米哈游 / HoYoverse、GAINAX、Mojang / Microsoft 及其他游戏、动画或品牌权利方均无隶属、赞助或背书关系**。商用作品中请勿在未获授权时生成或分发受版权保护的角色形象与标志。
- 梵高与竹久梦二（Takehisa Yumeji）均为去世已久的艺术家，其作品在许多法域已进入公有领域；从博物馆或档案馆下载高清扫描件时，仍需留意图站自身的使用条款。部分荒诞/复古参考资料提到二十世纪动画作品或导演姓名，仅作构图与表演参考，相关作品权利仍归原权利人。

## 测试方法

使用 Python 标准库 `unittest`，不需要第三方测试框架：

```bash
python -B -m unittest discover -s tests -v
```

加 `-B`（或设 `PYTHONDONTWRITEBYTECODE=1`）可避免在工作树留下 `__pycache__` 和 `.pyc`。测试覆盖：31 个 Skill 纯文本结构与 frontmatter `name` 匹配、`INDEX.csv` 31 行与磁盘文件数/字节数一致、`data/styles.json` 38 条配方纯净度、子进程跑 CLI（含 `--out` 写临时目录并自动清理、`--data` 自定义路径、与 cwd 无关）、扩大禁用词表扫描，以及全仓无图片、无多余 `.py`、UTF-8 无 BOM 纯 LF 检查。

## 启用 CI

GitHub Actions workflow 放在 `ci/test.yml`，**而不是 `.github/workflows/test.yml`**，原因是发布用的 token 没有 `workflow` scope，直接提交到 `.github/workflows/` 会被 GitHub 拒绝。

推送仓库后如需开启 CI：

1. 把 `ci/test.yml` 移动到 `.github/workflows/test.yml`（可用 GitHub 网页端操作，或用带 `workflow` scope 的凭证提交）。
2. 提交并推送这次移动。之后 push 和 pull request 都会在 Python 3.10 与 3.12 上自动运行 `python -B -m unittest discover -s tests`。

---

## 千问模型适配增补与像素后处理工具

所有成熟原模板提示词全部一字未改、原样保留。为兼顾不同模型的使用需求，我们在对应 8 个 skill 的 `prompt-library.md` 末尾追加了可选的**「千问 `qwen-image-3.0` 实测优化增补版」**模块，并在其他若干 skill 的 `pitfalls.md` 末尾追加了模型差异提醒（均标注为分析建议）。这些增补不会改动或覆盖任何原模板，已经满意原效果的模型与流程请继续使用上方原模板。

千问 `qwen-image-3.0` 实测对比亮点（统一参数 `size=1024*1024`、`prompt_extend=false`、`watermark=false`；以下均为 **n=1 单样本对照**，人工按 skill QA 要点看图复核）：

- 超现实主义与后现代由 **2.0（D）提升至 4.5（A）**：把抽象概念词换成具象不可能物件或具体的异质剪贴碎片。
- 苏联构成主义由 **3.0（C）提升至 4.5（A）**：把 headline 诉求改成留白的纯红矩形块供后期排版，伪西里尔字与五角星全部消失。
- 浮世绘由 **3.0（C）提升至 4.0（B）**：换成纯高视点俯视的平行屋顶加平底船主体后，题签印章与一点透视一并消失，比单加 `no text` 更有效。
- 橡皮管动画由 **3.0（C）提升至 4.0（B）**：显式写出带锐利白色楔形切口的纯黑饼眼后造型明显修复（同批 Q 版 A 由 2.5 C 到 3.5 B，但头身比实测约 2.1，未达 2.4，已在增补块中说明）。

使用提醒：
- **画幅比例：** API 的 `size` 参数优先于提示词里的画幅文字。需要改比例时请调整 `size` 参数（并同步调整构图位置描述），不要只改提示词里的比例字样。
- **生图并发限流：** 批量调用时请控制并发（建议**并发不超过 2**）并配合指数退避重试，避免触发限流导致整批失败。
- **像素后处理工具：** 仓库根目录附带 `tools/pixel_postprocess.py`（需安装 Pillow：`pip install Pillow`），原理为最近邻缩小到目标网格 → 无抖动量化限定色数 → 最近邻整数倍放大，可得到精确色数、严格方格与零抗锯齿边。用法示例：`python tools/pixel_postprocess.py input.png -o pixel_out.png --grid 64 --colors 16 --scale 16`。该工具位于根目录 `tools/`，不在 `skills/` 下，因此**不计入** `INDEX.csv` 的各 skill 文件统计。
