# anime-style-recipes（画风配方与离线喂词器）

面向中文 / 二次元插画与手书创作者的**纯文本**画风仓库，包含两部分：

1. **`skills/`** —— **13 个纯文本画风 Skill**，采用 Agent Skills / Claude Code 兼容结构（`SKILL.md` + `references/*.md` 和 `references/*.json`），**不附任何参考板或样张图片**。
2. **`style_mixer.py` + `data/styles.json`** —— 零第三方依赖、纯离线的 Python 喂词器 CLI：列出画风、导出结构化配方（spec）、把纯画风提示词与你自己的角色描述拼成最终提示词，每条画风带布尔 `verified` 实测标记。

源材料来自内部工作笔记，打包前已做清洗：画风 `prompt` 中内嵌的角色外貌段被分离剔除；外部参考板目录、本机路径与内部文件名已改成通用表述；文字全部统一为 UTF-8（无 BOM）、LF 行尾。仓库不含图片版权包袱，也不调用任何外部生图接口。

## 目录

- [仓库结构](#仓库结构)
- [13 个画风 Skill 一览](#13-个画风-skill-一览)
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
INDEX.csv                  # Skill 索引（打包后文本文件数与总字节数）
style_mixer.py             # 离线 CLI（仅用标准库）
data/styles.json           # 38 条纯画风配方（不含内嵌角色外貌）
ci/test.yml                # GitHub Actions workflow 模板（见“启用 CI”）
tests/test_recipes.py      # 标准库 unittest 测试
skills/<skill-name>/       # 13 个 skill 目录（SKILL.md + references/）
```

源 Skill 全量包实际包含 13 个 skill（其原索引表也是 13 条记录），本仓库全部收录，共 13 个。`INDEX.csv` 列为 `skill,topic,category,file_count,total_bytes,description`，其中 `file_count` 与 `total_bytes` 按打包后磁盘上的实际文本文件计算。

## 13 个画风 Skill 一览

| Skill 目录 | 题材 | 分型 |
|---|---|---|
| `ai-guohua-style` | 中国古典画 / 国画 | 文人山水、工笔花鸟、水墨人物、青绿山水、二次元×国画、手书标题 |
| `ai-picture-book-illustration` | 儿童绘本 | 四段式风格配方 + 跨页角色一致性 |
| `cel-gits-citypop-illustration` | 赛璐璐 / 攻壳 / City Pop | 赛璐璐工艺、科幻光色与场景、City Pop 色温与表面 |
| `christmas-illustration` | 圣诞元素 | 赛璐璐主视觉、手书贺卡、复古限色印刷 |
| `flora-illustration` | 植物花朵 | 单朵特写、花束静物、场景花 |
| `genshin-illustration` | 原神 / 提瓦特风格 | 角色立绘、场景环境、二次元手书 |
| `halloween-illustration` | 万圣节 | 手书平涂、赛璐璐角色、民俗纹样 |
| `marionette-puppet-illustration` | 木偶戏 / 提线傀儡 | 提线角色、剧场背景、皮影剪影 |
| `shoujo-manga-illustration` | 少女漫画 | 彩页、黑白网点页、手书转译 |
| `soviet-constructivist-illustration` | 苏联构成主义 | 构成主义、社会主义现实主义、宣传海报·太空时代 |
| `taisho-romance-illustration` | 大正浪漫 / 竹久夢二 | 夢二式美人画、童画几何、大正装饰版式 |
| `van-gogh-impressionist-illustration` | 梵高 / 印象派 | 厚涂写实、断色写实、二次元转译 |
| `y2k-internet-illustration` | Y2K / 早期互联网 | 材质平面、Web 1.0 界面、二次元×早期互联网 |

## 喂词器 CLI 用法

需要 Python 3.10 及以上（已在 Python 3.12 实测），只用标准库。默认数据文件按 `style_mixer.py` 所在目录定位 `data/styles.json`，因此与当前工作目录无关。`--data PATH` 可指定自定义数据文件（放在子命令前或后都可以）。

### `list`：列出画风

```bash
python -B style_mixer.py list                  # 全部画风，文本行输出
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

说明：部分文档里的 `image-gen-tool` 是占位命令示例，请换成你自己的图像生成工具或 API 客户端；参考图、参考板与批量出图脚本均未随包附带，请自行准备参考样本。

## 版权、图片与商标声明

- **不附带任何第三方图片。** 仓库内全部是文本文件（`.md`、`.json`、`.csv`、`.py`、`.yml` 等）。文档中提到的参考板、博物馆扫描图、游戏截图、动画截图、样张图片均**不在**本仓库分发。参考素材请自行准备并核对授权，商用前尤其要逐张确认；传统国画类参考可优先用公版博物馆图库。
- **许可证范围。** `LICENSE` 的 MIT 许可证适用于本仓库的代码与原创文本说明。
- **风格与商标名仅作描述性参考。** 文中出现的《原神》（Genshin Impact）、《攻壳机动队》、EVA（新世纪福音战士）、Minecraft（我的世界）、City Pop 等名称仅用于描述视觉语法（线重、阴影、配色、肌理）以辅助写提示词，相关商标与知识产权归各自权利人所有（例如原神 / Genshin Impact 相关商标权归米哈游 / HoYoverse）。本项目**与米哈游 / HoYoverse 及其他游戏、动画或品牌权利方均无隶属、赞助或背书关系**。商用作品中请勿在未获授权时生成或分发受版权保护的角色形象与标志。
- 梵高与竹久梦二（Takehisa Yumeji）均为去世已久的艺术家，其作品在许多法域已进入公有领域；从博物馆或档案馆下载高清扫描件时，仍需留意图站自身的使用条款。

## 测试方法

使用 Python 标准库 `unittest`，不需要第三方测试框架：

```bash
python -B -m unittest discover -s tests -v
```

加 `-B`（或设 `PYTHONDONTWRITEBYTECODE=1`）可避免在工作树留下 `__pycache__` 和 `.pyc`。测试覆盖：Skill 纯文本结构与数量、`INDEX.csv` 与磁盘文件数/字节数一致、`data/styles.json` 字段与纯净度、子进程跑 CLI（含 `--out` 写临时目录并自动清理、`--data` 自定义路径、与 cwd 无关）、内部敏感串扫描，以及全仓 UTF-8 无 BOM、LF 无 CR 检查。

## 启用 CI

GitHub Actions workflow 放在 `ci/test.yml`，**而不是 `.github/workflows/test.yml`**，原因是发布用的 token 没有 `workflow` scope，直接提交到 `.github/workflows/` 会被 GitHub 拒绝。

推送仓库后如需开启 CI：

1. 把 `ci/test.yml` 移动到 `.github/workflows/test.yml`（可用 GitHub 网页端操作，或用带 `workflow` scope 的凭证提交）。
2. 提交并推送这次移动。之后 push 和 pull request 都会在 Python 3.10 与 3.12 上自动运行 `python -B -m unittest discover -s tests`。
