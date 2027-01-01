# 坑清单 · Pixel Minecraft / 8-bit

六种典型失败模式，按现象到原因到修法。

## 坑 1 · 低分辨率滤镜不等于像素画

**现象**：图看着像素了，但边缘发糊发软。
**原因**：模型用了插值降采样。
**修法**：加 crisp hard pixel edges, nearest-neighbor scaling, no anti-aliasing；出图后必须整数倍放大。

## 坑 2 · 渐变冒充体积

**现象**：色块内部有明度渐变，像 3D 渲染。
**原因**：模型把立体理解成光照渐变。
**修法**：加 flat solid color blocks, 2 to 3 hard shade levels, no gradients，并强调 no 3D render lighting。

## 坑 3 · 抗锯齿灰边

**现象**：轮廓一圈灰边，像贴纸。
**原因**：默认平滑渲染。
**修法**：加 1px hard black outline, no anti-aliasing, jagged stepped edges acceptable。

## 坑 4 · 色数爆炸

**现象**：写着像素却用了 40 色以上。
**原因**：模型按丰富理解风格。
**修法**：显式写 limited to 6 colors total, monochrome shading within each material；验收看实测 real_colors。

## 坑 5 · 二次元化丢眼神

**现象**：像素脸读完没表情，像面具。
**原因**：转译时把眼睛简化成了纯色块。
**修法**：强制 eyes must contain a white highlight pixel，验收 C1 单独卡。

## 坑 6 · 网格错位

**现象**：色块边界不在格上，出现半像素斜边。
**原因**：底稿分辨率与目标不符。
**修法**：先定 strict 32x32 grid 或 16x16，再写内容；出图后若有错位，缩到目标网格重采样一次。

## 附 · 版权

- Mojang 官方贴图仅内部学习参考，不可商用。
- OpenGameArt（CC0 / CC-BY / OGA-BY）与 Wikimedia Commons 素材可商用，逐张看标注。
- Bing 采来的社区作品版权归原作者，仅内部参考。
- 可商用的 Minecraft 风格路径：自己画方块几何，体素造型思路本身不受版权保护。

---

## 千问 qwen-image-3.0 实测与本地像素收尾（2027-01-01 增补）

- 模型先验现象：千问 qwen-image-3.0 在生成 pixel illustration 时，容易倾向给像素边缘做抗锯齿柔化，并且实际用色数超过提示词限定的色数。`prompt-library.md` 里的原模板保留不改——纯提示词层面调整对像素锐度和色数的提升有限。
- 工程收尾方案：本仓在根目录附带 `tools/pixel_postprocess.py`（不在 `skills/` 下，不影响 `INDEX.csv` 统计），依赖 Pillow（先运行 `pip install Pillow` 安装）。
- 命令示例：

```bash
python tools/pixel_postprocess.py input.png -o pixel_out.png --grid 64 --colors 16 --scale 16
```

- 三步原理：`resize((grid,grid), NEAREST)`（最近邻缩到目标逻辑网格）→ `quantize(colors, dither=NONE)`（限定色数量化且不抖动）→ `resize(grid*scale, NEAREST)`（按整数倍最近邻放大回原像素感）。实测可得到精确色数、严格方格与零抗锯齿边。
- 占位符替换提醒：`references/prompt-library.md` 代码块末尾里的 `<排除句>` 是占位符，**不是直接发给模型的正文**。发送给 API 前请把每个 `<排除句>` 替换为该文件文首 `## 通用排除句（每次必写）` 小节里的实际排除词文本（连同通用排除句该保留的部分一起替换干净），不要把字面 `<排除句>` 或中文括号说明发进生图接口。
