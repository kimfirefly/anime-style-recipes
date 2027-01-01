# 实测踩过的坑 · Y2K / 早期互联网

全部来自真实出图（10 张，v1 → v2 迭代）。每条给**现象 → 根因 → 修法**，可直接抄进提示词。

---

### 1. 「透明塑料」是抽象词，AI 会自己发明形状

- **现象**：`translucent plastic computer` → 一个蓝色卡通团块，像水滴不像电脑（样张 `y2k-A2-translucent.jpg`）
- **根因**：AI 不认识"透明塑料电脑"这个概念，只能自由发挥
- **修法**：点名真实物件 + 写明内部可见
  ```
  a rounded egg-shaped all-in-one computer with a dome CRT screen, candy blue
  translucent plastic shell, the internal tube and circuit board faintly visible
  through the transparent casing
  ```

### 2. `flat graphic illustration with bold outline` 会被理解成现代卡通

- **现象**：想要丝网印刷 catalog 插画，出来是厚描边扁平卡通风
- **根因**："bold outline" 在现代插画语汇里 = 卡通
- **修法**：换媒介词 `1998 airbrushed product illustration, silk-screen print look on warm off-white paper`，并加负向 `no flat vector cartoon, no thick cartoon outline`

### 3. 像素表会被做成"一张放在桌上的纸"

- **现象**：徽章表带透视、纸张边、桌面阴影（样张 `y2k-B2-badges.jpg`）
- **根因**：没说视角
- **修法**：`flat front-facing scan of a printed sheet, orthographic straight-on view` + `sheet fills the entire frame edge to edge` + 负向 `no perspective, no tilted sheet, no paper edges, no shadow of the sheet`

### 4. AI 默认给皮肤上柔和喷笔渐变

- **现象**：角色像 2010 年代新番，不是 2001（样张 `y2k-C1-anime-web.jpg`）
- **根因**：`no soft airbrush shading` 单独写无效，权重不够
- **修法**：正向描述里写死 `flat two tone skin with a hard shadow boundary and no gradient inside the shadow`

### 5. 背景渐变禁不掉

- **现象**：负向词写了 `no gradient background`，出来仍有柔和渐变
- **根因**：负向词对背景权重低
- **修法**：把背景当**独立字段**写：`background: flat solid warm off-white #F4F0E6, no gradient, no vignette`

### 6. `no readable text` 挡不住短标签，但会压掉访问计数器的数字

- **现象**：徽章上的短英文被渲染成可读文字（"GEOCITIES"、"JOIN ME"）
- **判断**：**这反而是加分项**——当年真实徽章就是能读的。只是大标题字不可控
- **修法**：大标题靠留白：`the title area left deliberately empty for clean lettering`；徽章短标签允许 AI 发挥
- **反向坑**：`no readable text` 会把**访问计数器的七段数码一起压掉**。想让计数器可读（对手书参考反而有用，能抄）就改成 `no paragraphs of readable body text`

### 7. 星芒会被画得过大过干净

- **现象**：星芒占满画面、纯白、没有针状结构
- **修法**：`a small four-point sparkle, about 15 percent of frame, thin needles, horizontal needle 1.3 to 1.5 times the vertical`
- **配套坑**：`on a pure black panel` 会生成一个**悬空的黑色方块**。改成 `a narrow black strip along the bottom right edge`，星芒才有归属

### 8. 系列图会风格漂移

- **现象**：同一批里有的偏印刷、有的偏 3D
- **根因**：批量时逐条微调了提示词
- **修法**：模板一字不动，只换「主体句」；偏差的那张单独重跑

### 9. A 支「CD 封面」会被拍成一件实物

- **现象**：AI 理解成"给一张 CD 盒拍照"，出来是白桌上的实物，带透视、纸边、投影、摄影棚白背景
- **修法**：加视角锁 `flat front-facing orthographic view, the square printed cover fills the entire frame edge to edge` + 负向 `no perspective, no tilted sleeve, no paper edges, no shadow of the object, no studio backdrop`

### 10. 铬色带会漫延成整幅背景条纹

- **现象**：`chrome wordmark built from seven horizontal bands` → AI 把整幅画面画成横向条纹带，文字淹没在条纹里
- **根因**：没说色带在哪终止
- **修法**：写 `seven flat horizontal bands that end exactly at the letter outline` + `the area around the wordmark is flat solid charcoal black, not banded`

### 11. `no smooth gradient rainbow` 挡不住色块**内部**的虹彩晕

- **现象**：四个硬边色块的颜色是对的，但块与块之间渗出一圈彩虹柔光
- **修法**：负向里补 `no gradient inside a color block, no iridescent swirl inside a block, no rainbow gradient strip, no iridescent sheen band`
- **验收**：取色实测每个色块的纯色占比应 > 90%（实测合格值：10.8% / 10.7% / 8.3% / 10.0% 为各块画面占比，四块均为单色无渐变）

### 12. 提示词里的 hex 不被严格遵守

- **现象**：指定链接蓝 `#0000EE`，成图实测落在 ≈`#010088`（印刷做旧会整体偏移）
- **判断**：这是**风格内的正常偏差**，不要为了追 hex 去返工
- **修法**：色值只用来给方向，最终以**取色实测**为准；参考板里的色值同样来自取色而非记忆

### 13. 图生图锁角色时，主体句必须显式引用参考图

- **现象**：用 `input_urls` 传了基准图，但描述里没点明"同一个人"，出来是另一个人、另一个姿势
- **修法**：主体句以 `the same girl as in the reference image ... same pose and same proportions as the reference` 开头，其余照常写
- **附加**：图生图时**换媒介词**（如线稿版要禁掉 color/fill），否则 AI 会把参考图的成品配色一起带过来

### 14. 做「现代对照组」必须反向写负向词

- **现象**：想画一张现代柔光对照，出来还是硬边赛璐珞，差异做不出来
- **根因**：负向词只写了"不要现代"，等于没写
- **修法**：对照组的负向词要**反过来禁掉本风格特征**：`no flat cel shading, no hard shadow boundary, no crisp highlight dots, no visible halftone, no paper grain`；正向写 `smooth airbrush gradient shading, large soft specular highlight areas`

---

## 批量与系列

## 提示词结构本身的坑

- **四段式不能省**：媒介、技法、审美、氛围，少一段 AI 就补现代默认值
- **负向词要具体**：`no modern` 几乎无效；`no responsive layout, no card grid, no rounded corners, no soft shadow` 才起作用
- **尾巴必加**：`ink misregistration, paper grain, visible halftone dots` —— 图"太干净"是 AI 味的主因
- **色板要写进提示词**：只说 "Y2K colors" 不够，要给 hex
- **数量要写死**：`three identical badges` 比 `some badges` 稳得多
- **禁用词不能自相矛盾**：写"硬边阴影"就不要再写 `no hard-edged shadow`（苏联那次踩过同款坑）

### 9. A 支「CD 封面」会被拍成一件实物

- **现象**：同样的 A-1 模板，出来是白桌上一块立体的 CD 盒——有侧面、有投影、有摄影棚白边，画面只占 80%，剩下是空白（样张 `y2k-A1-cdcover-chrome-holo.jpg`，v1 试跑）
- **根因**：A-1 模板只写了 medium，没写视角。AI 默认「printed CD cover art」= 桌面上的一件印刷品，而不是画幅本身
- **修法**：technique 段补 `flat front-facing orthographic view, the square printed cover fills the entire frame edge to edge`；negative 补 `no perspective, no tilted sleeve, no paper edges, no shadow of the object, no studio backdrop, no white margin`
- **代价**：technique 段被改动，属"只改主体句与色板"规则的例外——因为踩的是同一条坑（#3），视角锁是唯一有效修法

### 10. B-1 的 `no readable text` 同样失守

- **现象**：徽章短标签可读（正常，按 #6 算加分），但顶部横幅的大标题也出来可读了（"JASON'S WEB PORTAL"）
- **判断**：主页截图里可读标题**不算致命**——真实 2001 主页本来就能读。但要照着手写标题字时仍建议把横幅留白
- **修法**：需要在横幅加真字时，正向写 `the banner heading area left deliberately empty for clean lettering`，其余版式不动

---

## 工具侧

- 出图：`image-gen-tool generate_image --args-file <json>`，必须包 `requests` 数组；成功后 `image-gen-tool get_asset_url <node_id>` 取短链再下载
- 批量放同一 `requests` 数组，单批 ≤ 8
- 风格锁定不住时，把参考图作为 `input_urls` 传进去做图生图，比纯文字描述可靠得多

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 重要安全用法提醒：原模板部分代码块内混有中文箭头注释（← 开头的说明）以及嵌在正文里的 negative 负向段。为遵守原味保留原则原块未删改，但直接整段复制会把注释和负向词一起塞进正向提示词——取用正向时请先删掉带 ← 的注释行，并把 negative 段整段剪切到 API 的负向参数里。
- 铬字硬色停与禁 sheen 的平衡：建议明确允许铬件上有硬边分阶的色停条带（hard color-stop bands），负向只禁平滑渐变过渡（smooth gradient transition），不要笼统禁止一切光泽，否则金属容易变灰塑料。
- 界面文字建议写成几何色块或像素小方块占位，要求不出现可读字母，减少伪字符。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
