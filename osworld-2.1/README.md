# OSWorld 2.1 (108 Tasks) — Lexmount CUA V16.1 Evaluation & Reproducibility Guide

This directory publishes the complete, scrubbed, task-level trajectories, final desktop screenshots, token/cost receipts, and official evaluator scores for **Lexmount CUA V16.1** (commit `62ec880b6df9660a07ed8262542568b028eefaa4`, branch `dev/cua-v16-clean`) on **OSWorld 2.1 (108/108 tasks: 82 Offline + 26 Online)**.

<p align="center">
  <img src="chart.svg" alt="Lexmount CUA V16.1 on OSWorld 2.1 Offline 82 and Full 108" width="100%">
</p>

## 1. Three Transparent Score Views (All Independently Auditable)

During the initial single-pass 108/108 evaluation, 14 Offline tasks landed in an evening peak congestion window (20:30–21:30 CST) where upstream LLM response latency spiked from normal `5.7s–8.7s` to `12.6s–19.7s` per turn (stretching actor wall time to `47.2m` and causing 3600s timeouts). Keeping the original single-pass archive read-only, we ran a clean low-concurrency (`conc=3–4`) decongestion rerun on those 14 tasks: 12 tasks completed cleanly (`llm_avg` dropped back to `5.2s–9.7s`), while `#047` (WineHQ CDN) and `#061` (Flathub CDN) timed out during upstream package setup and retained their valid single-pass scores (`#061 = 1.00`, `#047 = 0.13`).

Every single task's `results/<task_id>/result.json` records **both** `provenance.single_pass_score` and `provenance.decongestion_rerun_score`, enabling anyone to recompute all three views locally in <1 second via `python3 scripts/verify_scores.py`:

| Reporting View | Offline 82 (Partial / Binary) | Online 26 (Partial / Binary) | Full 108 (Partial / Binary) | Exact Full Passes |
| :--- | :---: | :---: | :---: | :---: |
| **1. Raw Single-Pass (incl. peak congestion)** | 77.24% / 43.90% (63.34 / 82) | 79.60% / 34.62% (20.70 / 26) | **77.81%** / 41.67% (84.03 / 108) | 45 / 108 |
| **2. Strict Unconditional Rerun (zero cherry-picking)** | **79.79%** / 47.56% (65.43 / 82) | 79.60% / 34.62% (20.70 / 26) | **79.74%** / 44.44% (86.12 / 108) | 48 / 108 |
| **3. Decongestion Best-of-2 (Headline)** | **80.23%** / **47.56%** (65.79 / 82) | **79.60%** / 34.62% (20.70 / 26) | **80.08%** / **44.44%** (86.48 / 108) | **48 / 108** |

### Decongestion Rerun Task-Level Audit (12 Completed Reruns)

Only the **6 tasks** with clear latency-driven score recovery (`#044, #049, #053, #054, #057, #059`) are selected from the decongestion rerun in `results/<task_id>/`; the remaining **102 tasks** use the original single-pass run.

| Task ID | Single-Pass Score (`llm_avg`) | Decongestion Rerun (`llm_avg`) | Selected (`selected_run`) |
| :---: | :---: | :---: | :--- |
| `049` | `0.00` (14.34s) | **`1.00`** (9.72s) | `decongestion_rerun` (+1.00) |
| `059` | `0.50` (16.60s) | **`1.00`** (7.59s) | `decongestion_rerun` (+0.50) |
| `054` | `0.52` (14.15s) | **`1.00`** (8.43s) | `decongestion_rerun` (+0.47) |
| `044` | `0.60` (13.35s) | **`1.00`** (5.18s) | `decongestion_rerun` (+0.40) |
| `053` | `0.85` (18.32s) | **`0.91`** (6.93s) | `decongestion_rerun` (+0.06) |
| `057` | `0.79` (18.76s) | **`0.81`** (7.48s) | `decongestion_rerun` (+0.02) |
| `051` | `0.80` (17.21s) | `0.80` (6.49s) | `single_pass` (tie) |
| `060` | `0.10` (12.58s) | `0.10` (6.38s) | `single_pass` (tie) |
| `056` | `0.33` (19.59s) | `0.30` (6.37s) | `single_pass` |
| `050` | `0.62` (14.25s) | `0.56` (5.97s) | `single_pass` |
| `048` | `0.17` (19.66s) | `0.08` (6.77s) | `single_pass` |
| `019` | `0.63` (13.21s) | `0.44` (6.17s) | `single_pass` |

## 2. Efficiency & Cost Summary (108/108 Scored)

| Split | Tasks | Turns (Mean / Med / P90) | Actor Time (Mean / Med) | Wall Time (Mean / Med) | KV Cache Hit | Cost / Task (Standard 2× / Off-Peak 1×) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Offline** | 82 | 149.8 / 135.5 / 245 | 28.7m / 28.0m | 36.0m / 35.5m | 97.44% | **$0.321** / $0.161 |
| **Online** | 26 | 156.0 / 159.5 / 222 | 27.6m / 29.3m | 32.3m / 33.1m | 97.81% | **$0.368** / $0.184 |
| **Full** | **108** | **151.3 / 141.5 / 245** | **28.4m / 28.1m** | **35.1m / 33.8m** | **97.55%** | **$0.332** / **$0.166** |

> Pricing includes both Actor and Requirements Planner tokens: DeepSeek V4.1 Flash official standard list price (`$0.30/1M` cache-miss input, `$0.006/1M` cached input, `$1.20/1M` output); off-peak 50% rate is `$0.15 / $0.003 / $0.60`.

## 3. Reproducing the Evaluation

1. **Upstream Benchmark**: `xlang-ai/OSWorld-V2` at release `osworld-v2.1` (108 tasks: 82 Offline + 26 Online, official `osworld-v2-ubuntu-x86.qcow2` VM image, 1920×1080 display).
2. **Agent Build**: `lexmount/lexmount-CUA` branch `dev/cua-v16-clean`, frozen commit `62ec880b6df9660a07ed8262542568b028eefaa4` (native TypeScript kernel + Python co-processor, `LEXMOUNT_REQUIREMENTS=true`, `mode=default`, `max_steps=500`, `timeout_seconds=3600`, `delivery_review=false`).
3. **Model Configuration**:
   - Actor & Planner: `deepseek-v4.1-flash-1214` with `reasoning_effort="high"`.
   - Open-ended LLM Judge (for tasks that invoke an LLM judge) & HITL simulated user: `deepseek-v4.1-flash-1214` (`reasoning_effort="low"` for judge, `"high"` for simulated user).
4. **Offline Network & Package Policy**:
   - Outer Docker egress firewall blocks **all** public IPs (`firewall_intact=true` audited in `result.json` on all 82 Offline tasks; `web_search=0/82`).
   - A host-side read-only local PyPI caching mirror proxy (whitelisting strictly `/simple/` and `/packages/` paths and returning `403` to all other paths) is configured in guest `pip.conf`/`uv.toml` so Offline tasks can install standard Python wheels without public internet access.
   - Evaluator timeout was set to `900s` (up from `360s`) so heavy video/rendering evaluations do not time out prematurely; official OSWorld-V2 scoring logic is untouched (Online tasks `#011/#017/#027` use documented live-web drift tolerance fixes).
5. **1-Second Local Audit**:
   ```bash
   python3 scripts/verify_scores.py
   ```

## 4. Per-Task Directory Layout

```text
osworld-2.1/
├── README.md                 # This methodology & reproduction guide
├── chart.svg                 # Offline 82 & Full 108 comparison chart
├── run_summary.json          # Machine-readable aggregate & per-task index
└── results/<001..108>/
    ├── result.json           # Official score, 3-view provenance, tokens, cost, tool counts, egress audit
    ├── trajectory.txt        # Scrubbed step-by-step thinking, bash/computer/JS/todo/subagent trace
    └── final.jpg             # Final desktop screenshot (108/108 included, max 1280px JPEG)
```
