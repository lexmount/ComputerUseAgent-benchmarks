# OSWorld-Verified (360 Tasks) — Full Trajectories & Evaluation Receipts

<p align="center">
  <img src="chart.svg" alt="Lexmount CUA V16.1 on OSWorld-Verified 360" width="100%">
</p>

## Summary Metrics

- **Agent**: Lexmount CUA V16.1 (`Onsight CUA`, commit `62ec880b6df9660a07ed8262542568b028eefaa4`)
- **Model**: `deepseek-v4.1-flash-1214` (`reasoning_effort=high`, `requirements=true`, `web_search=true`)
- **Evaluator**: Unmodified `xlang-ai/OSWorld@ecd798ee` (`OSWorld-Verified-nogdrive-360`)
- **Fixed 360 Denominator**: **81.35%** (`292.8447 / 360`, `284` exact full-success)
- **Observed Scored Mean (355 / 360 scored)**: **82.49%** (`5` unscored `score == null` infrastructure/external setup errors)
- **Strict ≤100 Main-Step Cutoff**: **79.96%**
- **Efficiency & Cost**: Mean **42.8 main turns** (median `36.0`, P90 `76`) · Mean **5.93m** actor execution time (median `4.69m`) · **95.80%** KV cache hit rate · **$0.0710 / task** standard list price (`$25.55` total) / **$0.0355 / task** off-peak (`$12.78` total)
- **Screenshots Included**: `353 / 360` final desktop screenshots (`final.jpg`)

## 10-Domain Breakdown

| Domain | Total | Scored | Fixed-Denominator Score | Scored-Only Mean | Unscored (`null`) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **LibreOffice Writer** (`libreoffice_writer`) | 23 | 23 | **99.99%** (23.00/23) | 99.99% | 0 |
| **VLC Media Player** (`vlc`) | 17 | 17 | **99.92%** (16.99/17) | 99.92% | 0 |
| **Thunderbird Mail** (`thunderbird`) | 15 | 15 | **93.33%** (14.00/15) | 93.33% | 0 |
| **OS & Shell** (`os`) | 24 | 24 | **87.50%** (21.00/24) | 87.50% | 0 |
| **LibreOffice Calc** (`libreoffice_calc`) | 47 | 47 | **87.23%** (41.00/47) | 87.23% | 0 |
| **Multi-Apps** (`multi_apps`) | 93 | 91 | **82.75%** (76.96/93) | 84.57% | 2 |
| **VS Code** (`vs_code`) | 23 | 22 | **82.61%** (19.00/23) | 86.36% | 1 |
| **LibreOffice Impress** (`libreoffice_impress`) | 47 | 46 | **76.39%** (35.90/47) | 78.05% | 1 |
| **Chrome Browser** (`chrome`) | 45 | 45 | **68.89%** (31.00/45) | 68.89% | 0 |
| **GIMP Image Editor** (`gimp`) | 26 | 25 | **53.85%** (14.00/26) | 56.00% | 1 |

## Independent 1-Second Audit

From the repository root, run:

```bash
python3 scripts/verify_scores.py
```
