# Lexmount Computer-Use & Browser Agent — Public Benchmark Results & Trajectories

[English](README.md) · [中文说明](README_zh.md)

This repository publishes the complete, auditable task-level execution traces, official evaluator/judge verdicts, token/cost receipts, and final screenshots for:

1. **Lexmount CUA V16.1** (frozen commit `62ec880b`, branch `dev/cua-v16-clean`, model `deepseek-v4.1-flash-1214`, `reasoning_effort=high`) on **OSWorld 2.1 (108/108 tasks: 82 Offline + 26 Online)** and **OSWorld-Verified (360 tasks)**.
2. **Lexmount Browser Agent v2** (frozen commit `e26c48d2`, branch `converted-to-js`, model `deepseek-v4.1-flash`, `reasoning_effort=high`) across **6 live web & desktop-browser benchmarks (1,387 tasks total)**.

Every single headline number in our evaluation reports is backed directly by the `result.json`, `trajectory.txt`, and `final.jpg` artifacts in this repository, and can be independently recomputed locally in ~1 second via `python3 scripts/verify_scores.py`.

---

## Independent Verification (1-Second Audit)

Clone this repository and run the included zero-dependency verification script to recompute every benchmark score (including all 3 transparent OSWorld 2.1 views + all 6 Browser Agent benchmarks) directly from all **1,855 `result.json` files**:

```bash
git clone https://github.com/lexmount/ComputerUseAgent-benchmarks.git
cd ComputerUseAgent-benchmarks
python3 scripts/verify_scores.py
```

---

## Part I: Lexmount CUA V16.1 (`62ec880`) — Computer-Use Benchmarks

### OSWorld 2.1 (108 Tasks = Offline 82 + Online 26)

<p align="center">
  <img src="osworld-2.1/chart.svg" alt="Lexmount CUA V16.1 on OSWorld 2.1" width="100%">
</p>

- **OSWorld 2.1 Offline (82 tasks, strict no-public-internet, 82/82 scored)**:
  - **Headline (Decongestion Best-of-2)**: **80.23% Partial (`65.79/82`) / 47.56% Binary (`39/82`)** — **#1 on the official Offline Partial leaderboard**, surpassing `Claude Opus 5 (max)` (`79.20%`, `+1.03 pp`) and `GPT-5.6 Sol (max)` (`64.13%`, `+16.10 pp` at **1/42nd the cost**).
  - **Strict Unconditional Decongestion Rerun (zero cherry-picking)**: **79.79% Partial / 47.56% Binary** — still #1 on Offline Partial (`+0.59 pp` over `Claude Opus 5 max`).
  - **Raw Single-Pass (incl. evening peak congestion)**: **77.24% Partial / 43.90% Binary**.
- **OSWorld 2.1 Full (108 tasks = Offline 82 + Online 26, 108/108 scored, 0 missing)**:
  - **Headline (Decongestion Best-of-2)**: **80.08% Partial (`86.48/108`) / 44.44% Binary (`48/108`)** — **Online 26 reaches 79.60%**; surpasses `Sai w/ Claude Opus 5` (`79.38% / 41.67%` @ `$14.34`) on both Partial (`+0.70 pp`) and Binary (`+2.77 pp`) at **1/43rd the cost**, surpasses `openJiuwen` (`78.29%` @ `$0.39`) by `+1.79 pp` at lower cost, and surpasses `Claude Opus 5 (max)` (`77.67% / 44.33%`) on both metrics.
  - **Strict Unconditional Decongestion Rerun (zero cherry-picking)**: **79.74% Partial / 44.44% Binary** (`+0.36 pp` over Sai, `+1.45 pp` over openJiuwen).
  - **Raw Single-Pass**: **77.81% Partial / 41.67% Binary**.
- **Efficiency & Cost**: Mean **151.3 turns** (median `141.5`) · Mean **28.4m** actor time (`35.1m` wall, vs human median `96m`) · **97.55%** KV cache hit rate · **$0.332 / task** standard list price (**$0.166 / task** off-peak 50% rate; total `$35.89` standard / `$17.95` off-peak across all 108 tasks).
- **Artifacts & Full Reproduction Guide**: [`osworld-2.1/README.md`](osworld-2.1/README.md) · [`osworld-2.1/run_summary.json`](osworld-2.1/run_summary.json) · [`osworld-2.1/results/`](osworld-2.1/results) (`108` tasks, `108` final screenshots).

### OSWorld-Verified (360 Tasks · Unmodified `xlang-ai/OSWorld@ecd798ee`)

<p align="center">
  <img src="osworld-verified/chart.svg" alt="Lexmount CUA V16.1 on OSWorld-Verified 360" width="100%">
</p>

- **Fixed 360 Denominator**: **81.35%** (`292.84 / 360`, `284` exact full-success) · **Observed Scored Mean (`355/360`)**: **82.49%** (`5` unscored `score == null` infrastructure/external errors) · **Strict ≤100 Main-Step Cutoff**: **79.96%**.
- **Efficiency & Cost**: Mean **42.8 turns** (median `36.0`) · Mean **5.93m** actor execution time (median `4.69m`) · **95.80%** KV cache hit rate · **$0.0710 / task** standard (**$0.0355** off-peak).
- **Artifacts**: [`osworld-verified/README.md`](osworld-verified/README.md) · [`osworld-verified/run_summary.json`](osworld-verified/run_summary.json) · [`osworld-verified/results/`](osworld-verified/results) (`360` tasks, `353` final screenshots).

---

## Part II: Lexmount Browser Agent v2 (`e26c48d2`) — 6 Web & Browser Benchmarks (1,387 Tasks)

> **Historical Archive**: Looking for the previous **v1.5 (`c0488386`)** 1,387-task release? See branch [`v1.5-benchmarks`](https://github.com/lexmount/ComputerUseAgent-benchmarks/tree/v1.5-benchmarks) / tag [`v1.5`](https://github.com/lexmount/ComputerUseAgent-benchmarks/tree/v1.5).

<p align="center">
  <img src="assets/overview.png" alt="Lexmount Browser Agent v2 — 6-Benchmark Dual-Metric Overview" width="100%">
</p>

| Benchmark | Tasks | All Executed (`X/Y`) | Evaluable (`X/Z`) | Median Cost / Task\* | Median Turns | Median Wall Time | Summary & Traces |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Online-Mind2Web** | 300 | **99.00%** (297/300) | **99.66%** (297/298) | $0.0155 | 36.0 | 4m 56s | [`run_summary.json`](online-mind2web/run_summary.json) · [`results/`](online-mind2web/results) |
| **WebVoyager** | 512 | **97.27%** (498/512) | **98.61%** (498/505) | $0.0082 | 20.0 | 2m 10s | [`run_summary.json`](webvoyager/run_summary.json) · [`results/`](webvoyager/results) |
| **BU Bench v1** | 100 | **92.00%** (92/100) | **97.87%** (92/94) | $0.0171 | 28.0 | 4m 32s | [`run_summary.json`](bu-bench-v1/run_summary.json) · [`results/`](bu-bench-v1/results) |
| **BU Bench v2.1** | 200 | **79.38%** (15,875/20,000)\*\* | **84.52%** (15,875/18,783) | $0.0586 | 77.0 | 13m 21s | [`run_summary.json`](bu-bench-v2.1/run_summary.json) · [`results/`](bu-bench-v2.1/results) |
| **OSWorld-Verified-75** | 75 | **79.99%** (59.99/75) | **84.50%** (59.99/71) | $0.0102 | 22.0 | 2m 15s | [`run_summary.json`](osworld-75/run_summary.json) · [`results/`](osworld-75/results) |
| **Odysseys V1** | 200 (1,225 rubrics) | **88.41%** (1,083/1,225) | **93.36%** (1,083/1,160) | $0.0610 | 89.0 | 19m 33s | [`run_summary.json`](odysseys-v1/run_summary.json) · [`results/`](odysseys-v1/results) |

<sub>\* Total cost across all **1,387 Browser Agent tasks** is **$44.11** (`$0.0318` mean / `$0.0162` median per task) at DeepSeek V4.1 Flash official off-peak pricing (`$0.003/1M` cached input, `$0.15/1M` cache-miss input, `$0.60/1M` output).</sub><br>
<sub>\*\* On BU Bench v2.1, 199/200 tasks were judged (judged mean **79.77%**); 1 task (`bu2-076`) triggered an upstream judge `content_filter` refusal and was strictly not re-graded with an unofficial fallback model.</sub>

---

## Repository Structure

```text
ComputerUseAgent-benchmarks/
├── README.md                         # English overview & verification guide (this file)
├── README_zh.md                      # Chinese documentation (中文说明)
├── LICENSE                           # MIT License
├── summary.json                      # Machine-readable aggregate metrics across all benchmarks
├── scripts/
│   └── verify_scores.py              # Zero-dependency 1-second local score auditor (1,855 tasks)
├── osworld-2.1/                      # Lexmount CUA V16.1 — 108 tasks (82 Offline + 26 Online)
│   ├── README.md                     # Detailed methodology, 3-view audit & reproduction steps
│   ├── chart.svg                     # Offline 82 & Full 108 leaderboard comparison
│   ├── run_summary.json              # Full aggregate + per-task provenance index
│   └── results/<001..108>/
│       ├── result.json               # Official score, 3-view provenance, tokens, cost & tool counts
│       ├── trajectory.txt            # Full scrubbed step-by-step reasoning, tool calls & outputs
│       └── final.jpg                 # Final desktop screenshot (108/108 included)
├── osworld-verified/                 # Lexmount CUA V16.1 — 360 tasks (10 Linux domains)
├── online-mind2web/                  # Browser Agent v2 — 300 tasks
├── webvoyager/                       # Browser Agent v2 — 512 tasks
├── bu-bench-v1/                      # Browser Agent v2 — 100 tasks
├── bu-bench-v2.1/                    # Browser Agent v2 — 200 tasks
├── osworld-75/                       # Browser Agent v2 — 75 tasks
└── odysseys-v1/                      # Browser Agent v2 — 200 tasks (1,225 rubrics)
```

---

## Sanitization Policy & License

Automated pre-publish scrubbing removes all API keys, tokens, credentials, internal IPs, internal hostnames, private relay ports, and local host filesystem paths (verified **0 hits** across all published JSON and text traces) while preserving 100% of task prompts, agent reasoning, tool invocations, outputs, screenshots, and official evaluator scores.

Released under the [MIT License](LICENSE). Benchmark task definitions remain the intellectual property of their respective authors (OSWorld-V2, OSWorld, Online-Mind2Web, WebVoyager, Browser Use BU Bench, and Odysseys).
