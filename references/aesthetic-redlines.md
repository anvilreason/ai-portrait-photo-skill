# 审美红线与提示词正反对照字典（实战避坑沉淀）

基于多轮 4K 实拍级人物写真组图实战复盘沉淀，每次撰写 Prompt 前建议逐条自检。

---

## 一、 6 大一票否决级红线（出现即废片）

| 红线维度 | 典型踩坑现象 | 根因排查 | 强制修正方案 |
| :--- | :--- | :--- | :--- |
| **1. 恐怖瞪眼死盯镜头** | 眼睛被过度放大圆瞪，直勾勾死盯镜头产生恐怖谷效应 | 提示词写了“用力撑大眼睑/放大虹膜”叠加正面近景直视镜头 | 严禁强迫放大眼睛；每组 60% 以上不看镜头/侧望/看道具，直视镜头仅用轻松自然一瞥 |
| **2. 强光眯缝窄眼** | 眼睛变成一条窄缝，神态疲惫不像本人 | 参考图池混入了眯眼原图，或提示词写了 `sunlight squint` | 剔除眯眼参考图，只保留眼神自然舒展的实拍原图 |
| **3. 眼角细纹 / 酒窝 / 粗糙橘皮毛孔** | 眼角冒出鱼尾纹、眼下纹、面颊深酒窝或粗大颗粒斑点 | 写了 `Duchenne eye crinkles`、`sunlight squint`、`imperfections`、`visible rough pores` | 显式禁止所有眼周细纹与酒窝；要求平整透亮好肤质 + 仅 4K 放大可见的极细腻微观肌理 |
| **4. 证件照式呆板站姿** | 双肩平齐居中、无动作、直直盯着镜头毫无美感 | 写了 `facing straight to camera` 且缺少动作与道具 | 强制斜向身体线、动态迈步、靠栏/靠墙、拿饮品/墨镜/理衣领等摄影师现场抓拍动作 |
| **5. 窄肩细胳膊 / 压成五五分 / 显稚气** | 人物显得单薄矮小、像高中生 | 滥用 `slender / narrow / youthful / slim` + 高机位 + 混入早年学生气刘海照 | 在配置中明确真实身高与头身比 + 1.15m 微低机位 + 宽直衣架子肩 + 克制微健身手臂 + 气质匹配的实拍参考照 |
| **6. 扁平抠图假虚化 + 多轮叠修变僵** | 远山帆船和中景白墙一样锐或一样糊；连修 3 轮后光影发死 | 未写清四层 Z 轴景深；对同一张图连续多次 Image-to-Image 叠修 | 写清前景/合焦/中景/远景四层光学递进；**一遍直出优先**，单张最多 1 轮轻修 |

---

## 二、 提示词正反用词对照表

| 维度 | 禁用词（容易毁图） | 推荐用词（稳定出大片） |
| :--- | :--- | :--- |
| **眼神** | `wide open huge eyes`, `staring directly`, `sunlight squint`, `narrowed eyes` | `natural relaxed open eyes matching reference photos`, `gazing off-camera toward the horizon`, `effortless casual glance` |
| **皮肤** | `Duchenne crinkles`, `laugh lines`, `imperfections`, `coarse pores`, `dimples`, `airbrushed plastic` | `smooth, even, taut, luminous translucent healthy skin`, `strictly zero eye-corner wrinkles, zero under-eye lines, zero cheek dimples`, `ultra-fine microscopic natural skin texture holding up cleanly at 4K zoom` |
| **体型** | `skinny`, `narrow shoulders`, `frail`, `bodybuilder bulky`, `boyish teen` | `tall well-proportioned fit-athletic build matching target height`, `broad structured straight shoulders`, `moderately filled-out lightly toned arms with understated fitness contour`, `shot from ~1.15m chest-to-waist camera height` |
| **景深** | `blurred background`（笼统导致平糊） | `continuous Z-axis progressive optical depth-of-field: subtle soft foreground edge -> tack-sharp critical focus on face -> gently soft readable midground (1-4m) -> deeply creamy circular optical bokeh on distant horizon/lights` |
