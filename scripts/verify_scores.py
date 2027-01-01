#!/usr/bin/env python3
"""Independent 1-second auditor: recompute all Computer-Use (OSWorld 2.1 +
OSWorld-Verified 360) and Browser Agent (6-benchmark) scores directly from the
per-task result.json files in this repository.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_results(bench: str) -> list[dict]:
    rdir = ROOT / bench / "results"
    out = []
    for p in sorted(rdir.glob("*/result.json")):
        out.append(json.loads(p.read_text(encoding="utf-8")))
    return out


def verify_osworld21(master: dict) -> tuple[int, int]:
    rows = load_results("osworld-2.1")
    n = len(rows)
    shots = sum(1 for r in rows if (ROOT / "osworld-2.1" / "results" / r["task_id"] / "final.jpg").exists())
    exp = master["cua_benchmarks"]["osworld-2.1"]

    def calc_view(mode: str) -> dict:
        off, onl = [], []
        for r in rows:
            pr = r["provenance"]
            s0 = float(pr["single_pass_score"])
            s1 = pr.get("decongestion_rerun_score")
            if mode == "single_pass_raw":
                val = s0
            elif mode == "decongestion_unconditional":
                val = float(s1) if s1 is not None else s0
            elif mode == "decongestion_best_of_two":
                val = max(s0, float(s1)) if s1 is not None else s0
                assert abs(val - float(r["score"])) <= 1e-5, f"score mismatch on {r['task_id']}"
            else:
                raise ValueError(mode)
            (off if r["split"] == "offline" else onl).append(val)
        assert len(off) == 82 and len(onl) == 26
        return {
            "offline_partial_pct": round(100.0 * sum(off) / 82, 2),
            "offline_binary_pct": round(100.0 * sum(1 for x in off if x >= 0.9999) / 82, 2),
            "online_partial_pct": round(100.0 * sum(onl) / 26, 2),
            "online_binary_pct": round(100.0 * sum(1 for x in onl if x >= 0.9999) / 26, 2),
            "full_partial_pct": round(100.0 * (sum(off) + sum(onl)) / 108, 2),
            "full_binary_pct": round(100.0 * sum(1 for x in off + onl if x >= 0.9999) / 108, 2),
        }

    print("\n=== Lexmount CUA V16.1 (62ec880) — Computer-Use Benchmarks ===")
    print(f"{'Benchmark / View':34s} | {'Tasks':>5s} | {'Primary / Offline':>17s} | {'Scored / Online':>17s} | {'Full / <=100':>15s} | {'Shots':>5s} | Status")
    print("-" * 114)
    for mode, label in [
        ("single_pass_raw", "OSWorld 2.1 (Raw Single-Pass)"),
        ("decongestion_unconditional", "OSWorld 2.1 (Strict Uncond)"),
        ("decongestion_best_of_two", "OSWorld 2.1 (Best-of-2 Headline)"),
    ]:
        got = calc_view(mode)
        want = exp["score_views"][mode]
        ok = n == exp["total_tasks"] and all(abs(got[k] - want[k]) <= 0.01 for k in want)
        status = "PASS" if ok else "MISMATCH"
        print(
            f"{label:34s} | {n:5d} | "
            f"{got['offline_partial_pct']:7.2f}% / {got['offline_binary_pct']:5.2f}% | "
            f"{got['online_partial_pct']:7.2f}% / {got['online_binary_pct']:5.2f}% | "
            f"{got['full_partial_pct']:6.2f}%/{got['full_binary_pct']:5.2f}% | "
            f"{shots:5d} | {status}"
        )
        if not ok:
            print("  MISMATCH:", got, "vs", want)
            sys.exit(1)
    return n, shots


def verify_osworld_verified(master: dict) -> tuple[int, int]:
    rows = load_results("osworld-verified")
    n = len(rows)
    shots = sum(1 for r in rows if (ROOT / "osworld-verified" / "results" / r["task_id"] / "final.jpg").exists())
    exp = master["cua_benchmarks"]["osworld-verified"]
    scored_rows = [r for r in rows if isinstance(r.get("score"), (int, float))]
    score_sum = sum(float(r["score"]) for r in scored_rows)
    fixed_pct = round(score_sum / n * 100.0, 2)
    scored_pct = round(score_sum / len(scored_rows) * 100.0, 2)
    c100_sum = sum(float(r["score"]) for r in scored_rows if (r.get("metrics") or {}).get("turns", 0) <= 100)
    c100_pct = round(c100_sum / n * 100.0, 2)
    ok = (
        n == exp["total_tasks"]
        and len(scored_rows) == exp["scored_tasks"]
        and abs(fixed_pct - exp["fixed_360_pct"]) <= 0.01
        and abs(scored_pct - exp["scored_only_pct"]) <= 0.01
        and abs(c100_pct - exp["cutoff_100_steps_pct"]) <= 0.01
    )
    status = "PASS" if ok else "MISMATCH"
    print(
        f"{'OSWorld-Verified (360 Fixed)':34s} | {n:5d} | "
        f"{fixed_pct:16.2f}% | "
        f"{scored_pct:10.2f}% ({len(scored_rows)}) | "
        f"<=100: {c100_pct:6.2f}% | "
        f"{shots:5d} | {status}"
    )
    if not ok:
        print("  MISMATCH:", fixed_pct, scored_pct, c100_pct, "vs", exp)
        sys.exit(1)
    return n, shots


def verify() -> None:
    master = json.loads((ROOT / "summary.json").read_text(encoding="utf-8"))
    total_tasks = 0
    total_shots = 0

    if "cua_benchmarks" in master and "osworld-2.1" in master["cua_benchmarks"]:
        cua_n, cua_s = verify_osworld21(master)
        total_tasks += cua_n
        total_shots += cua_s

    if "cua_benchmarks" in master and "osworld-verified" in master["cua_benchmarks"]:
        ov_n, ov_s = verify_osworld_verified(master)
        total_tasks += ov_n
        total_shots += ov_s

    print("\n=== Lexmount Browser Agent v2 (e26c48d2) — Web & Browser Benchmarks ===")
    print(f"{'Benchmark':22s} | {'Tasks':>5s} | {'All Executed':>14s} | {'Evaluable':>14s} | {'Shots':>5s} | Status")
    print("-" * 82)

    for bench in ("online-mind2web", "webvoyager", "bu-bench-v1", "bu-bench-v2.1", "osworld-75", "odysseys-v1"):
        rows = load_results(bench)
        n = len(rows)
        shots = sum(1 for r in rows if (ROOT / bench / "results" / r["task_id"] / "final.jpg").exists())
        total_tasks += n
        total_shots += shots

        if bench in ("online-mind2web", "webvoyager", "bu-bench-v1"):
            passed = sum(1 for r in rows if r["score"] == 1)
            eval_den = sum(1 for r in rows if r["evaluable"])
            all_pct = round(passed / n * 100, 2)
            eval_pct = round(passed / eval_den * 100, 2)
        elif bench == "osworld-75":
            ss = sum(r["score"] for r in rows if isinstance(r["score"], (int, float)))
            eval_den = sum(1 for r in rows if r["evaluable"])
            all_pct = round(ss / n * 100, 2)
            eval_pct = round(ss / eval_den * 100, 2)
        elif bench == "bu-bench-v2.1":
            earned = sum(r["score"] for r in rows if isinstance(r["score"], (int, float)))
            eval_wt = sum(r["evaluable_weight"] for r in rows)
            all_pct = round(earned / float(n), 2)
            eval_pct = round(earned / eval_wt * 100, 2)
        elif bench == "odysseys-v1":
            rt = sum(r["rubrics_total"] for r in rows)
            rp = sum(r["rubrics_passed"] for r in rows)
            re_ = sum(r["evaluable_rubrics"] for r in rows)
            all_pct = round(rp / rt * 100, 2)
            eval_pct = round(rp / re_ * 100, 2)

        exp = master["benchmarks"][bench]
        ok = (
            n == exp["total_tasks"]
            and abs(all_pct - exp["pass_rate_all_pct"]) <= 0.01
            and abs(eval_pct - exp["pass_rate_evaluable_pct"]) <= 0.01
        )
        status = "PASS" if ok else "MISMATCH"
        print(f"{exp['display_name']:22s} | {n:5d} | {all_pct:13.2f}% | {eval_pct:13.2f}% | {shots:5d} | {status}")
        if not ok:
            sys.exit(1)

    print("-" * 82)
    print(f"Verified {total_tasks} tasks and {total_shots} final screenshots across 8 benchmarks: ALL PASSED!")


if __name__ == "__main__":
    verify()
