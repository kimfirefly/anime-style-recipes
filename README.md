# anime-style-recipes

Text-only anime / illustration style recipes and an offline prompt mixer, written primarily in Chinese for illustration and hand-drawn MV (手书) creators.

This repository contains two parts:

1. **`skills/`** — **31 text-only art-style skills** in Agent Skills / Claude Code compatible format (`SKILL.md` + `references/*.md` and `references/*.json`). Each skill ships detailed prompt libraries, style specifications, QA checklists, and/or translation and pitfall notes under `references/`. No reference-board images or sample images are included.
2. **`style_mixer.py` + `data/styles.json`** — a zero-dependency, offline Python CLI ("style mixer") that lists styles, exports structured style recipes, and composes final prompts by joining a pure style prompt with your own character description. The built-in recipe library holds **all 38 recipes** (IDs `E01`–`E38`, `count: 38`). Every style entry carries a boolean `verified` marker.

### How the 31 skills relate to the 38 recipes

They are two complementary collections, **not a one-to-one mapping**:

- The **31 skills** are self-contained agent skill packs. Beyond short prompt templates, they include longer reference files (prompt libraries, parameter tables, QA checklists, style bibles, pitfalls, and model-translation notes) intended to be read and applied by an agent or a human illustrator.
- The **38 recipes** in `data/styles.json` are the complete built-in prompt library of `style_mixer.py` (`E01` through `E38`, the full set of 38). Each recipe is a compact pure-style text prompt ready to be combined with `--character` on the command line. Their themes overlap with several of the 31 skills, but their wording, granularity, and provenance differ — there are 38 recipe entries and 31 skill packs, and neither set is a subset file of the other.

Both parts were cleaned from internal working notes: embedded character-appearance paragraphs were removed from recipe `prompt` fields, local filesystem paths and external reference-board references were replaced with generic wording, and internal tool names and filenames were removed or generalized. Everything is pure text, works offline, and calls no external image-generation API.

## Contents

- [Repository layout](#repository-layout)
- [The 31 style skills](#the-31-style-skills)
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
INDEX.csv                  # Skill index (31 rows) with text file count and byte size
style_mixer.py             # Offline CLI (standard library only)
data/styles.json           # All 38 offline style recipes (E01–E38)
ci/test.yml                # GitHub Actions workflow template (see "Enabling CI")
tests/test_recipes.py      # stdlib unittest suite
skills/<skill-name>/       # 31 skill directories (SKILL.md + references/)
```

`INDEX.csv` has columns `skill,topic,category,file_count,total_bytes,description`, sorted alphabetically by `skill`. `file_count` and `total_bytes` are computed from the actual packaged text files on disk. Only `SKILL.md` and `references/` text files (`.md`, `.json`) are packaged for each skill — scripts, image samples, local reference boards, and internal planning spreadsheets are excluded.

## The 31 style skills

Grouped by theme (all 31 directory names are exact and listed once):

### 1. Eastern & traditional painting (3)

| Skill directory | Topic |
|---|---|
| `ai-guohua-style` | Chinese classical / guohua painting (literati landscape, gongbi, ink wash, blue-green landscape) |
| `ukiyo-e-japanese-painting-illustration` | Ukiyo-e woodblock and Japanese painting traditions (Hokusai, Hiroshige, Rinpa, etc.) |
| `taisho-romance-illustration` | Taisho romance / Takehisa Yumeji-inspired bijin-ga and decorative layouts |

### 2. Western movements, decorative art & modern art (11)

| Skill directory | Topic |
|---|---|
| `van-gogh-impressionist-illustration` | Van Gogh impasto / Impressionism (thick paint, broken color) |
| `art-nouveau-illustration` | Art Nouveau (whiplash curves, botanical ornament, decorative posters) |
| `cubist-illustration` | Cubism (geometric facets, multiple viewpoints) |
| `expressionist-illustration` | Expressionism (distortion, angular agitated brushwork, color clashes) |
| `fauvist-illustration` | Fauvism (high-saturation non-naturalistic color, flat color blocks) |
| `abstract-expressionist-illustration` | Abstract Expressionism (action painting, drips, color fields) |
| `surrealist-illustration` | Surrealism (dream logic, impossible juxtaposition, automatism) |
| `dada-illustration` | Dada (readymades, photomontage, anti-art layout) |
| `pop-art-illustration` | Pop Art (screenprint, Ben-Day dots, commercial palette, repetition) |
| `postmodern-illustration` | Postmodern / contemporary (appropriation, collage narrative, mixed media) |
| `conceptual-art-illustration` | Conceptual art (ready-made logic, text and idea over visual polish) |

### 3. Anime, retro print & Soviet graphic visuals (8)

| Skill directory | Topic |
|---|---|
| `cel-gits-citypop-illustration` | Cel animation / Ghost-in-the-Shell-inspired sci-fi / City Pop |
| `genshin-illustration` | Genshin-inspired anime splash art and environment style |
| `shoujo-manga-illustration` | Shoujo manga (color pages, screentone black-and-white pages) |
| `y2k-internet-illustration` | Y2K / early Web 1.0 internet aesthetics |
| `millennium-eva-illustration` | Millennium-era TV anime and EVA/GAINAX-style cel grammar |
| `rubber-hose-animation-illustration` | 1920s–1930s rubber-hose cartoon style (pie eyes, glove hands, tube limbs) |
| `soviet-constructivist-illustration` | Soviet constructivism / propaganda and space-age posters |
| `soviet-treasure-island-illustration` | 1988 Soviet animated feature *Treasure Island* style (bold outlines, engraving hatching, grotesque charm) |

### 4. Picture books, chibi, pixel, craft & folklore/horror themes (9)

| Skill directory | Topic |
|---|---|
| `ai-picture-book-illustration` | Children's picture books (style consistency across pages) |
| `chibi-cute-character-illustration` | Chibi / super-deformed cute characters (7 sub-types from standees to line-art bases) |
| `flora-illustration` | Flowers and botanical illustration |
| `christmas-illustration` | Christmas motifs and holiday cards |
| `halloween-illustration` | Halloween motifs and folk patterns |
| `marionette-puppet-illustration` | Marionette / puppet theatre and shadow-puppet silhouettes |
| `pixel-minecraft-8bit-illustration` | Voxel block and 8-bit pixel art style |
| `absurdist-illustration` | Absurdism illustration (low-saturation everyday strangeness) |
| `inun-mura-illustration` | "Inun-mura" folklore-horror village style (veiled shrine maidens, higanbana, torii tunnels, village-rules typography) |

## Style mixer CLI

Requires Python 3.10+ (tested on Python 3.12). Standard library only; no third-party packages and no external image-generation calls.

The default data file is `data/styles.json` resolved relative to `style_mixer.py` itself, so commands work from any working directory. Pass `--data PATH` to use your own `styles.json` (accepted either before or after the subcommand).

### `list`

```bash
python -B style_mixer.py list                  # all 38 recipes, plain text
python -B style_mixer.py list --verified       # only verified=true recipes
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

Notes:
- Placeholders such as `image-gen-tool` in command examples stand for your own image generation tool or API client — this repository does not bundle one.
- Reference images, sample boards, and helper scripts are not bundled. Where skill texts cite pixel-statistic thresholds from historical runs, the numbers and measurement definitions are kept as reference baselines, and scripts/images must be prepared or implemented by you if you want to recompute them.

## Copyright, images, and trademarks

- **Zero third-party images bundled.** This repository contains only text files (`.md`, `.json`, `.csv`, `.py`, `.yml`, plus plain-text dotfiles and `LICENSE`). Reference boards, museum scans, game screenshots, anime stills, and sample images referenced in historical notes are **not** distributed here. Prepare your own reference samples and check their licenses before use, especially for commercial projects. Public-domain museum collections are a good source for traditional painting references.
- **Costs and external services.** The repository itself is free under MIT and runs offline, but actually generating images with external models or APIs may incur fees charged by those providers; no pricing, credits, or generation service is included.
- **License scope.** The MIT license in `LICENSE` applies to the code and original text documentation in this repository.
- **Style and trademark names are descriptive references only.** Names such as *Genshin Impact* (原神), *Ghost in the Shell* (攻壳机动队), *EVA* / *Neon Genesis Evangelion*, *Minecraft*, *Popotan*, and *Treasure Island* (1988 Soviet animation) are used to describe visual grammar (line weight, shading, palette, texture) for prompt writing. All related trademarks and IP rights belong to their respective owners (for example, Genshin Impact and 原神 are trademarks of miHoYo / HoYoverse; Minecraft is a trademark of Mojang / Microsoft; EVA belongs to its respective rights holders). This project is **not affiliated with, endorsed by, or sponsored by** miHoYo / HoYoverse, GAINAX, Mojang / Microsoft, or any other game, anime, or brand owner. Do not prompt for or redistribute copyrighted characters or logos in commercial work without permission.
- Van Gogh and Takehisa Yumeji (竹久梦二) are deceased artists whose works are in the public domain in many jurisdictions; when fetching high-resolution scans from museums or archives, check the scan site's own usage terms. *Absurdist* reference notes mention twentieth-century animation titles and artists as compositional inspirations; related rights remain with their owners.

## Running tests

Uses `unittest` from the standard library only (no third-party test runner needed):

```bash
python -B -m unittest discover -s tests -v
```

Passing `-B` (or setting `PYTHONDONTWRITEBYTECODE=1`) keeps `__pycache__` and `.pyc` files out of the working tree. The tests cover skill text-only structure (31 skills, frontmatter `name` match), `INDEX.csv` consistency with disk (31 rows), `data/styles.json` cleanliness (38 entries), CLI behavior via subprocesses (including `--out` into a temporary directory and `--data` overrides), absence of internal sensitive strings, and UTF-8 / LF formatting with no images or stray `.py` files.

## Enabling CI

The GitHub Actions workflow is stored at `ci/test.yml` **rather than `.github/workflows/test.yml`** because the release token used to publish this repository does not have the `workflow` scope.

To enable CI after pushing:

1. Move `ci/test.yml` to `.github/workflows/test.yml` (for example via the GitHub web UI, or with a git credential/token that has `workflow` scope).
2. Commit and push that move. GitHub Actions will then run `python -B -m unittest discover -s tests` on Python 3.10 and 3.12 for pushes and pull requests.

---

## Qwen model adaptation add-ons and pixel post-processing tool

All original, mature prompt templates are preserved verbatim. To make the library easier to use across different models, optional **Qwen `qwen-image-3.0` tested adaptation add-ons** have been appended at the end of the relevant `prompt-library.md` files (8 skills), alongside model-difference notes and suggestions appended to `pitfalls.md`. None of these change the original templates, so models and workflows you are already happy with are unaffected.

Highlights from `qwen-image-3.0` runs (all at `size=1024*1024`, `prompt_extend=false`, `watermark=false`, **single-sample comparison n=1**, human visual review against the skill QA points):

- Surrealism and postmodernism recipes improved from **2.0 (D) to 4.5 (A)** by replacing abstract concept words with concrete impossible objects or specific collage fragments.
- Constructivism improved from **3.0 (C) to 4.5 (A)** by replacing a `headline` instruction with a blank solid vermilion rectangle reserved for later typography, removing pseudo-Cyrillic lettering and five-pointed stars.
- Ukiyo-e improved from **3.0 (C) to 4.0 (B)** by switching the subject to a straight bird's-eye view of parallel rooftops and flat-bottomed boats, which eliminated title cartouches, seals, and vanishing-point perspective more reliably than `no text` alone.
- Rubber-hose cartoon improved from **3.0 (C) to 4.0 (B)** by spelling out solid black pie-cut eyes with a sharp white wedge cutout; chibi also improved (2.5 C to 3.5 B), though it landed around 2.1 heads tall rather than 2.4.

Practical tips:
- **Aspect ratio:** API `size` settings take priority over ratio wording inside prompts. When changing canvas proportions, update `size` (and align composition phrasing) rather than editing ratio text alone.
- **Rate limits:** for batch generation, keep concurrency low (recommended **concurrency <= 2**) with backoff and retry logic to avoid throttling.
- **Pixel post-processing tool:** `tools/pixel_postprocess.py` is bundled at the repository root (requires `Pillow`, install via `pip install Pillow`). It converts a generated image to an exact color count and strict integer-grid pixels using nearest-neighbor resize, palette quantization without dithering, and nearest-neighbor upscale. Example: `python tools/pixel_postprocess.py input.png -o pixel_out.png --grid 64 --colors 16 --scale 16`. It lives outside `skills/`, so it is **not** counted in the per-skill `INDEX.csv` statistics.
