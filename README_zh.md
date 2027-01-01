# Lexmount Computer-Use & Browser Agent — 权威基准公开评测结果与全量轨迹

[English](README.md) · [中文说明](README_zh.md)

本仓库完整公开 **Lexmount CUA**（通用桌面 Computer-Use Agent）与 **Lexmount Browser Agent v2** 的逐题执行轨迹、官方评估器/裁判裁决、Token 与成本账单及终态截图，供社区研究者与开发者进行完全透明的复现与独立审计：

1. **Lexmount CUA V16.1**（冻结提交 `62ec880b`，分支 `dev/cua-v16-clean`，执行模型 `deepseek-v4.1-flash-1214` · `reasoning_effort=high`）在 **OSWorld 2.1（108/108 全集：82 题 Offline + 26 题 Online）** 与 **OSWorld-Verified（360 题）** 上的全量轨迹与审计账单。
2. **Lexmount Browser Agent v2**（冻结提交 `e26c48d2`，分支 `converted-to-js`，执行模型 `deepseek-v4.1-flash` · `reasoning_effort=high`）在 **6 大公网与桌面浏览器基准（总计 1,387 题）** 上的全量执行轨迹。

本仓库内全部 **1,855 题** 的 `result.json`、`trajectory.txt`、`final.jpg` 与对外发布的公开评测报告数值 **100% 逐题一致**；克隆后直接运行 `python3 scripts/verify_scores.py`，可在 1 秒内基于原始单题文件独立重算并核验全部 8 项基准得分（含 OSWorld 2.1 全部三种口径）。

---

## 一、一键本地独立复核（约 1 秒完成）

```bash
git clone https://github.com/lexmount/ComputerUseAgent-benchmarks.git
cd ComputerUseAgent-benchmarks
python3 scripts/verify_scores.py
```

---

## 二、Lexmount CUA V16.1（`62ec880`）— Computer-Use 基准

### OSWorld 2.1（108 题全集 = Offline 82 + Online 26）

<p align="center">
  <img src="osworld-2.1/chart.svg" alt="Lexmount CUA V16.1 OSWorld 2.1 对比图" width="100%">
</p>

| 统计口径 | Offline 82（Partial / Binary） | Online 26（Partial / Binary） | Full 108 全集（Partial / Binary） | 严格满分题数 |
| :--- | :---: | :---: | :---: | :---: |
| **1. 原始单轮（含晚高峰拥塞）** | 77.24% / 43.90%（63.34/82） | 79.60% / 34.62%（20.70/26） | **77.81%** / 41.67%（84.03/108） | 45 / 108 |
| **2. 严格无条件替换（零择优）** | **79.79%** / 47.56%（65.43/82） | 79.60% / 34.62%（20.70/26） | **79.74%** / 44.44%（86.12/108） | 48 / 108 |
| **3. 去拥塞两轮取优（主报告口径）** | **80.23%** / **47.56%**（65.79/82） | **79.60%** / 34.62%（20.70/26） | **80.08%** / **44.44%**（86.48/108） | **48 / 108** |

- **Offline 82 登顶官方榜 #1**：严格外层断公网（`firewall_intact=true` 82/82、`web_search=0/82`），主口径 **80.23%**（严格零择优 **79.79%**）双双超越 `Claude Opus 5 (max)`（`79.20%`），领先 `GPT-5.6 Sol (max)`（`64.13%`）达 `+16.10 pp` 而成本仅为后者的 **1/42**。
- **Full 108 首次突破 80%**：108/108 零缺分，Online 26 跃升至 **79.60%**；Full 108 主口径 **80.08% / 44.44%**（零择优 **79.74%**）同时超越 `Sai w/ Claude Opus 5`（`79.38% / 41.67%`，成本 `$14.34` 为我方 **43 倍**）、`openJiuwen`（`78.29%`，`$0.39`）与 `Claude Opus 5 (max)`（`77.67% / 44.33%`）。
- **效率与成本**：均回合 **151.3 步**（中位 `141.5`）、纯执行均耗时 **28.4 分钟**（人类中位 `96 分钟`）、KV 缓存命中率 **97.55%**、标准挂牌价单题仅 **$0.332**（闲时 5 折 **$0.166**，108 题总计仅 `$35.89` 标准价 / `$17.95` 闲时价）。
- **完整复现指南与逐题轨迹**：[`osworld-2.1/README.md`](osworld-2.1/README.md) · [`osworld-2.1/run_summary.json`](osworld-2.1/run_summary.json) · [`osworld-2.1/results/`](osworld-2.1/results)（收录全部 108 题 `result.json`、`trajectory.txt` 与 108 张 `final.jpg` 终态截图）。

### OSWorld-Verified（360 题全集 · 官方原版 `xlang-ai/OSWorld@ecd798ee`）

<p align="center">
  <img src="osworld-verified/chart.svg" alt="Lexmount CUA V16.1 OSWorld-Verified 360 分域成绩" width="100%">
</p>

- **固定 360 分母主分**：**81.35%**（`292.84/360`，完全满分 `284` 题）；**有效出分均分（`355/360`）**：**82.49%**（`5` 题纯基建/外网 `score=null`）；**严格 ≤100 主步截断分**：**79.96%**。
- **效率与成本**：均回合 **42.8 步**（中位 `36.0`）、纯执行均耗时 **5.93 分钟**（中位 `4.69` 分钟）、KV 缓存命中率 **95.80%**、标准挂牌价单题 **$0.0710**（闲时 5 折 **$0.0355**）。
- **完整轨迹与截图**：[`osworld-verified/README.md`](osworld-verified/README.md) · [`osworld-verified/run_summary.json`](osworld-verified/run_summary.json) · [`osworld-verified/results/`](osworld-verified/results)（收录 360 题 `result.json`、`trajectory.txt` 及 `353` 张 `final.jpg`）。

---

## 三、Lexmount Browser Agent v2（`e26c48d2`）— 六大浏览器基准（1,387 题）

> **历史版本存档**：如需查阅上一代 **v1.5（`c0488386`）** 全量 1,387 题轨迹，请切换至分支 [`v1.5-benchmarks`](https://github.com/lexmount/ComputerUseAgent-benchmarks/tree/v1.5-benchmarks) 或标签 [`v1.5`](https://github.com/lexmount/ComputerUseAgent-benchmarks/tree/v1.5)。

<p align="center">
  <img src="assets/overview.png" alt="Lexmount Browser Agent v2 六大基准双口径总览" width="100%">
</p>

| 基准名称 | 题量 | 全部执行题得分 (`X/Y`) | 排除外因后可评价得分 (`X/Z`) | 单题中位成本\* | 中位模型回合 | 中位单题耗时 | 汇总与逐题轨迹 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Online-Mind2Web** | 300 题 | **99.00%** (297/300) | **99.66%** (297/298) | $0.0155 | 36.0 回合 | 4 分 56 秒 | [`run_summary.json`](online-mind2web/run_summary.json) · [`results/`](online-mind2web/results) |
| **WebVoyager** | 512 题 | **97.27%** (498/512) | **98.61%** (498/505) | $0.0082 | 20.0 回合 | 2 分 10 秒 | [`run_summary.json`](webvoyager/run_summary.json) · [`results/`](webvoyager/results) |
| **BU Bench v1** | 100 题 | **92.00%** (92/100) | **97.87%** (92/94) | $0.0171 | 28.0 回合 | 4 分 32 秒 | [`run_summary.json`](bu-bench-v1/run_summary.json) · [`results/`](bu-bench-v1/results) |
| **BU Bench v2.1** | 200 题 | **79.38%** (15,875/20,000)\*\* | **84.52%** (15,875/18,783) | $0.0586 | 77.0 回合 | 13 分 21 秒 | [`run_summary.json`](bu-bench-v2.1/run_summary.json) · [`results/`](bu-bench-v2.1/results) |
| **OSWorld-Verified-75** | 75 题 | **79.99%** (59.99/75) | **84.50%** (59.99/71) | $0.0102 | 22.0 回合 | 2 分 15 秒 | [`run_summary.json`](osworld-75/run_summary.json) · [`results/`](osworld-75/results) |
| **Odysseys V1** | 200 题（1,225 细则） | **88.41%** (1,083/1,225) | **93.36%** (1,083/1,160) | $0.0610 | 89.0 回合 | 19 分 33 秒 | [`run_summary.json`](odysseys-v1/run_summary.json) · [`results/`](odysseys-v1/results) |

<sub>\* Browser Agent 全量 1,387 题总成本 `$44.11`（按 DeepSeek V4.1 Flash 官方离峰价 `$0.003/$0.15/$0.60` / 1M 计算）。</sub><br>
<sub>\*\* BU Bench v2.1 共 199/200 题完成官方判分（已判均分 `79.77%`）；仅 `bu2-076` 触发上游裁判内容审核拒判，严格不回退非标裁判。</sub>

---

## 四、脱敏与合规声明

在公开发布前，本仓库已通过全量自动化隐私与密钥扫描（所有已发布文本与 JSON 文件 **0 命中**），移除了全部 API Key、Token、内网 IP、内部网关域名、私密隧道端口及本地宿主绝对路径，同时 100% 完整保留题目、Agent 推理与操作轨迹、工具返回、终态截图与官方评分结果。
