"""Apply a snapshot of the cloud threads' running usage totals.

The daily scheduled run reads each Kicksight thread's session record and writes
them to a JSON file:

    {"taken_at": "2026-12-15T22:50:00Z",
     "sessions": [{"name": "Build the Android design system", "kind": "thread",
                   "created": "2026-12-14T20:13:51Z",
                   "model": "claude-opus-5-5", "effort": "medium", "replies": 88, "done": false,
                   "context_tokens": 308716,
                   "usage": {"input_tokens": 1, "output_tokens": 2, "cache_read_tokens": 3,
                             "cache_write_tokens": 4, "cost_usd": 0.5}}]}

    python snapshot.py snapshot.json             # adds the day's cloud row to daily.csv
    python snapshot.py snapshot.json --baseline  # first run: record totals only

Each thread's spend for the day is its total now minus its total at the last
snapshot, so a missed day is not lost: it is counted on the next run's day.

"done" is true for a thread whose list_threads state is "done" or that is
resolved; false otherwise, and always false for coordinators.

Auto-booking: a thread session marked "done": true that has no task row yet gets one in tasks.csv, with its whole
thread total, role "auto" and a task type guessed from its title. Under A1 a
thread is one task, so agents no longer need task.py for cloud threads. If the
thread is reopened later, its auto row is updated with the new totals.
Coordinators are never booked: they are overhead, not tasks.

Late booking: a thread's spend on a day when it had no task is booked as
untracked, and threads.csv keeps it per day in "untracked_by_day"
("2026-12-19:16.6200;..."). When the thread is auto-booked later, that spend is
moved from untracked to task cost on each of those days in daily.csv, so the
task's whole cost is counted as task spend.
"""
from __future__ import annotations

import argparse
import json

import tokenlib as t
from task import USAGE_KEYS


# First matching keyword in the thread title wins; fix a wrong guess by hand.
TYPE_KEYWORDS = [
    ("token", "tooling"), ("monitor", "tooling"), ("workflow", "tooling"),
    ("canvas", "tooling"), ("generator", "tooling"),
    ("review", "review"), ("decision", "review"),
    ("component", "ds-component"), ("design system", "ds-component"),
    ("screen", "app-screen"), ("wireframe", "wireframe-screen"),
    ("logo", "brand"), ("brand", "brand"), ("colour", "brand"), ("name", "brand"),
    ("readme", "docs"), ("journey", "docs"), ("doc", "docs"),
    ("evaluate", "research"), ("research", "research"), ("plan", "research"),
]


def guess_type(title: str) -> str:
    low = title.lower()
    return next((kind for word, kind in TYPE_KEYWORDS if word in low), "general")


def auto_book(snap: dict, date: str) -> dict[str, str]:
    """Add or refresh tasks.csv rows for finished threads that have no manual task row."""
    tasks = t.read_rows(t.TASKS_CSV)
    open_threads = {r["thread"] for r in t.read_rows(t.OPEN_TASKS_CSV)}
    by_thread = {}
    for r in tasks:
        by_thread.setdefault(r["thread"], []).append(r)
    prefix = "T-" + date.replace("-", "") + "-"
    used = [int(r["task_id"][len(prefix):]) for r in tasks
            if r["task_id"].startswith(prefix) and r["task_id"][len(prefix):].isdigit()]
    seq = max(used, default=0)
    booked = {}  # thread name -> task id
    for s in snap["sessions"]:
        if s.get("kind", "thread") != "thread" or not s.get("done") or s["name"] in open_threads:
            continue
        rows = by_thread.get(s["name"], [])
        if any(r["role"] != "auto" for r in rows):
            continue  # booked by hand with task.py
        counters = {col: t.fmt_counter(col, t.num(s["usage"].get(key, 0)))
                    for key, col in USAGE_KEYS.items()}
        counters["replies"] = str(s.get("replies", 0))
        if rows:
            row = rows[0]
            if t.num(row["cost_usd"]) >= t.num(counters["cost_usd"]) - 0.0001:
                continue
        else:
            seq += 1
            row = {"task_id": f"{prefix}{seq:02d}", "task_type": guess_type(s["name"]),
                   "title": s["name"], "thread": s["name"], "role": "auto", "source": "cloud",
                   "scope": "task", "action": t.current_action()["id"], "status": "done",
                   "started": t.berlin_date(t.parse_time(s["created"])) if s.get("created") else date,
                   "correction_rounds": ""}
            tasks.append(row)
        row.update(model=s.get("model", ""), effort=s.get("effort", ""), finished=date, **counters)
        booked[s["name"]] = row["task_id"]
    if booked:
        t.write_rows(t.TASKS_CSV, t.TASK_FIELDS, tasks)
    return booked


def parse_ledger(text: str) -> dict[str, float]:
    """Read "date:amount;date:amount" into a dict."""
    out = {}
    for part in filter(None, (text or "").split(";")):
        day, _, amount = part.partition(":")
        out[day] = out.get(day, 0.0) + t.num(amount)
    return out


def format_ledger(ledger: dict[str, float]) -> str:
    return ";".join(f"{day}:{amount:.4f}" for day, amount in sorted(ledger.items()) if amount > 0.0001)


def move_late_bookings(threads: dict, daily: list[dict], booked: dict[str, str]) -> float:
    """Move a newly booked thread's earlier untracked spend into task cost, day by day."""
    moved = 0.0
    for name in booked:
        row = threads.get(name)
        if not row:
            continue
        for day, amount in parse_ledger(row.get("untracked_by_day", "")).items():
            d = next((r for r in daily if r["date"] == day and r["source"] == "cloud"), None)
            if d is None:
                continue
            task_cost = t.num(d.get("task_cost_usd")) + amount
            d.update(task_cost_usd=f"{task_cost:.4f}",
                     untracked_cost_usd=f"{t.num(d.get('cost_usd')) - task_cost:.4f}")
            moved += amount
        row["untracked_by_day"] = ""
    return moved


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
    booked = {} if args.baseline else auto_book(snap, date)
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
            if s["name"] in task_threads:
                task_spent += cost
            elif row["kind"] == "thread":
                ledger = parse_ledger(row.get("untracked_by_day", ""))
                ledger[date] = ledger.get(date, 0.0) + cost
                row["untracked_by_day"] = format_ledger(ledger)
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
    moved = move_late_bookings(threads, daily, booked)
    t.write_rows(t.THREADS_CSV, t.THREAD_FIELDS, sorted(threads.values(), key=lambda r: r["first_seen"]))
    t.write_rows(t.DAILY_CSV, t.DAILY_FIELDS, sorted(daily, key=lambda r: (r["date"], r["source"])))
    print(f"{date} cloud: ${spent:.2f} across {active} newly active threads"
          + (f"; auto-booked {', '.join(booked.values())}" if booked else "")
          + (f"; moved ${moved:.2f} of earlier days' spend to task cost" if moved else ""))


if __name__ == "__main__":
    main()
