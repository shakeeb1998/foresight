"""Foresight effectiveness and cost, from data foresight already keeps. Read-only, stdlib only.

    python3 metrics.py --since 2026-11-29 [--catches <repo>/.claude/foresight/catches.log ...]
                       [--incidents <workspace>/incidents] [--bench]

Sources:
  ledgers     ~/.foresight/ledgers/*.json ($FORESIGHT_HOME): tasks, matches, flags and their
              dispositions; a resolve's `at` second groups resolves sent in one shell call
  catches     catches.log lines: late catches, and whether the brief had named them
  incidents   miner output with the optional `foresight` / `rework_minutes` fields
  --bench     wall time of read-only fs.py calls (match --no-record, show, moment --no-record)

Prints one JSON report. "guard_notes_mentioning_a_find_rough" counts `applied` notes whose words suggest a guard found
something (red first, found, fixed, missed). Keyword matching over-counts (about half are plain green runs);
have an agent label the notes for a real count. Even labelled, it is a lower bound on catches before
done, because a guard that prevented a defect usually leaves no trace in its note.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

FIND = re.compile(r"\b(caught|found|went red|was red|red first|failed first|fixed|missed|regress\w*|exposed|"
                  r"stale|PROD-BUG)\b", re.I)
EMPTY = re.compile(r"\b(nothing found|found nothing|no (bug|regression|issue)s?( found)?|returns nothing)\b", re.I)
FS = Path(__file__).resolve().parents[2] / "foresight" / "fs.py"


def ledgers(since: str) -> dict:
    home = Path(os.environ.get("FORESIGHT_HOME", Path.home() / ".foresight")) / "ledgers"
    tasks, matches, status, calls, finds = set(), 0, Counter(), 0, Counter()
    for p in glob.glob(str(home / "*.json")):
        try:
            d = json.loads(Path(p).read_text())
        except (OSError, ValueError):
            continue
        tasks |= {(p, t["id"]) for t in d.get("tasks", []) if t.get("since", "") >= since}
        matches += sum(1 for e in d.get("log", []) if (e.get("at") or "") >= since)
        seconds = set()
        for f in d.get("flags", []):
            at = f.get("at") or ""
            if at < since:
                continue
            st = f.get("status", "open")
            status[st] += 1
            seconds.add((f.get("task_id"), at))
            note = f.get("note", "")
            if st == "applied" and FIND.search(note) and not EMPTY.search(note):
                finds[f["id"]] += 1
        calls += len(seconds)
    resolved = status["applied"] + status["na"]
    return {
        "tasks": len(tasks),
        "match_calls": matches,
        "dispositions": dict(status),
        "na_share": round(status["na"] / resolved, 3) if resolved else None,
        "resolve_shell_calls": calls,
        "guard_notes_mentioning_a_find_rough": sum(finds.values()),
        "guard_finds_by_id": finds.most_common(10),
    }


def catches(paths: list[str], since: str) -> dict:
    out = Counter()
    ids = Counter()
    for path in paths:
        for line in Path(path).read_text().splitlines():
            parts = [x.strip() for x in line.split("|")]
            if len(parts) < 4 or not re.match(r"\d{4}-\d\d-\d\d", parts[0]) or parts[0] < since:
                continue
            out["late_catches"] += 1
            tail = parts[-1].lower()
            out["in_brief_yes" if re.search(r"\byes\b", tail) else "in_brief_no"] += 1
            out["known_id" if re.match(r"(FS|L)-", parts[1]) else "new"] += 1
            ids[parts[1].split()[0]] += 1
    out_d = dict(out)
    if out["late_catches"]:
        out_d["in_brief_share"] = round(out["in_brief_yes"] / out["late_catches"], 3)
    out_d["top_ids"] = [x for x in ids.most_common(10) if x[0] != "NEW"]
    return out_d


def incidents(folder: str, since: str) -> dict:
    rows = []
    for f in glob.glob(os.path.join(folder, "*.jsonl")):
        for line in open(f, errors="replace"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("anti_pattern") and r.get("date", "") >= since:
                rows.append(r)
    mins = [float(r["rework_minutes"]) for r in rows
            if re.fullmatch(r"\d+(\.\d+)?", str(r.get("rework_minutes", ""))) and 0 < float(r["rework_minutes"]) < 1440]
    caught = Counter(r.get("caught_by", "") for r in rows)
    n = len(rows) or 1
    return {
        "incidents": len(rows),
        "foresight": dict(Counter(r.get("foresight", "unknown") for r in rows)),
        "rework_minutes": {"n": len(mins), "median": statistics.median(mins) if mins else None,
                           "mean": round(statistics.mean(mins), 1) if mins else None},
        "caught_by_user_or_later_share": round(sum(caught[k] for k in ("user", "qa", "staging", "prod")) / n, 3),
    }


def bench() -> dict:
    runs = {
        "python_startup": [sys.executable, "-c", "pass"],
        "match": [sys.executable, str(FS), "match", "--no-record", "add paginated endpoint with per-member counts"],
        "show": [sys.executable, str(FS), "show", "FS-06"],
        "moment": [sys.executable, str(FS), "moment", "verify", "--no-record"],
    }
    out = {}
    for name, cmd in runs.items():
        t0 = time.time()
        size = 0
        for _ in range(5):
            size = len(subprocess.run(cmd, capture_output=True, text=True).stdout.encode())
        out[name] = {"ms": round((time.time() - t0) * 200), "output_kb": round(size / 1024, 1)}
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", required=True)
    ap.add_argument("--catches", nargs="*", default=[])
    ap.add_argument("--incidents")
    ap.add_argument("--bench", action="store_true")
    a = ap.parse_args()
    report = {"since": a.since, "ledgers": ledgers(a.since)}
    if a.catches:
        report["catches"] = catches(a.catches, a.since)
    if a.incidents:
        report["incidents"] = incidents(a.incidents, a.since)
    if a.bench:
        report["bench"] = bench()
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
