# QA 检查表 · 梵高 / 印象派 / 二次元转译

> 每次出图后跑一遍。任一维 < 3 直接返工；总分 < 4 不进批量。

---

## 1. 五维评分表

| 维度 | 检查什么 | 3 分线 | 4 分 | 5 分 |
|---|---|---|---|---|
| **① 分型纯度** | 是 A/B/C 哪一支，还是混成了通用厚涂插画 | 能认出属于某一支 | 分型特征明确 | 无可挑剔 |
| **② 笔触可读** | 边缘密度落在该支区间 ±20% | 接近目标 | 落在区间 | 落在区间且笔向有主导 |
| **③ 暗部色彩** | 暗部是彩色还是黑灰；冷暗部占比 | 有彩色暗部 | 色相明确 | 色相明确且占比达标 |
| **④ 彩度结构** | 高彩区占比是否匹配分型 | 量级正确 | 量级正确 | 量级正确且分布合理 |
| **⑤ 材质真实** | 有无 AI 味：太干净 / 太光滑 / 无颗粒 | 有颗粒无破绽 | 手绘感明确 | 手绘感强烈且有笔触证据 |

**⑤ 是硬门槛。** 其它四维再高，材质一眼假就返工。

> ⚠️ **量化指标是必要条件，不是充分条件。**
> 实测混写对照组：起伏 76.6 / 边缘 52.0 / 高彩 51.2，**数值全部落在 A 支区间**，
> 但肉眼看是一张彩虹色旋涡假梵高。
> **①分型纯度 与 ⑤材质真实 必须靠眼睛**，自动化指标挡不住"配色失控"。

### 分型目标区间速查

| 支 | 边缘密度 | 彩度 | 高彩区 | 高彩像素 | 冷暗部 | 暗部 | 亮部 | 色相熵 |
|---|---|---|---|---|---|---|---|---|
| A 梵高 | 30–65 | 40–50 | 42–58 | 22–37 | 2–6 | 3–8 | 8–18 | 0.55–0.72 |
| B 印象派 | 25–45 | 22–34 | 9–18 | 2–6 | 1–5 | 2–5 | 5–12 | 0.52–0.70 |
| C 二次元 | 25–45 | 33–45 | 29–48 | 15–30 | 3–9 | 4–8 | 18–32 | 0.56–0.75 |

（中心值来自 473 张参考图的实测中位数，区间为 ±25% 左右的经验带）

> ⚠️ **边缘密度对构图高度敏感，别拿它死卡。**
> 实测 A 支静物（向日葵）只有 35.2，风景普遍 45–58 —— 同一支，构图一变就差一档。
> **只做同构图类型的相对比较**；跨构图类型时按上表放宽后的带宽看。
>
> **真正不受构图影响、可以直接当风格指纹的是这三个：高彩区占比、冷暗部占比、亮部占比。**

---

## 2. 量化自检（推荐）

比肉眼看更可靠。跑你自己的指标脚本里的 `measure()`（示例命名为 `analyze.py`），然后对照：

```python
import sys; sys.path.insert(0, "/path/to/your/metrics")  # 改为你本地脚本目录
from analyze import measure

m = measure("样张.jpg")
print(m["edge_density"], m["impasto"], m["mean_sat"],
      m["hi_sat_pct"], m["cool_dark_pct"], m["dark_pct"],
      m["bright_pct"], m["hue_entropy"])
```

### 判读规则

```python
def judge(m, branch):
    R = {
      "A": dict(edge=(45,58), sat=(40,50), hi=(42,58), cool=(2,6),
                dark=(3,8), bright=(8,18), hue=(0.55,0.72)),
      "B": dict(edge=(25,37), sat=(22,34), hi=(9,18), cool=(1,5),
                dark=(2,5), bright=(5,12), hue=(0.52,0.70)),
      "C": dict(edge=(28,40), sat=(33,45), hi=(29,48), cool=(3,9),
                dark=(4,8), bright=(18,32), hue=(0.56,0.75)),
    }[branch]
    KEYS = {"edge":"edge_density","sat":"mean_sat","hi":"hi_sat_pct",
            "cool":"cool_dark_pct","dark":"dark_pct","bright":"bright_pct",
            "hue":"hue_entropy"}
    out = {}
    for k,(lo,hi) in R.items():
        v = m[KEYS[k]]
        out[k] = "OK" if lo <= v <= hi else ("LOW" if v < lo else "HIGH")
    return out
```

**每项 OUT 就说明提示词有对应缺陷**，按下表改：

| OUT | 改哪句 |
|---|---|
| edge LOW | 笔触词不够具体 → 加 `visible parallel brushstrokes`、`impasto ridges` |
| edge HIGH | 画面太碎 → 减笔触密度词，或加 `broad flat areas` |
| sat LOW | 饱和不足 → 加 `vivid saturated accents`，或提高比例数字 |
| sat HIGH | 过饱和 → 加 `low saturation`、`muted` |
| hi LOW | 高彩区不足（A 支）→ 提高比例数字（`half the canvas`） |
| hi HIGH | 刺点太多（B 支）→ 降到 `8 percent` |
| cool LOW | 暗部不够冷 → 强化 `cold blue-violet shadows instead of black` |
| cool HIGH | 整体过冷 → 补 `warm lit areas` |
| dark HIGH | 暗部太重 → 加 `bright airy daylight`、降低 `cold dark` |
| bright LOW | 亮部不足（C 支）→ 加 `large flat lit areas` |
| bright HIGH | 过曝 → 降 `warm lit` 强度 |
| hue LOW | 色相太窄 → 加具体色名（`ochre and teal and crimson`） |

### 两条来自实测的特殊判读

1. **饱和度"整体偏高"通常不是彩度高，而是比例词过冲。**
   实测 A2 彩度 61.7、高彩 74.6 —— 根因是 `a quarter of the frame` 被读成比 25% 更多。
   → 比例词下调一档 + 加 `restrained, subdued, earthy`。

2. **冷暗部与亮部必须一起看。**
   单看冷暗部超标，可能是"暗部太多"也可能是"亮部太少"——后者才是真问题。
   实测 C1 冷暗部 54.1 / 亮部 3.7（暗部没超，是亮部塌了）；
   C2 冷暗部 2.2 / 亮部 47.9（反过来的塌）。
   → 两者要一起判，且提示词里要显式写平衡（`equal areas of warm lit surfaces and cool shadow blocks`）。

---

## 3. 肉眼快检清单（30 秒版）

出图后先扫这几条，任何一条不过就不用跑了：

- [ ] **暗部是不是黑的？** 是 → 加 `no pure black shadow, no grey shadow`
- [ ] **有没有平滑渐变？** 有 → 加 `no smooth gradient blending`
- [ ] **画面是不是太干净？** 是 → 补 `ink misregistration, paper grain, visible halftone dots`
- [ ] **饱和色是"刺点"还是"主体"？** 分型对不对（A 应是大面积高彩，B 应是稀疏刺点）
- [ ] **有没有画框/白边/画布边缘？** 有 → 加 `no frame, no border, no canvas edge, no stretcher, no mockup`
      （实测厚涂特写类特别容易漏出画布木边，单独写 `full frame of paint edge to edge`）
- [ ] **主体描述和上批一致吗？** 不一致 → 锁基准图，图生图


---

## 3.5 场景类型修正（实测得出，必读）

**v2 回测推翻了我自己定的目标区间。**

A2 冷暗部夜景的 v2 实测冷暗部 **58.9%**，被判定"超标"——但肉眼看那是一张
**标准的梵高夜空果园**：天空本来就该是大片冷暗。指标没错，**错的是我的区间**：
那个 2–6% 的区间是从以向日葵/麦田为主、白天为主的参考图推出来的。

### 场景修正表

| 指标 | 日光场景 | 夜景 / 室内 | 判读 |
|---|---|---|---|
| 冷暗部 | 2–6% | **30–60%** | 夜景高是正常的 |
| 亮部 | 8–18% | 0–10% | 夜景低是正常的 |
| 暗部 | 3–8% | 8–25% | 夜景高是正常的 |
| 边缘密度 | 静物 30–45 / 风景 45–65 | 同 | **构图决定，不是风格决定** |

### 另外两个指标误报

- **B1 v2 边缘密度 52.6 / 亮部 49.5 报 HIGH**，但那是**斑驳树影**的真实效果，
  肉眼看是一张很到位的莫奈式林荫道。→ 斑驳光场景不适用边缘密度上限。
- **C2 v2 冷暗部 0.8% 报 LOW**，但画面里长椅下和草地上的蓝紫阴影清清楚楚。
  → **全局指标会漏掉小面积局部阴影**，这类要靠眼睛看。

> **结论：指标只能当"异常报警器"，不能当"合格判定器"。**
> 先看是不是异常（差得离谱），再看它是不是这个场景本来就该有的值。

---

## 4. 返工对照（失败模式 → 改法）

| 失败现象 | 根因 | 改法 |
|---|---|---|
| 两不像的通用厚涂插画 | 三支混写 | 一版一支，分支声明写进 prompt |
| 柔焦梦幻滤镜 | 缺负向 | `no smooth gradient blending, no airbrush` |
| 黑灰阴影 | 缺负向 + 正文没点名 | 负向 + 正文 `blue-violet shadows instead of black` |
| 糖果色 / 儿童画 | 高彩区失控 | 降比例数字，加 `muted`, `low saturation` |
| 边缘糊成一片 | 笔触词不够具体 | 加 `visible parallel brushstrokes`, `impasto ridges` |
| 太干净太 AI | 缺材质尾巴 | 补三条材质尾词 |
| 出现国旗/徽章 | 梵高风缺负向 | `no stars, no national emblem` |
| 背景渐变禁不掉 | 负向写法错 | 背景写成独立字段 `background: flat solid #F4F0E6, no gradient, no vignette` |
| 批次角色漂移 | 主体句未锁 | 锁基准图 + 图生图 + 主体句写死 |
| 约束互相抵消 | 正负向矛盾 | 出图前核对正负向 |

---

## 5. 交付前总检查

- [ ] 五维评分 ≥ 4，总分 ≥ 18/25
- [ ] 分支声明与提示词一致
- [ ] 量化自检全部 OK（或有明确记录的例外）
- [ ] 素材来源合法（自制 / 已授权 / 公共领域参考图仅供临摹）
- [ ] 同一批次的角色/配色一致
- [ ] 文件命名含分支与序号：`A1-yellow-dominant.jpg` `C1-anime-translation.jpg`
