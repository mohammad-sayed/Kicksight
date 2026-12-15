"""Apply a snapshot of the cloud threads' running usage totals.

The daily scheduled run reads each Kicksight thread's session record and writes
them to a JSON file:

    {"taken_at": "2026-12-15T22:50:00Z",
     "sessions": [{"name": "Build the Android design system", "kind": "thread",
                   "created": "2026-12-14T20:13:51Z",
                   "model": "claude-opus-5-5", "effort": "medium", "replies": 88,
                   "context_tokens": 308716,
                   "usage": {"input_tokens": 1, "output_tokens": 2, "cache_read_tokens": 3,
                             "cache_write_tokens": 4, "cost_usd": 0.5}}]}

    python snapshot.py snapshot.json             # adds the day's cloud row to daily.csv
    python snapshot.py snapshot.json --baseline  # first run: record totals only

Each thread's spend for the day is its total now minus its total at the last
snapshot, so a missed day is not lost: it is counted on the next run's day.
"""
from __future__ import annotations

import argparse
import json

import tokenlib as t
from task import USAGE_KEYS


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("snapshot")
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--date", help="day to book the spend on (default: Berlin date of taken_at)")
    args = parser.parse_args()

    snap = json.loads(open(args.snapshot, encoding="utf-8").read())
    taken_at = t.parse_time(snap["taken_at"])
    date = args.date or t.berlin_date(taken_at)
    threads = {r["name"]: r for r in t.read_rows(t.THREADS_CSV)}
    task_threads = t.task_threads_on(date, "cloud")
    spent = task_spent = 0.0
    active = 0

    for s in snap["sessions"]:
        now = {col: s["usage"].get(key, 0) for key, col in USAGE_KEYS.items()}
        now["replies"] = s.get("replies", 0)
        prev = threads.get(s["name"])
        delta = t.diff(now, prev or {})
        row = prev or {"name": s["name"], "kind": s.get("kind", "thread"), "source": "cloud",
                       "first_seen": t.berlin_date(t.parse_time(s["created"])) if s.get("created") else date}
        row.update(model=s.get("model", row.get("model", "")), effort=s.get("effort", row.get("effort", "")),
                   context_tokens=str(s.get("context_tokens", row.get("context_tokens", ""))),
                   last_snapshot=snap["taken_at"], **{k: t.fmt_counter(k, t.num(v)) for k, v in now.items()})
        cost = float(delta["cost_usd"])
        if cost > 0.0001 and not args.baseline:
            spent += cost
            task_spent += cost if s["name"] in task_threads else 0.0
            if row.get("last_active_date") != date:
                active += 1
            row["last_active_date"] = date
        threads[s["name"]] = row

    t.write_rows(t.THREADS_CSV, t.THREAD_FIELDS, sorted(threads.values(), key=lambda r: r["first_seen"]))
    if args.baseline:
        print(f"Baseline recorded for {len(snap['sessions'])} sessions")
        return

    daily = t.read_rows(t.DAILY_CSV)
    day = next((r for r in daily if r["date"] == date and r["source"] == "cloud"), None)
    if day is None:
        day = {"date": date, "source": "cloud"}
        daily.append(day)
    cost = t.num(day.get("cost_usd")) + spent
    task_cost = t.num(day.get("task_cost_usd")) + task_spent
    day.update(cost_usd=f"{cost:.4f}", task_cost_usd=f"{task_cost:.4f}",
               untracked_cost_usd=f"{cost - task_cost:.4f}",
               active_threads=str(int(t.num(day.get("active_threads"))) + active))
    t.write_rows(t.DAILY_CSV, t.DAILY_FIELDS, sorted(daily, key=lambda r: (r["date"], r["source"])))
    print(f"{date} cloud: ${spent:.2f} across {active} newly active threads")


if __name__ == "__main__":
    main()
