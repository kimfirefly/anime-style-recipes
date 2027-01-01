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
