# 提示词库 · Y2K / 早期互联网

**模板结构**（四段式 + 三个附加字段）：
```
媒介 medium | 技法 technique | 审美 aesthetic | 氛围 mood
主体 subject | 色板 palette | 背景 background | 负向 negative
```
四段顺序不能省。少一段，AI 会自己补默认值，通常补成现代默认值。

**使用规则**：只改「主体句」和「色板」，其余原样抄。批量时模板完全一致，只换主体句，避免批次漂移。

---

## A-1｜铬金属 + 全息平面稿（已验证：y2k-A1-chrome-holo.jpg / y2k-A1-cdcover-chrome-holo-v2.jpg）

```text
medium: 1999 printed CD cover art, offset print on glossy card | technique: flat vector
poster, hard-edged color zones, posterized, flat 5-color separation, flat front-facing
orthographic view, the square printed cover fills the entire frame edge to edge |
aesthetic: Y2K millennium chrome and holographic, Frutiger-era techno-optimism, glossy
optimistic turn of the millennium | subject: chrome bubble letterforms, decorative
pseudo-letterforms, illegible, across the upper third, the chrome fill of every letter cut
into seven flat horizontal bands that end exactly at the letter outline, one crisp pale
highlight along the lower edge of the letters, the area around the wordmark flat solid
charcoal black and not banded; below, a hard-edged iridescent field split into four flat
rectangular blocks of hot pink, violet, cyan and champagne gold, every block one single
solid flat color with no gradient no swirl no sheen inside it; a narrow horizontal black
strip along the bottom right edge holds one small four-point starburst sparkle about 15
percent of frame, thin needles, horizontal needle 1.3 to 1.5 times the vertical; a flat
chrome silver lozenge and a small translucent candy shape | palette: chrome silver #E4E8F0
#8E97A8 #2A2E38 #C9CFD9 #6E7684 #14161C, hot pink #FF1493, violet #7B68EE, cyan #40E0D0,
champagne gold #E8C05A | negative: no smooth gradient rainbow, no gradient inside a color
block, no iridescent swirl inside a block, no rainbow gradient strip, no iridescent sheen
band, no full width background stripes, no soft blur, no neon glow bloom, no purple to blue
gradient background, no photorealistic render, no modern minimal flat design, no drop shadow
blur, no readable text, no extra letters, no perspective, no tilted sleeve, no paper edges,
no shadow of the object, no studio backdrop, no white margin, ink misregistration, paper grain,
visible halftone dots
```
生效点：`hard-edged color zones, posterized` + `no smooth gradient rainbow`。
**三条必写约束**（每条都对应一次返工）：
- **视角锁**（pitfalls #9）：不写 `flat front-facing orthographic view, ... fills the entire frame edge to edge`，AI 会把封面拍成「白桌上的一件 CD 盒」。
- **色带终止**（pitfalls #10）：不写 `bands that end exactly at the letter outline` + `the area around the wordmark flat solid charcoal black and not banded`，整幅画面会变成横向条纹。
- **色块内无渐变**（pitfalls #11）：负向里只有 `no smooth gradient rainbow` 不够，必须补 `no gradient inside a color block, no iridescent swirl inside a block`。
- 星芒挂在 `a narrow horizontal black strip along the bottom right edge` 上，不要写 `on a pure black panel`（会出悬空黑方块）。

---

## A-2｜透明塑料产品图（已验证：y2k-A2b-translucent.jpg）

```text
medium: 1998 airbrushed product illustration for a computer catalog, silk-screen print
look on warm off-white paper | technique: smooth airbrush shading on the plastic surface
only, hard-edged highlight shapes, one flat shadow block | aesthetic: Y2K blobitecture,
friendly toy-like translucent plastic industrial design, 1998 Apple iMac advertising |
subject: a rounded egg-shaped all-in-one computer with a dome CRT screen, candy blue
translucent plastic shell, the internal tube and circuit board faintly visible through the
transparent casing, a translucent candy orange tinted hinge, dark navy vents, a round
speaker grille of tiny dots, a small translucent purple floppy slot, pure white specular
highlight wedge across the upper left of the shell, darker syrup-blue pooling at the base |
palette: candy blue #6C8FE0, shell edge navy #2A3F7A, candy orange #E86A2B, silver #C0C0C0,
ink #16202E | background: flat solid warm off-white #F4F0E6, no gradient, no vignette |
negative: no flat vector cartoon, no thick cartoon outline, no abstract shape, no modern
minimal illustration, no glossy 3d render, no lens flare, no soft drop shadow, no studio
backdrop gradient, no readable text, ink misregistration, paper grain, visible halftone dots
```
**这条是踩坑改出来的**，见 pitfalls #1、#2。三个不可省：
1. 点名真实物件（`rounded egg-shaped all-in-one computer`），不要只写 "translucent computer"
2. 写 `internal parts visible through the transparent casing`，否则不透明
3. 媒介用 `airbrushed product illustration`，不要用 `flat graphic illustration with bold outline`

---

## B-1｜Web 1.0 个人主页（已验证：y2k-B1-website.jpg）

```text
medium: screenshot of a 1999 personal homepage, 800x600 viewport, 12px bitmap-era text |
technique: hard-edged flat web layout, nested table structure, one pixel borders, tiled
repeating background pattern, no gradients | aesthetic: Web 1.0 dial-up portal, hand-made
amateur home page, cluttered but organized | subject: a narrow left sidebar 100px wide
filled with a vertical stack of tiny colorful 88x31 pixel badges, a top banner strip 60px
tall with a chrome gradient heading, a row of five beveled gray navigation buttons, a
centered column of blue underlined hyperlinks with small triangle bullets, a pixelated
visitor counter box at the bottom | palette: page white #FFFFFF, link blue #0000EE,
visited purple #551A8B, bevel gray #C0C0C0, badge magenta #FF00FF, badge green #008000 |
negative: no modern website, no responsive layout, no card grid, no rounded corners, no
soft shadow, no gradient buttons, no hero image, no icon font, no paragraphs of readable
body text, no blurry photo, ink misregistration, paper grain, visible halftone dots
```
生效点：`nested table structure, one pixel borders, tiled repeating background pattern` + `88x31 pixel badges` + `pixelated visitor counter`。
**关于 `no readable text`**：直接写它会把**访问计数器的七段数码一起压掉**。想保留可读的计数器数字（对手书参考反而有用，能照抄）就写 `no paragraphs of readable body text`；只想留结构不要字，就写 `no readable text`。二者不能同时出现。

---

## B-2｜88×31 徽章表（已验证：y2k-B2b-badges.jpg）

```text
medium: 1998 web button collection sheet, flat front-facing scan of a printed sheet,
orthographic straight-on view | technique: strict pixel art, four-color palette per badge,
one pixel hard edges, ordered dithering, no anti-aliasing | aesthetic: early web culture,
amateur fan-made kitsch, earnest | subject: twenty tiny rectangular 88 by 31 pixel badges
in a four column by five row evenly spaced grid, sheet fills the entire frame edge to edge,
each badge has a small pixel icon on the left and two lines of tiny dot-matrix lettering on
the right, assorted saturated background colors magenta, green, cyan, yellow and red, one
badge reading NEW in a starburst | palette: #FF00FF, #008000, #00FFFF, #FFFF00, #FF0000,
#000000, #FFFFFF | negative: no perspective, no tilted sheet, no paper edges, no shadow of
the sheet, no desk background, no smooth gradient, no anti-aliasing, no rounded corners,
no 3d, no photorealistic, no modern ui, visible halftone dots, paper grain
```
**坑**：不给 `flat front-facing orthographic view, sheet fills the entire frame`，AI 会拍成"桌上的一张纸"（见 pitfalls #3）。

---

## C-1｜二次元角色 × 自己的主页（已验证：y2k-C1b-anime-web.jpg）

```text
medium: 2001 anime cel illustration, hand inked line art with flat gouache color on paper |
technique: strict four layer cel shading, flat two tone skin with a hard shadow boundary
and no gradient inside the shadow, cool violet shadow color, hard-edged highlight shapes |
aesthetic: turn of the millennium Japanese anime, cute soft character design against early
web culture, Y2K | subject: a cheerful teenage girl with a short bob haircut in a school
uniform standing in the corner of her own homemade homepage, drawn in front of a flat
bevelled gray navigation bar, a row of tiny colorful pixel badges, a small pixel visitor
counter, a chrome gradient title bar, and a simple painted bedroom corner with a beige CRT
monitor | palette: skin warm #F7D9C0, hair violet brown #8E6BA8, uniform navy #2B3A67,
chrome silver #C0C0C0, hot pink accent #FF4FA3 | negative: no soft airbrush shading, no
gradient on skin or face, no glossy 3d render, no big soft gradients, no lens flare bloom,
no photorealistic, no smooth vector art, no modern anime, no readable text, ink
misregistration, paper grain, visible halftone dots
```
**两个必写项**：`flat two tone skin with a hard shadow boundary`（防皮肤软渐变）、`no modern anime`（防现代萌系大眼）。
若仍偏现代，再补：`simple round eyes, small nose and mouth, minimal facial features`。

---

## C-2｜千禧年房间背景美术（已验证：y2k-C2-room.jpg）

```text
medium: 2000 anime background painting, opaque gouache and colored pencil on board |
technique: flat color blocks, no realistic perspective, warm foreground against cool
background, painted edge texture | aesthetic: 2000s anime room background art, cozy
cluttered teenager bedroom, Y2K | subject: a corner of a 2000 bedroom with a beige CRT
monitor showing a blue screen, a stack of jewel cases, a gashapon capsule toy machine, a
wall of small colorful posters, a flip phone and a can of soda on the desk, a tangled
cable, strong late afternoon light through a window blind casting hard stripes on the floor |
palette: beige #C8B49A, CRT beige gray #D6D0C4, sky blue #8FB8DC, warm orange light
#E8A85A, deep teal shadow #3E5A63 | negative: no photorealistic render, no 3d render, no
bokeh, no soft volumetric light, no smooth gradient wall, no modern furniture, no laptop,
no smartphone, no readable text, ink misregistration, paper grain, visible halftone dots
```
**道具清单要写死**，AI 自由发挥就会现代化成"极简北欧风卧室"。

---

## C-3｜分层出图：线稿 / 平铺 / 完成 / 对照（已验证：y2k-C3-line / flat / hl-y2k / hl-modern）

**适用**：要做上色练习、要教学分层逻辑、要对比年代感。**关键是先出一张完成版基准图，再用图生图锁住同一个人**。

**第 1 步**：出基准图（完成版，纯色背景，无道具）
```text
medium: 2001 anime cel illustration, hand inked line art with flat gouache color on paper |
technique: strict four layer cel shading, flat two tone skin with a hard shadow boundary and no gradient
inside the shadow, cool violet shadow color, hard-edged highlight shapes that are small dots and angled chips,
no soft gradients | aesthetic: turn of the millennium Japanese anime, cute soft character design, Y2K |
subject: a full body front view of a cheerful teenage girl with a short dark bob haircut and a small side
clip, large round eyes, wearing a glossy white vinyl cropped coat over a navy sailor collar dress with a hot
pink bow, holding a translucent pink bubble shaped handheld accessory, standing on plain warm off-white
paper, nothing else in the frame | palette: skin warm #F7D9C0, hair dark brown #6E4A6E, navy #2B3A67,
glossy white #F2EDE3, hot pink #FF4FA3, cool violet shadow #7B68A8 | background: flat solid warm off-white
#F4F0E6, no gradient, no vignette | negative: no soft airbrush shading, no gradient on skin or face, no
glossy 3d render, no big soft gradients, no lens flare bloom, no photorealistic, no smooth vector art, no
modern anime, no modern flat design, no background props, no scenery, no text, ink misregistration, paper
grain, visible halftone dots
```

**第 2 步**：把基准图当 `input_urls`，一次生成四个阶段。
本地文件先传临时链接：
```bash
TMP=$(image-gen-tool upload_temp_url y2k-C3-char-final.jpg | python3 -c "import sys,json;print(json.load(sys.stdin)['temp_url'])")
```
然后每个 request 都带 `"input_urls": ["<TMP>"]`，主体句统一以
`the same girl as in the reference image ... same pose and same proportions as the reference` 开头。

| 阶段 | technique 段要点 | negative 要点 |
|---|---|---|
| ① 线稿 | `uniform confident line weight, clean closed contours, visible construction lines left in, no shading, no color, no screentone` | `no color, no fill, no shading, no screentone` |
| ② 平铺 | `only two value steps, a flat base color and one hard-edged shadow shape with a sharp boundary, no highlight layer, no reflected light layer` | `no highlights, no specular highlight, no glossy shine` |
| ③ 千禧年完成 | 同基准图，但强调 `highlights drawn as small hard-edged round dots and angled chips of white, never as soft blurred sheen` | `no soft blurred sheen, no airbrush gloss, no large soft specular area` |
| ④ 现代对照 | `smooth airbrush gradient shading, large soft specular highlight areas, glossy soft gradient on skin` | `no flat cel shading, no hard shadow boundary, no crisp highlight dots, no visible halftone, no paper grain` |

**对照组要点**：④ 要**反向写**负向词（禁掉硬边和平涂），否则 AI 仍然按赛璐珞画，差异出不来。

---

```text
medium: 2001 hand drawn title card, brush pen and marker lettering on textured paper |
technique: hand lettered title with white outline, dark outer outline, one pixel hard
offset shadow, chrome fill made of five horizontal hatch bands | aesthetic: Y2K optimistic
technicolor, hand made zine energy, earnest and slightly clumsy | subject: a wide horizontal
title card, a hand drawn chrome bubble wordmark in the center left, to its right a strip of
beveled gray navigation buttons and a tiny pixel visitor counter, the whole card sitting on
a tiled diagonal stripe background with one small four point sparkle, the title area left
deliberately empty for clean lettering | palette: chrome #FFFFFF #E4E8F0 #8E97A8 #2A2E38,
hot pink #FF4FA3, beige gray #C0C0C0, ink #16202E | negative: no smooth gradient fill, no
neon glow, no soft blur shadow, no 3d render, no vector perfect lettering, no modern minimal
design, no readable text, ink misregistration, paper grain, visible halftone dots
```
**"the title area left deliberately empty for clean lettering"** 是关键：让 AI 留白，真字后期加。

---

## 通用负向词库（按需追加）

```
no smooth gradient rainbow      ← 全息/镭射
no soft blur / no drop shadow blur ← 那个年代没有模糊投影
no neon glow bloom              ← 现代 AI 味
no purple to blue gradient background ← AI 味头号来源
no photorealistic render        ← A/B 支
no 3d render                    ← C 支
no modern minimal flat design
no rounded corners              ← Bevel 是直角
no anti-aliasing                ← 像素支
ink misregistration, paper grain, visible halftone dots  ← 尾巴必加
```
**负向词要具体**：`no modern` 几乎无效，要写 `no responsive layout, no card grid, no rounded corners, no soft shadow`。

---

## 批量生成

```json
{
  "requests": [
    {
      "aspect_ratio": "1:1",
      "resolution": "1K",
      "output_file": "y2k-A1-chrome-holo.png",
      "prompt": "<上面模板全文>"
    }
  ]
}
```
调用：`image-gen-tool generate_image --args-file <json>`
成功后：`image-gen-tool get_asset_url <node_id>` → 取 `download_url` → curl 到本地。
批量放同一 `requests` 数组，单批 ≤ 8。
