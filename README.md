# anime-style-recipes

Text-only anime / illustration style recipes and an offline prompt mixer, written primarily in Chinese for illustration and hand-drawn MV (手书) creators.

This repository contains two parts:

1. **`skills/`** — **13 text-only art-style skills** in Agent Skills / Claude Code compatible format (`SKILL.md` + `references/*.md` and `references/*.json`). No reference-board images or sample images are included.
2. **`style_mixer.py` + `data/styles.json`** — a zero-dependency, offline Python CLI ("style mixer") that lists styles, exports structured style recipes, and composes final prompts by joining a pure style prompt with your own character description. Every style entry carries a boolean `verified` marker.

The style recipes and the skill texts were cleaned from internal working notes: embedded character-appearance paragraphs were removed from the style `prompt` field, local filesystem paths and external reference-board references were replaced with generic wording, and internal file names were removed. It is pure text, has no image copyright baggage from bundled samples, and works offline.

## Contents

- [Repository layout](#repository-layout)
- [The 13 style skills](#the-13-style-skills)
- [Style mixer CLI](#style-mixer-cli)
- [Meaning of `verified`](#meaning-of-verified)
- [Using the skills with an agent](#using-the-skills-with-an-agent)
- [Copyright, images, and trademarks](#copyright-images-and-trademarks)
- [Running tests](#running-tests)
- [Enabling CI](#enabling-ci)

## Repository layout

```text
LICENSE
.gitattributes
.gitignore
README.md                  # English overview (this file)
README.zh.md               # Chinese documentation
INDEX.csv                  # Skill index with text file count and byte size
style_mixer.py             # Offline CLI (standard library only)
data/styles.json           # 38 pure-style recipes, no bundled character block
ci/test.yml                # GitHub Actions workflow template (see "Enabling CI")
tests/test_recipes.py      # stdlib unittest suite
skills/<skill-name>/       # 13 skill directories (SKILL.md + references/)
```

`INDEX.csv` has columns `skill,topic,category,file_count,total_bytes,description`. `file_count` and `total_bytes` are computed from the actual packaged text files on disk. The source collection contains 13 skills, and all 13 are included here.

## The 13 style skills

| Skill directory | Topic | Sub-types |
|---|---|---|
| `ai-guohua-style` | Chinese classical / guohua painting | Literati landscape, gongbi flower-bird, ink figure, blue-green landscape, anime×guohua, title cards |
| `ai-picture-book-illustration` | Children's picture books | Four-part style formula + cross-page character consistency |
| `cel-gits-citypop-illustration` | Cel animation / Ghost-in-the-Shell-inspired sci-fi / City Pop | Cel craft, sci-fi light and backgrounds, City Pop palette |
| `christmas-illustration` | Christmas motifs | Cel key visual, hand-drawn greeting cards, retro limited-palette print |
| `flora-illustration` | Flowers and botanical illustration | Single-flower close-up, bouquet still life, scene flowers |
| `genshin-illustration` | Genshin-inspired anime splash / environment art | Character splash art, environments, anime MV panels |
| `halloween-illustration` | Halloween | Flat illustration, cel characters, folk patterns |
| `marionette-puppet-illustration` | Marionette / puppet theatre | String-puppet characters, theatre backgrounds, shadow-puppet silhouettes |
| `shoujo-manga-illustration` | Shoujo manga | Color pages, black-and-white screentone pages, anime MV adaptation |
| `soviet-constructivist-illustration` | Constructivism / Soviet poster / space-age poster | Constructivism, socialist realism, poster typography |
| `taisho-romance-illustration` | Taisho romance / Takehisa Yumeji style | Yumeji-style bijin-ga, geometric children's art, Taisho decorative layouts |
| `van-gogh-impressionist-illustration` | Van Gogh / Impressionism | Impasto realism, broken-color brushwork, anime translation |
| `y2k-internet-illustration` | Y2K / early Web 1.0 internet | Material planes, Web 1.0 interfaces, early-internet anime scenes |

## Style mixer CLI

Requires Python 3.10+ (tested on Python 3.12). Standard library only; no third-party packages and no external image-generation calls.

The default data file is `data/styles.json` resolved relative to `style_mixer.py` itself, so commands work from any working directory. Pass `--data PATH` to use your own `styles.json` (accepted either before or after the subcommand).

### `list`

```bash
python -B style_mixer.py list                  # all styles, plain text
python -B style_mixer.py list --verified       # only verified=true styles
python -B style_mixer.py list --grep 水墨       # keyword filter (id/name/family/type/prompt)
python -B style_mixer.py list --json           # JSON array of matching entries
```

Real output of `python -B style_mixer.py list --verified`:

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

### `spec`

Exports a structured recipe for one style as JSON (includes metadata, base pure-style `prompt`, and `N` shot-variant prompts). Shot lines are inserted before the trailing negative ("不要..." / "负向...") lines. It only prints JSON to stdout; it writes a file **only** when `--out` is given (no implicit `_spec/` cache directory is created).

Real output of `python -B style_mixer.py spec E08 --variants 1 --json`:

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

To save to a file, pass `--out PATH` (parent directories are created as needed).

### `prompt`

Combines the pure-style `prompt` from `data/styles.json` with an optional `--character` string (default: empty). Trailing newlines of the style text are normalized, and the character text is inserted before the negative-prompt tail so exclusion lines stay last.

Real output of `python -B style_mixer.py prompt E03 --character "a silver-haired girl in a white beret"`:

```text
中国水墨写意人物画，放笔皴擦，衣纹几笔交代，脸点到为止。
衣摆用几笔果断的枯笔写就，水墨渲染，笔触肌理，墨色由浓黑渐变到淡灰，湿墨在生宣上洇开并可见纤维，大面积留白，人物置于下三分之一，构图偏置，静谧雾气氛围，竖幅立轴。
a silver-haired girl in a white beret
不要饱和色、不要现代物件、不要文字、不要书法、不要落款、不要印章、不要边框、不要多余人物。
```

Without `--character`, `prompt` outputs only the pure style text — no character appearance and no character names:

```bash
python -B style_mixer.py prompt E03
python -B style_mixer.py prompt E03 --character "角色描述" --out out/prompt.txt
```

## Meaning of `verified`

- `verified: true` (`verified=yes` in `list`): the recipe has a historical run record where images were generated and inspected (12 of 38 entries). Historically these runs used specific image models and a specific test character; that test character is **not** embedded in `data/styles.json`.
- `verified: false` (`verified=no`): the recipe was written from the style grammar but was not part of the verified batch (26 of 38 entries). Try it on your target model and judge the output yourself.

`note` preserves practical tips from those runs (for example how Doubao / 豆包 handles calligraphy or palette constraints, or a note about MiniMax-H3-Image for E37). Model names in notes are experience notes only — this CLI never calls any model API. One entry (`E37`) originally relied on two reference images; its pure-text `prompt` keeps the medium, line, shading, palette, paper, and negative specifications, so supplying character details via `--character` is recommended.

## Using the skills with an agent

Each directory under `skills/` is a self-contained Agent Skill with YAML frontmatter (`name`, `description`) and reference files under `references/`.

To use with Claude Code or a compatible agent, copy the skill folders you want into your skills directory, for example:

```bash
mkdir -p .claude/skills
cp -r skills/your-chosen-skill .claude/skills/
```

Note: `ai-guohua-style` in particular contains generic placeholders such as `image-gen-tool` for CLI command examples — replace them with your own image generation tool or API client. Reference images, sample boards, and batch scripts are not bundled; prepare reference samples yourself.

## Copyright, images, and trademarks

- **Zero third-party images bundled.** This repository contains only text files (`.md`, `.json`, `.csv`, `.py`, `.yml`, etc.). Reference boards, museum scans, game screenshots, anime stills, and sample images referenced in the skill notes are **not** distributed here. Prepare your own reference samples and check their licenses before use, especially for commercial projects. Public-domain museum collections are a good source for traditional painting references.
- **License scope.** The MIT license in `LICENSE` applies to the code and original text documentation in this repository.
- **Style and trademark names are descriptive references only.** Names such as *Genshin Impact* (原神), *Ghost in the Shell* (攻壳机动队), *EVA* / *Neon Genesis Evangelion*, *Minecraft*, and *City Pop* are used to describe visual grammar (line weight, shading, palette, texture) for prompt writing. All related trademarks and IP rights belong to their respective owners (for example, Genshin Impact and 原神 are trademarks of miHoYo / HoYoverse). This project is **not affiliated with, endorsed by, or sponsored by** miHoYo / HoYoverse or any other game, anime, or brand owner. Do not prompt for or redistribute copyrighted characters or logos in commercial work without permission.
- Van Gogh and Takehisa Yumeji (竹久梦二) are deceased artists whose works are in the public domain in many jurisdictions; when fetching high-resolution scans from museums or archives, check the scan site's own usage terms.

## Running tests

Uses `unittest` from the standard library only (no third-party test runner needed):

```bash
python -B -m unittest discover -s tests -v
```

Passing `-B` (or setting `PYTHONDONTWRITEBYTECODE=1`) keeps `__pycache__` and `.pyc` files out of the working tree. The tests cover skill text-only structure, `INDEX.csv` consistency with disk, `data/styles.json` cleanliness, CLI behavior via subprocesses (including `--out` into a temporary directory and `--data` overrides), absence of internal sensitive strings, and UTF-8 / LF formatting.

## Enabling CI

The GitHub Actions workflow is stored at `ci/test.yml` **rather than `.github/workflows/test.yml`** because the release token used to publish this repository does not have the `workflow` scope.

To enable CI after pushing:

1. Move `ci/test.yml` to `.github/workflows/test.yml` (for example via the GitHub web UI, or with a git credential/token that has `workflow` scope).
2. Commit and push that move. GitHub Actions will then run `python -B -m unittest discover -s tests` on Python 3.10 and 3.12 for pushes and pull requests.
