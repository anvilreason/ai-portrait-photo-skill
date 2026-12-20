# AI 实拍级人物写真与多场景穿搭 Skill（AI Portrait Photo Skill）

> **把「专业影棚质感 + 多场景旅拍实拍 + 高度一致锁脸 + 真实全画幅光学景深 + 零 AI 塑料感」沉淀成一套开箱即用的标准化 Agent Skill，专为小红书、Instagram 与个人 IP 视觉升级打造。**

![Version](https://img.shields.io/badge/version-v1.0.0-black)
![License](https://img.shields.io/badge/license-MIT-blue)
![Engine](https://img.shields.io/badge/engine-Nano%20Banana%203-orange)
![Format](https://img.shields.io/badge/format-Agent%20Skill%20(SKILL.md)-green)

---

## 为什么做这个 Skill？

用 AI 生成自己的人像写真发小红书 / IG 时，90% 的人都会踩中这 6 个一眼假的大坑：
1. **恐怖瞪眼 / 眯缝窄眼**：要么提示词写过头把眼睛撑得太大直勾勾盯镜头（恐怖谷效应），要么参考图带了眯眼照导致全套变成窄缝眼；
2. **乱长眼角细纹与粗糙毛孔**：为了追求“真实感”盲目写 `visible pores / squint / imperfections`，结果生硬挤出鱼尾纹、酒窝和橘皮颗粒；
3. **证件照式呆板站姿**：正脸双肩平齐傻傻盯着镜头，毫无摄影师抓拍的呼吸感；
4. **身高压成五五分、窄肩显小孩**：高机位拍全身 + 滥用 `slim / youthful`，把 178cm 成年人拍成 170cm 窄肩高中生；
5. **扁平假虚化**：人物全锐、背景从 1 米到 100 米糊成同一张纸，一眼看出不是真相机镜头；
6. **反复叠修越改越僵**：对同一张图连续 Image-to-Image 改 3 - 4 轮，把一次直出的通透光影和自然神态全改毁了。

**`ai-portrait-photo-skill` 沉淀自多轮 4K 实拍级海岛多巴胺穿搭组图实战复盘，把每一条有效经验与避坑红线固化进 `SKILL.md` 和可直接运行的脚本中。**

---

## 核心特性一览

| 模块 | 核心能力 |
| :--- | :--- |
| **1. 分层锁脸参考池** | 教 Agent 自动剔除眯眼照与早期气质偏差照，仅用亮眼无纹主力原图 + `gemini-api files upload` 一次上传复用 `files/<id>`，保证 45 张组图人脸高度统一 |
| **2. 眼型黄金甜区与零细纹肤质** | 严禁“放大瞪眼死盯镜头”与“强光眯眼”；60%+ 不看镜头/侧望/抓拍配比；零眼角细纹/零酒窝 + 平整透亮细腻 4K 真肤质 |
| **3. 真实身高与微健身身型** | 在 `config.local.json` 自定义身高（如 178cm 7.8 头身）、宽直肩宽与适度微健身手臂，全身照强制微低机位还原腿长 |
| **4. 全画幅四层渐进光学景深** | 模拟 Sony A7M5 + FE 35/50/85mm f/1.4 GM 光学特性：前景轻柔 → 近眼极锐 → 中景可读柔化 → 远景奶油光斑 |
| **5. 影棚 + 多场景穿搭预设库** | 内置专业影棚、海岛黄金沙滩、地中海悬崖、椰林复古街拍、极简无边泳池、蓝调暮色天台、城市咖啡馆等高审美预设 |
| **6. 工业化质检与隐私隔离** | 配套并发出图脚本 + 自动九宫格总览 + 100% 眼周放大复检图脚本；**0 API Key / 0 私人照片 / 0 个人路径** |

---

## 3 分钟快速上手

### 第 1 步：克隆到你的 Agent Skills 目录

```bash
git clone https://github.com/anvilreason/ai-portrait-photo-skill.git ~/.gemini/config/skills/ai-portrait-photo
cd ~/.gemini/config/skills/ai-portrait-photo
```

### 第 2 步：安装官方 `gemini-api` CLI 并配置你自己的 API Key

```bash
# 安装官方 gemini-api CLI
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash

# 将你的 Gemini API Key 安全存入系统钥匙串（切勿写入代码或仓库）
gemini-api configure --api-key "YOUR_OWN_GEMINI_API_KEY"
gemini-api whoami
```

### 第 3 步：准备个人脱敏本地配置（已被 `.gitignore` 忽略，永不上传）

```bash
cp config.example.json config.local.json
mkdir -p assets/my_face_refs
```

将你自己的 **5 - 6 张清晰、眼神自然舒展、无眯眼、无厚重滤镜的多角度实拍照片** 放进 `assets/my_face_refs/`，并在 `config.local.json` 中填好你的身高、体型偏好和输出目录。

### 第 4 步：直接对你的 AI Agent 下达拍摄指令

> 例如：“用 `ai-portrait-photo` 技能，给我拍一组 9 张海岛多巴胺穿搭 4K 实拍写真，先跑 3 张校准样张给我验收。”

或直接运行配套脚本生成与拼图质检：

```bash
# 运行示例并发批量出图（支持断点续传）
python3 scripts/generate_portraits.py --config config.local.json --jobs examples/sample_jobs.json

# 生成编号九宫格总览图 + 100% 眼周放大复检图
python3 scripts/build_qa_sheets.py --input-dir ./output/my_shoot --out-dir ./output/my_shoot/00_QA
```

---

## 隐私与安全承诺

- 本公开仓库 **不包含任何 API Key、Token、私人照片、真实姓名或个人本机路径**；
- `.gitignore` 默认拦截 `config.local.json`、`assets/my_face_refs/`、`output/`、`.env*`、`*.key`、`ref_file_uris.json`，防止误提交隐私素材。

---

## 目录结构

```text
ai-portrait-photo-skill/
├── SKILL.md                          # Agent 核心执行规范（支持 Antigravity / Claude Code / Codex / Cursor）
├── README.md                         # 项目介绍与 3 分钟上手指南
├── CHANGELOG.md                      # 版本迭代记录
├── LICENSE                           # MIT License
├── .gitignore                        # 隐私与本地资产拦截规则
├── config.example.json               # 本地配置模板（复制为 config.local.json 使用）
├── references/
│   ├── scene-presets.md              # 影棚 + 多场景旅拍与多巴胺穿搭预设库
│   └── aesthetic-redlines.md         # 6 大废片红线与提示词正反字典
└── scripts/
    ├── generate_portraits.py         # 通用并发出图脚本（自动上传复用参考图、断点续传、额度熔断）
    └── build_qa_sheets.py            # 自动生成编号九宫格总览 + 100% 眼周放大复检图
```

---

## 开源许可

[MIT License](./LICENSE)
