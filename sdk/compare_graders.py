#!/usr/bin/env python3
"""`sdk/comparison.json`: the SDK grade job measured the way the bench measures the Claude Code one.

    bench/runs/_live/sdk-venv/bin/python sdk/compare_graders.py \
        [--run bench/runs/final/20261210-065329-french-horn-technique-m30-r1]

For each submission it scores two grades files against the topic's ground truth
(`bench/own/<topic>/grading.json`): the Claude Code grader's file under
`<run>/grade-sN/outputs/grades/`, and this port's file under `sdk/outputs/sN/grades/`.
The metrics come from `p3/score.py` itself (`grade_metrics`, `pooled_grades`), and the token and
list-price figures from `p3/claude.py`'s `usage_totals()`, so the numbers are the same quantities
`<run>/score.json` and `<run>/run.json` report, not a re-implementation of them.

The Claude Code numbers are not recomputed from the outputs here; they are read out of the run's
own `score.json` and `run.json` (that is the measurement the project already made), and the SDK
numbers are computed with the same functions on the same ground truth.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from p3 import topic  # noqa: E402
from p3.score import grade_metrics, pooled_grades  # noqa: E402

DEFAULT_RUN = "bench/runs/final/20261210-065329-french-horn-technique-m30-r1"
REPO = Path(__file__).resolve().parent.parent


def cc_numbers(run_dir: Path, sub: str, true_items: list[dict]) -> dict:
    """The Claude Code grader's metrics for one submission, from the run's own score.json, plus
    its cost and time from run.json."""
    score = json.loads((run_dir / "score.json").read_text(encoding="utf-8"))
    entry = score["jobs"]["grade"]["submissions"][sub]
    run = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    scenario = next(s for s in run["scenarios"] if s["id"] == f"grade-{sub}")
    metrics = grade_metrics(true_items, _read(run_dir / f"grade-{sub}" / "outputs" / entry["grades"]))
    assert metrics["verdict_agreement"] == entry["verdict_agreement"], (
        f"recomputed verdict agreement {metrics['verdict_agreement']} != score.json "
        f"{entry['verdict_agreement']} for {sub}: the ground truth or the file changed")
    return {
        "grader": "claude-code",
        "grades_file": str((run_dir / f"grade-{sub}" / "outputs" / entry["grades"]).relative_to(REPO)),
        "status": entry.get("status"),
        "schema_ok": entry.get("schema_ok"),
        "schema_errors": entry.get("schema_errors"),
        "ok": entry.get("ok"),
        "items": metrics["items"],
        "counts": metrics["counts"],
        "verdict_agreement": entry["verdict_agreement"],
        "false_wrong_rate": entry["false_wrong_rate"],
        "misconception_hit_rate": entry["misconception_hit_rate"],
        "feedback_present": entry["feedback_present"],
        "tokens": scenario["tokens"],
        "cost_usd_list": scenario["cost_usd_list"],
        "minutes": round(scenario["duration_ms"] / 60000.0, 3),
        "num_turns": scenario.get("num_turns"),
        "subagents": scenario.get("subagents"),
        "model": run.get("model"),
        "claude_version": run.get("claude_version"),
        "wall_clock": "p3 bench's scenario duration_ms, which is the `claude -p` subprocess wall time",
    }


def sdk_numbers(sub: str, true_items: list[dict], logs_dir: Path, outputs_dir: Path) -> dict:
    """This port's metrics for one submission, scored against the same ground truth, with the
    tokens and time taken from the SDK result message the run recorded."""
    out_dir = outputs_dir / sub
    grades = sorted((out_dir / "grades").glob(f"*-{sub}.json")) if (out_dir / "grades").is_dir() else []
    rel = f"grades/{grades[0].name}" if grades else None
    doc = _read(grades[0]) if grades else None
    metrics = grade_metrics(true_items, doc)
    summary = json.loads((logs_dir / f"{sub}.json").read_text(encoding="utf-8"))
    last = summary["last"]
    # The grader already summed modelUsage the way p3.claude.usage_totals() does; keep that
    # figure so the two graders' costs are the same quantity.
    errors: list[str] = []
    if doc is None:
        errors = ["no grades file"]
    else:
        from p3.score import grade_schema_errors
        errors = grade_schema_errors(doc)
    return {
        "grader": "agent-sdk",
        "grades_file": str((out_dir / rel).relative_to(REPO)) if rel else None,
        "status": last["status"],
        "schema_ok": not errors,
        "schema_errors": errors,
        "ok": doc is not None,
        "items": metrics["items"],
        "counts": metrics["counts"],
        "verdict_agreement": metrics["verdict_agreement"],
        "false_wrong_rate": metrics["false_wrong_rate"],
        "misconception_hit_rate": metrics["misconception_hit_rate"],
        "feedback_present": metrics["feedback_present"],
        "tokens": last["tokens"],
        "cost_usd_list": last["cost_usd_list"],
        "minutes": summary["wall_minutes_total"],
        "attempt_minutes": [a["wall_minutes"] for a in summary["attempts"]],
        "sdk_duration_ms": last["sdk_duration_ms"],
        "num_turns": last["num_turns"],
        "subagents": summary["subagents"],
        "tool_uses": summary["tool_uses"],
        "permission_denials": summary["permission_denials"],
        "guard_blocks": summary["guard_blocks"],
        "attempts": summary["attempts"],
        "models": last["models"],
        "cli": summary["engine"],
        "wall_clock": "this port's wall time around the SDK session, as recorded in sdk/logs",
    }


def _read(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def differences(cc: dict, sdk: dict) -> list[dict]:
    """Items where the two graders disagree on a verdict or a misconception id."""
    out = []
    by_id = {i["id"]: i for i in sdk["items"]}
    for item in cc["items"]:
        other = by_id.get(item["id"]) or {}
        if item["verdict"] != other.get("verdict") or item["misconception"] != other.get("misconception"):
            out.append({
                "id": item["id"],
                "true_verdict": item["true_verdict"],
                "true_misconception": item["true_misconception"],
                "claude_code": {"verdict": item["verdict"], "misconception": item["misconception"],
                                "agrees_with_truth": item["agree"]},
                "agent_sdk": {"verdict": other.get("verdict"), "misconception": other.get("misconception"),
                              "agrees_with_truth": other.get("agree")},
            })
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare the SDK grader with the Claude Code grader.")
    parser.add_argument("--run", default=DEFAULT_RUN, type=Path)
    parser.add_argument("--topic", default="french-horn-technique")
    parser.add_argument("--outputs", type=Path, default=REPO / "sdk" / "outputs")
    parser.add_argument("--logs", type=Path, default=REPO / "sdk" / "logs")
    parser.add_argument("--out", type=Path, default=REPO / "sdk" / "comparison.json")
    args = parser.parse_args()

    run_dir = args.run if args.run.is_absolute() else REPO / args.run
    tp = topic.load(args.topic, REPO)
    comparison: dict = {
        "topic": tp.id,
        "graded_quiz": tp.graded_quiz,
        "ground_truth": f"bench/own/{tp.id}/grading.json",
        "claude_code_run": str(run_dir.relative_to(REPO)),
        "claude_code_config": json.loads((run_dir / "run.json").read_text(encoding="utf-8")).get("config"),
        "engine": {"base_url": "http://127.0.0.1:8090", "model": "basalt-sc117"},
        "metrics_source": "p3/score.py grade_metrics() and pooled_grades(); tokens from p3/claude.py usage_totals()",
        "submissions": {},
    }
    pooled = {"claude-code": [], "agent-sdk": []}
    for sub in tp.submissions:
        true_items = tp.true_grades(sub)
        cc = cc_numbers(run_dir, sub, true_items)
        sdk = sdk_numbers(sub, true_items, args.logs, args.outputs)
        pooled["claude-code"].append(cc)
        pooled["agent-sdk"].append(sdk)
        comparison["submissions"][sub] = {
            "true_items": true_items,
            "claude-code": cc,
            "agent-sdk": sdk,
            "item_differences": differences(cc, sdk),
        }
    for name, subs in pooled.items():
        comparison.setdefault("pooled_over_both_submissions", {})[name] = {
            **pooled_grades(subs),
            "counts": {k: sum(s["counts"][k] for s in subs)
                       for k in ("n", "agree", "true_correct", "false_wrong", "true_misconception",
                                 "misconception_hit", "feedback")},
            "tokens": {t: sum(g["tokens"][t] for g in subs)
                       for t in ("input", "output", "cache_read", "cache_write")},
            "minutes": round(sum(s["minutes"] for s in subs), 3),
            "cost_usd_list": round(sum(s["cost_usd_list"] or 0.0 for s in subs), 6),
            "num_turns": sum(s["num_turns"] or 0 for s in subs),
        }
    args.out.write_text(json.dumps(comparison, indent=2) + "\n", encoding="utf-8")

    for sub, block in comparison["submissions"].items():
        for name in ("claude-code", "agent-sdk"):
            g = block[name]
            print(f"{sub} {name:11s} verdict {g['verdict_agreement']}  false-wrong {g['false_wrong_rate']}  "
                  f"misconception {g['misconception_hit_rate']}  feedback {g['feedback_present']}  "
                  f"in {g['tokens']['input']} out {g['tokens']['output']}  {g['minutes']} min  "
                  f"${g['cost_usd_list']}")
        print(f"{sub} item differences: {json.dumps(block['item_differences'])}")
    print(json.dumps(comparison["pooled_over_both_submissions"], indent=2)[:800])
    print(f"wrote {args.out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
