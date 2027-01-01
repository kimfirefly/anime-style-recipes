# 踩坑清单 · 赛璐璐 × 攻壳机动队 × City Pop

> 15 条全部来自实跑（15 张样张 / 3 轮返工），每条都带实测数字或肉眼证据。
> 标 ✅ 的已在 v2/v3 验证修好；标 ⚠️ 的是制度性限制，只能靠流程绕开。

---

## 1 · 混写三支必退化成现代插画 ⚠️

**现象**：把「赛璐璐 + City Pop + 赛博朋克」写进一句提示词，出来是霓虹发光 + 柔和高光 + 渐变天空的现代插画。

**实测**：`v1-M-mixed-control` 平涂率 **5.3%**、边缘密度 **78.5%**，是全组最不像赛璐璐的一张；
而正确写四段式的样张 flat **20–45%**、edge **23–38%**。

**对策**：三支只能选一支。要混合就分两张做后期合成。

## 2 · 阴影回软成渐变 ✅

**现象**：模型觉得硬边阴影 = 粗糙，自动加渐变补救。

**对策**：`hard shadow terminator line, two discrete shadow steps, no third step`
＋ `no smooth gradient blending, no soft airbrush shading`。

## 3 · 冷暗部写太重 → 通体蓝紫，固有色被吃 ✅

**现象**：只写「冷暗部」，模型把整张图都染成蓝紫，固有色（红招牌之外）全部丢失。

**实测**：`v1-C2-gits-city` 冷暗部 **90.4%**，而真实攻壳参考图基线只有 **3.3–18%**。
`v2` 改成 `shadows are cool blue-violet only inside the shadow shapes` +
`the base local color of every surface stays its own color` +
`do not tint the whole scene blue` 后降到 **43.0%**，固有色回来了（墙面橄榄绿、管道褐色）。

**对策**：冷暗部必须限定作用域，并单独写一句"固有色保持本色"。

## 4 · 标题块会变成伪日文汉字 ✅

**现象**：`v1-C3-citypop-coast` 顶部标题块写出了「海東京シティポップ…」这类不可读字形。

**对策**：写 `the title block is a blank geometric shape with no letterforms, no characters, no writing, no symbols`。
`v2` 验证：伪汉字**完全消失**，标题块变成干净的空白色块。

## 5 · 招牌上会出现伪假名 ✅

**现象**：`v2-C2-gits-city` 明明写了 `no writing, no characters`，招牌上仍有「ラーメン」。

**对策**：把负向词写成描述句而不是否定词——
`all signs are plain colored rectangles, no writing, no characters, no letters, no kana, no kanji, no symbols`。

**验证**：`v3-C2-gits-city` 招牌全部是纯色矩形，零字符。

## 6 · 大柔面高光（现代插画特征）✅

**现象**：不加约束时高光是一大片柔和镜面。

**对策**：`small hard-edged highlight chips, no mirror-like sheen, no large soft specular, no large bright area`。

## 7 · 高光只写"小而硬"模型干脆不给 ✅

**现象**：`v2-C1-cel-keyart` 写了 `small hard-edged highlight dots`，结果整张图几乎没有高光（hls = 0）。

**对策**：高光要写**数量 + 位置**：
`exactly four small hard-edged highlight chips on the water tank rim and the metal edges, each one clearly separated`。

**验证**：`v3-C1-cel-keyart` 肉眼可见 4 个高光点。

## 8 · 渐变泄漏到人物与金属 ✅

**现象**：你写日落渐变天空，模型把同样的渐变糊到车身和皮肤上。

**对策**：逐个物件点名禁止：`no smooth gradient on the car, no smooth gradient on the road`；
背景写成独立字段 `background: flat solid #F4F0E6, no gradient, no vignette`（塞进 negative 无效）。

## 9 · 霓虹全面发光 ✅

**现象**：整幅画面所有东西都在发光，饱和度拉满。

**实测**：`v1-C2-gits-city` 彩度覆盖 **100%**。

**对策**：`exactly one saturated accent color, on a single neon sign, everything else stays desaturated`。
`v2` 彩度降到 **65.9%**，画面立刻有主次。

## 10 · 图太干净，一眼 AI 味 ✅

**现象**：边缘太干净、纸面太白，出来就是矢量图。

**对策**：尾部必加 `ink misregistration, paper grain, visible halftone dots, slight color bleed`。

## 11 · 铬金属变塑料 ✅

**现象**：金属只有 2–3 级灰，看着像塑料。

**对策**：写死色阶 + 下缘二次高光：
`chrome ramp: white, pale silver, mid grey, dark grey, near black, five to seven visible steps`
＋ `secondary bounce light along the lower edge of the chrome, no flat plastic grey`。
（`v1-C3c-chrome-holo` 验证成立：七级色阶 + 下缘紫调反弹光）

## 12 · 背景糊成噪点 ✅

**现象**：满密度都市背景，缩到 128px 什么也读不出。

**对策**：`low information density background, large flat color areas, simplified shapes, no fine clutter`。
手绘则是只留 5 个视觉锚点。

## 13 · 比例词会被读得更极端 ⚠️

**现象**：`half the canvas` 实测过冲到 88%；`a quarter of the frame` 实测冷暗部 38.8%。

**对策**：下调一档 + 加 `restrained, subdued, earthy`；写位置而不是占比。
（本支线未触发，来自其他分支的教训）

## 14 · 画面出现国旗徽章 ⚠️

**现象**：红圆 + 黑块会被读成国旗徽章。

**对策**：`no stars, no national emblem, no flag, no hammer and sickle`。
（本支线未触发，预防性写入）

## 15 · 指标当合格判定器 ⚠️

**现象**：数值全达标，肉眼却是假画（混写风格能造出"彩虹假赛璐璐"）。

**对策**：数值只做异常报警，闸口 2 必须人眼过五维表。

---

## 附：本轮实测暴露的三个指标局限

1. **`hlblob` 会被大面积浅色区域污染**——奶油底与渐变天空被当成一个巨型高光块。
   → 修复：加"局部反差"约束（9×9 邻域内必须有暗像素）+ 剔除 > 1200px 的连通块 → 新指标 `hls`。
2. **很小的高光在 256×256 采样下会消失**——`v3-C1` 肉眼清晰，量不出来（不足 20px 阈值）。
3. **参考板基线不能直接当合格线**——参考板混着实拍照片与扫描件，AI 出片必然比它们"平"。
   基线的正确用法是**相对比较**：我们的 flat 20–45% vs 混写对照 5.3%。

---

## 附：工具链坑（非风格）

- `search_images` 一次 10 条查询必报 `connector_tool_error` → 5 条一批 + 退避重试 + 逐条补跑。
- Sobel 阈值按 0–255 写但图像归一化到 0–1 → 边缘密度恒 0、平涂率恒 100，整套指标作废。
- numpy 负索引切片取空 → 算邻域必须先 `np.pad` 再移位。
- 高光边界算成外环（`hl & ~neighbour_union`）结果近 0 → 正确是 `hl & OR(¬shift(hl))`。
- 拉普拉斯方差不可读（几千）→ 改标准差，落在 10–90。
- SVG/JS 里的 `%` 撞 Python `%`-格式化 → JS 块改 `__DATA__` 占位符替换。
- Playwright 的 chromium 在 `/root/.cache/ms-playwright` 而非 `$HOME` → 脚本要扫两个根。
- Write 工具写中文长文本会截断多字节字符 → 交付前扫 `\ufffd`。

---

## 千问 qwen-image-3.0 实测提醒（可选建议，原模板不变）

- 高光词建议写清具体数量与落点位置（例如明确写高光片数量并指定落在哪个物体边缘，如罐沿、车窗边），比泛写 glossy 更不容易满屏乱撒高光点。
- 天空口径要统一：在同一模板里选定「硬边水平色带分层」或「天空允许微渐变」其中一种写透，避免既写多条硬色带又禁一切渐变又要求柔和暮色渐变。
- 城市夜景暗部压得太黑时人物容易融进背景，建议保留冷紫暗部色相并写明人物轮廓线保持清晰。
- 以上为针对千问 qwen-image-3.0 的分析建议，未单独复跑；上方原模板保持不变。
