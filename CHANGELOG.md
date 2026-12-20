# Changelog

All notable changes to `ai-portrait-photo-skill` will be documented in this file.

## [v1.0.0] - 2026-12-20

### Added
- **完整发布实拍级 AI 人物写真 Agent Skill（`SKILL.md`）**：基于官方 `gemini-api` CLI + `gemini-nano-banana-3`，沉淀专业影棚与多场景旅拍实拍工作流。
- **8 大实战核心标准与避坑红线（`references/aesthetic-redlines.md`）**：
  - 确立「眼型黄金甜区」：严禁放大圆瞪直勾勾盯镜头（恐怖谷感），严禁强光眯缝窄眼；单组 60%+ 采用不看镜头/侧望/抓拍构图；
  - 确立「零眼角细纹、零酒窝、平整透亮好肤质」不可妥协底线与 4K 放大级微观肌理描述法；
  - 确立真实身高比例（如 178cm 7.8 头身 + 1.15m 微低机位）与宽肩+克制微健身手臂体型配方；
  - 确立 Sony A7M5 + FE G Master 四层 Z 轴渐进物理光学景深（前景 → 合焦面 → 中景 → 远景奶油光斑）；
  - 确立「3 张校准样张 + 一遍直出优先 > 多轮叠加重绘 + 100% 眼周放大复检 + 废片库归档」工业化流程。
- **影棚 + 多场景旅拍穿搭预设库（`references/scene-presets.md`）**：覆盖高级灰/窗影专业影棚、海岛珊瑚沙滩、地中海悬崖露台、椰林复古街拍、极简无边泳池、粉紫暮色天台与城市咖啡馆。
- **开箱即用脱敏工具脚本**：
  - `scripts/generate_portraits.py`：自动上传复用参考图 `files/<id>`、并发出图、断点续传与计费/额度异常自动熔断；
  - `scripts/build_qa_sheets.py`：自动拼接编号九宫格总览图与 100% 脸部眼周放大核验图。
- **严格隐私隔离**：`config.example.json` + `.gitignore`，0 API Key / 0 私人照片 / 0 本地绝对路径。
