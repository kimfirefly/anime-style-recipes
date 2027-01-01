# 因循村怪談 · 提示词库

四段式：**媒介与技法 / 审美与构图 / 氛围与光 / 硬性要求与负向**，尾部挂纸感三件套，
背景写成**独立字段**（塞进 negative 无效）。

---

## 模板 A · 覆面巫女立绘（K1）

```
媒介与技法：现代日式二次元手绘插画（现代日本の二次元手描きイラスト），纸面水粉加毛笔淡彩。
干净的墨线勾轮廓，线宽约等于高光点直径的1.2倍，线色 #2A2426。
阴影是硬边平涂色块，分2到3阶，没有渐变、没有柔化边缘。
固有色保持本色，暗部用冷青紫 #2E3A5C，不要纯黑。
高光是小而硬的白色点状，每张不超过6处。
主体：一个覆面巫女的半身立绘，站在画面偏左，占画面高度约55%。
她戴白色布面帘（不透光的厚重白布，能完全遮住上半张脸，面帘下缘是波浪边），
下半张脸可见：下颌、嘴唇与鼻尖；头戴一圈彼岸花（红色的石蒜，花瓣向外反翘，花茎细长向下垂）；
白和服配红绯袴，双手垂握一枚白色纸垂。
光从画面右上方来，是单一顶光，脸与和服右侧留出硬边亮面，左侧为冷青紫暗面。
keep the base colors true, do not tint the whole scene blue.
paper texture, visible brush strokes, warm off-white paper #EFE7D8.
background: flat solid #1B2340 冷夜蓝纸底色块, no gradient, no vignette.
负向：no smooth gradient shading, no airbrush, no photorealism, no 3D render,
no glossy plastic look, no lens flare, no heavy bloom, no text, no watermark,
no signature, no caption bar
```

## 模板 B · 远景进村（K2）

```
（同 A 的媒介与技法段）
主体：远景构图。画面正中偏右是一座褪色的石制鸟居，鸟居后面是一条被草木吞掉的公路隧道口，
隧道口上方横着一条水泥护栏。前景是荒草与碎石。
画面里有一个人物剪影，站在鸟居下方，只有画面高度的十分之一大，背对观众。
天是平涂的冷夜蓝，地是平涂的深墨绿。冷暖对比只有一处：隧道口里一点昏黄的灯。
所有牌匾与刻字都画成不可读的墨点，不出现任何可辨认的文字。
background: flat solid #1B2340, no gradient, no vignette.
负向：no smooth gradient shading, no text, no watermark, no signature, no caption bar
```

## 模板 C · 手书村规海报（K3）

```
媒介与技法：同上，另加「画面是一页手账纸：中央 70% 是手绘场景，右侧留一条竖排标题区」。
主体：画面中央是一间荒废的日式座敷，拉门障子破损，佛龛里是一尊无头的坐佛；
右上角用毛笔竖写三个大字标题「因循村」，标题下方用小字手写四条编号村规条目
（编号用汉字一、二、三、四，每条一行短句，字迹工整但略显潦草）；
右下角盖一枚朱红方印，印面是抽象的方形刻痕，不出现可辨认的文字。
文字只允许出现在标题区和村规区，其他地方是画面。
paper texture, visible brush strokes, warm off-white paper #EFE7D8.
background: flat solid #EFE7D8 暖白纸底, visible brush strokes, paper texture, no gradient, no vignette.
负向：no smooth gradient shading, no photorealism, no random letters, no gibberish text, no watermark
```

## 模板 D · 反向对照（现代插画，故意画错）

```
现代日本商业插画风：deliberately smooth gradient shading, soft airbrush, glossy highlights,
deliberately no flat opaque color fills, cinematic rim light, 3D rendered look, high detail render。
主体：一个覆面巫女的半身立绘，站在画面偏左，占画面高度约55%。她戴白色布面帘，
头戴一圈彼岸花；白和服配红绯袴。
背景：电影级打光的冷夜蓝空间，体积光，景深虚化。
负向：no text, no watermark, no signature, no caption bar, no subtitle
```
> 用途：验证「否定词是否被正确理解」。注意反面组**也必须写负向词**，
> 否则模型会在画面左下角自动生成一条中文字幕条（本轮实测踩到）。

## 模板 E · 混写退化对照（故意混两种画风）

```
把三种画风混在同一张图里：人物用赛璐璐动画原画的硬边阴影与描边，背景用写实水彩笔触与纸张颗粒，
天空用 3D 渲染的体积光云层。
主体：一个覆面巫女的半身立绘，站在画面偏左，头戴一圈彼岸花，白和服配红绯袴。
```
> 用途：负样本，证明混写会退化成没有风格的现代插画（本轮实测：coolsh 掉到 9.8，冷暗部结构被洗掉）。

## 模板 F · 其它常用场景（短版）

| 场景 | 主体句要点 | 背景字段 |
| --- | --- | --- |
| 彼岸花田 | 花瓣向外反翘、茎细、无叶；前景占下半部；远景村庄剪影 | 三段硬边色带天空 |
| 无头佛像群 | 七八尊平切口佛像、石面发白、冷绿苔点、阴天平光 | `flat solid #EFE7D8` 纸底 |
| 稻草人夜路 | 斗笠 + 破白布、占高 1/3；两盏纸灯笼是唯一暖色 | `flat solid #1B2340` |
| 燃烧的村 | 橙红平色屋顶、锯齿火舌、三段硬边色带天空、深青紫远山 | `flat solid #1B2340` |
| 座敷室内 | 破纸障子、佛龛无头佛、霉榻榻米；冷白硬边光斑落地面 | `flat solid #1B2340` |

## 通用追加句（每张都挂）

```
paper texture, visible brush strokes, warm off-white paper #EFE7D8.
背景独立字段：background: flat solid #<HEX>, no gradient, no vignette.
负向：no smooth gradient shading, no airbrush, no photorealism, no 3D render,
no lens flare, no heavy bloom, no chromatic aberration, no text, no watermark,
no signature, no caption bar
```
