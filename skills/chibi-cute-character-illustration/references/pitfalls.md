# 坑清单 · 可爱小人（Q 版 chibi）

> 前 10 条是出片失败模式，按症状反查；后 5 条是采集与度量层面的坑。

## 一、出片层

1. **头身比失控（最常见）**
   症状：出的是 3~4 头身的普通萌系，不像 Q 版。
   原因：只写了 "chibi"，没给数字。
   修：写 `2.4 head-tall proportions, head about 40 percent of body height`。
   经验：百分比比"几头身"更稳，模型吃百分比。

2. **眼睛太小 → 立刻不可爱**
   症状：脸好看但"不可爱"。
   修：`eyes occupying about 40 percent of face height`；上眼睑压住虹膜上缘；
   **高光点不能少**（少了眼睛会"死"）。

3. **糖果色**
   症状：饱和度高、像贴纸。
   原因：模型默认"可爱 = 高饱和"。
   修：`muted low-saturation palette` + `no candy colours`；彩度目标 0.15~0.30。

4. **模型自作主张加高光和投影**
   症状：脸部油亮、脚下有硬投影。
   修：`no glossy specular highlights`；暗黑萌档还要 `minimal specular highlights`。
   高光面积判据：亮档 8%~22%，暗黑萌档 < 3%。

5. **脸画太细**
   症状：出现鼻孔、嘴唇、眉毛细节。
   修：`a minimal mouth drawn with one short stroke` + `no visible nose, no lips`。

6. **手指画崩**
   症状：多一根手指、手指糊成一团。
   修：`tiny simplified mitten-like hands`；手里有东西时直接写 `hands drawn as simple gripping shapes`。

7. **腿太长**
   症状：Q 版身子里长出成人腿。
   修：`no long realistic legs on a chibi body`；或直接写 `short stubby legs`。

8. **道具撑宽剪影**
   症状：角色变胖，剪影被横向道具顶开。
   修：负向写 `no wide horizontal props held in front of the body`；
   要横道具就改成竖的（书、剑、杖），别用横幅。

9. **装饰降格**
   症状：满屏星星爱心闪光。
   原因：模型用装饰替代造型。
   修：`no sparkle stickers, no floating hearts`。实测参考图里这些几乎不出现。

10. **底色不统一（差分对不上位）**
    修：`plain white background`（或 transparent），全套差分用同一句。

## 二、采集与度量层

11. **白底吃指标**
    症状：彩度算出来 0.00、明度 0.99，以为素材是灰白的。
    原因：用了全图中位数，大白底把中位数吃掉了。
    修：改用**主体像素口径**（只统计 `val<0.93` 的非白像素），并单独记"白底占比"。

12. **参考图本身画错要连错一起继承**
    喂参考图之前先确认它自身的细节画得对不对（尤其服装配件与手）。
    错会被一起学走——示例角色腿环配饰画错的那次实测就是这么来的。

13. **素材站预览图大半带水印**
    水印不是画风特征，别学。挑参考图时开"只看无水印"筛选。

14. **同一张图会从两条清单各进来一次**（路径不同、内容相同）
    必须按**文件内容哈希**去重，否则统计和索引都会重复计数。

15. **版权边界**
    Bing / 素材站组：**仅供内部学习参考**，不可商用或再分发。
    Commons 组：自由许可，公有领域可直接用，CC BY 需署名，CC BY-SA 衍生须同协议。
    画派本身（头身比、配色、上色法）不受版权保护——**学方法，不抄图**。
