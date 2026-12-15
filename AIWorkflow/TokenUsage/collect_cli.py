"""Rebuild the CLI rows of daily.csv from Claude Code's local logs for this project.

Run it at the end of a Claude Code session (the SessionEnd hook in
.claude/settings.json does this), or by hand:

    python AIWorkflow/TokenUsage/collect_cli.py

It recomputes the last 25 days from the logs, so running it twice changes
nothing. Older rows are kept as they are, because Claude Code deletes logs
after 30 days by default. Logs only exist on this PC, so run it at least weekly. Cost is computed from tokens with the
prices in tokenlib.py, because the logs do not record cost.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import timedelta

import tokenlib as t


def main() -> None:
    records = [r for r in t.read_cli_usage() if not r["prompt"]]
    if not records:
        print("No Claude Code logs found for this project; nothing to do")
        return
    unpriced = {r["model"] for r in records if not r["priced"]}

    by_day: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for r in records:
        by_day[t.berlin_date(r["time"])][t.cli_label(r["session"])] += r["cost_usd"]

    frozen_before = t.berlin_date(t.now_utc() - timedelta(days=25))
    daily = [r for r in t.read_rows(t.DAILY_CSV) if r["source"] != "cli" or r["date"] < frozen_before]
    for date, sessions in by_day.items():
        if date < frozen_before:
            continue
        task_sessions = t.task_threads_on(date, "cli")
        cost = sum(sessions.values())
        task_cost = sum(c for s, c in sessions.items() if s in task_sessions)
        daily.append({"date": date, "source": "cli", "cost_usd": f"{cost:.4f}",
                      "task_cost_usd": f"{task_cost:.4f}",
                      "untracked_cost_usd": f"{cost - task_cost:.4f}",
                      "active_threads": str(sum(1 for c in sessions.values() if c > 0))})
    t.write_rows(t.DAILY_CSV, t.DAILY_FIELDS, sorted(daily, key=lambda r: (r["date"], r["source"])))
    print(f"CLI usage rebuilt from {frozen_before} on")
    if unpriced:
        print(f"No price for {', '.join(sorted(unpriced))}: add it to PRICES in tokenlib.py")


if __name__ == "__main__":
    main()
