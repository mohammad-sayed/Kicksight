"""Analyze token spend and write analysis/<date>.md.

    python analyzer.py                 # write today's analysis
    python analyzer.py --stdout        # print it instead
    python analyzer.py --check-spike   # exit code 1 if the latest day is a spike
    python analyzer.py --check-actions # exit code 1 if the current action's checks fail today

All numbers come from the CSVs in data/. The "Candidate actions" are fixed
rules applied to those numbers; any judgment beyond them is added by hand
(or by the scheduled Claude run) under "Judgment", and labelled as such.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from statistics import median

import tokenlib as t

SPIKE_FACTOR = 2.0       # a day costs more than 2x the median of the 7 active days before it
LONG_THREAD_FACTOR = 2.0  # cost per reply above 2x the median across threads
MIN_SAMPLE = 3            # tasks per group before calling a difference a result


def money(v: float) -> str:
    return f"${v:,.2f}"


def pct(new: float, old: float) -> str:
    return "n/a" if old == 0 else f"{(new - old) / old:+.0%}"


def action_names() -> dict[str, str]:
    return {a["id"]: a["name"] for a in t.actions()}


def daily_totals() -> list[dict]:
    days: dict[str, dict] = defaultdict(lambda: {"cloud": 0.0, "cli": 0.0, "task": 0.0})
    for r in t.read_rows(t.DAILY_CSV):
        d = days[r["date"]]
        d[r["source"]] += t.num(r["cost_usd"])
        d["task"] += t.num(r["task_cost_usd"])
    out = []
    for date in sorted(days):
        d = days[date]
        total = d["cloud"] + d["cli"]
        out.append({"date": date, "cloud": d["cloud"], "cli": d["cli"], "total": total,
                    "untracked": total - d["task"]})
    for i, day in enumerate(out):
        before = [x["total"] for x in out[max(0, i - 7):i] if x["total"] > 0]
        day["spike"] = len(before) >= 3 and day["total"] > SPIKE_FACTOR * median(before)
    return out


def per_reply(row: dict) -> float:
    replies = t.num(row["replies"])
    return t.num(row["cost_usd"]) / replies if replies else 0.0


def cost_parts(row: dict) -> dict[str, float]:
    """Estimated cost of each token kind. Cache writes are priced as 1-hour
    writes (2x input), which is what the cloud sessions use."""
    price = t.price_for(row.get("model", "")) or t.PRICES["claude-opus-5-5"]
    return {"cache_read": t.num(row["cache_read"]) * price["cache_read"] / 1e6,
            "cache_write": t.num(row["cache_write"]) * price["input"] * 2 / 1e6,
            "output": t.num(row["output"]) * price["output"] / 1e6,
            "input": t.num(row["input"]) * price["input"] / 1e6}


def section_totals(threads: list[dict], days: list[dict]) -> list[str]:
    groups = defaultdict(float)
    for r in threads:
        groups["Coordinator (project chat)" if r["kind"] == "coordinator" else "Threads"] += t.num(r["cost_usd"])
    groups["Claude Code on this PC"] = sum(d["cli"] for d in days)
    total = sum(groups.values()) or 1.0
    lines = ["## Totals to date", "", "| Where | Cost | Share |", "|---|---:|---:|"]
    lines += [f"| {k} | {money(v)} | {v / total:.0%} |" for k, v in groups.items()]
    lines.append(f"| **All** | **{money(total)}** | |")
    parts = defaultdict(float)
    for r in threads:
        for k, v in cost_parts(r).items():
            parts[k] += v
    est = sum(parts.values()) or 1.0
    lines += ["", "Where cloud cost goes (estimated from token counts and list prices):", "",
              "| Token kind | Share | What it is |", "|---|---:|---|",
              f"| Cache reads | {parts['cache_read'] / est:.0%} | the conversation so far, re-read on every model call |",
              f"| Cache writes | {parts['cache_write'] / est:.0%} | new content (files, images, tool results) and "
              "context re-cached after a pause of over an hour |",
              f"| Output | {parts['output'] / est:.0%} | what the model writes, including thinking |",
              f"| Uncached input | {parts['input'] / est:.0%} | |", ""]
    return lines


def section_days(days: list[dict]) -> list[str]:
    if not days:
        return ["## Daily spend", "", "No daily rows yet: the first daily run adds them.", ""]
    lines = ["## Daily spend (last 14 active days)", "",
             "| Date | Cloud | CLI | Total | Not in a task | |", "|---|---:|---:|---:|---:|---|"]
    for d in days[-14:]:
        share = d["untracked"] / d["total"] if d["total"] else 0
        flag = "spike" if d["spike"] else ""
        lines.append(f"| {d['date']} | {money(d['cloud'])} | {money(d['cli'])} | {money(d['total'])} "
                     f"| {share:.0%} | {flag} |")
    return lines + [""]


def section_tasks(tasks: list[dict], names: dict[str, str]) -> list[str]:
    done = [r for r in tasks if r["scope"] == "task" and r["status"] == "done"]
    lines = ["## Same task, before and after an action", ""]
    if not done:
        lines += ["No finished tasks yet. Each task type needs finished tasks under two different "
                  "actions before a comparison means anything.", ""]
    by_type = defaultdict(lambda: defaultdict(list))
    for r in done:
        by_type[r["task_type"]][r["action"]].append(r)
    for task_type, groups in sorted(by_type.items()):
        lines += [f"### {task_type}", "",
                  "| Action | Tasks | Median cost | Median cost per reply | Median corrections |",
                  "|---|---:|---:|---:|---:|"]
        stats = {}
        for action in sorted(groups, key=lambda a: int(a[1:]) if a[1:].isdigit() else 0):
            rows = groups[action]
            stats[action] = (len(rows), median(t.num(r["cost_usd"]) for r in rows),
                             median(per_reply(r) for r in rows),
                             median(t.num(r["correction_rounds"]) for r in rows))
            n, cost, reply, corr = stats[action]
            label = f"{action} {names.get(action, '')}".strip()
            lines.append(f"| {label} | {n} | {money(cost)} | {money(reply)} | {corr:g} |")
        ordered = list(stats)
        for prev, cur in zip(ordered, ordered[1:]):
            (n0, c0, _, k0), (n1, c1, _, k1) = stats[prev], stats[cur]
            verdict = "result" if min(n0, n1) >= MIN_SAMPLE else f"early signal, fewer than {MIN_SAMPLE} tasks"
            lines.append(f"\n{prev} → {cur}: cost {money(c0)} → {money(c1)} ({pct(c1, c0)}), "
                         f"corrections {k0:g} → {k1:g} ({verdict}).")
        lines.append("")
    return lines


def section_baseline(tasks: list[dict]) -> list[str]:
    rows = [r for r in tasks if r["scope"] == "thread"]
    if not rows:
        return []
    lines = ["## Baseline: whole threads before task logging", "",
             "Recorded once, from each thread's running total. A thread often covered several tasks, "
             "so these are not per-task numbers.", "",
             "| Thread | Type | Effort | Replies | Cost | Cost per reply |", "|---|---|---|---:|---:|---:|"]
    for r in sorted(rows, key=lambda r: -t.num(r["cost_usd"])):
        lines.append(f"| {r['title']} | {r['task_type']} | {r['effort']} | {r['replies']} "
                     f"| {money(t.num(r['cost_usd']))} | {money(per_reply(r))} |")
    return lines + [""]


def check_action(date: str) -> tuple[dict, list[str]]:
    """Test the current action's checks for one day. Returns (action, failures)."""
    action = t.current_action()
    checks, since = action["checks"], action["from"]
    tasks = [r for r in t.read_rows(t.TASKS_CSV) if r["scope"] == "task"] + t.read_rows(t.OPEN_TASKS_CSV)
    failures = []
    if "tasks_per_thread" in checks:
        limit = checks["tasks_per_thread"]
        per_thread = defaultdict(list)
        for r in tasks:
            if r["started"] >= since:
                per_thread[r["thread"]].append(r)
        for thread, rows in per_thread.items():
            if len(rows) > limit and any(r["started"] == date for r in rows):
                failures.append(f"`tasks_per_thread`: {thread} now has {len(rows)} tasks (limit {limit:g}).")
    if "context_tokens" in checks:
        limit = checks["context_tokens"]
        for r in t.read_rows(t.THREADS_CSV):
            if r["kind"] == "thread" and r["last_active_date"] == date and t.num(r["context_tokens"]) > limit:
                failures.append(f"`context_tokens`: {r['name']} carries {t.num(r['context_tokens']) / 1000:.0f}k "
                                f"tokens of context (limit {limit / 1000:.0f}k).")
    if "task_days" in checks:
        limit = checks["task_days"]
        for r in tasks:
            if r.get("finished") == date and r["started"] >= since:
                days = (t.datetime.fromisoformat(date) - t.datetime.fromisoformat(r["started"])).days + 1
                if days > limit:
                    failures.append(f"`task_days`: {r['title']} took {days} days (limit {limit:g}).")
    if "reply_cost" in checks:
        limit = checks["reply_cost"]
        for r in tasks:
            if r.get("finished") == date and r["action"] == action["id"] and per_reply(r) > limit:
                failures.append(f"`reply_cost`: {r['title']} cost {money(per_reply(r))} per reply "
                                f"(limit {money(limit)}).")
    if "component_cost" in checks:
        limit = checks["component_cost"]
        for r in tasks:
            if (r.get("finished") == date and r["action"] == action["id"]
                    and r["task_type"] == "ds-component" and t.num(r["cost_usd"]) > limit):
                failures.append(f"`component_cost`: {r['title']} cost {money(t.num(r['cost_usd']))} "
                                f"(limit {money(limit)} per component).")
    if "untracked_share" in checks:
        limit = checks["untracked_share"]
        day = next((d for d in daily_totals() if d["date"] == date), None)
        if day and day["total"] >= 0.5 and day["untracked"] / day["total"] > limit:
            failures.append(f"`untracked_share`: {day['untracked'] / day['total']:.0%} of {money(day['total'])} "
                            f"was outside any task (limit {limit:.0%}).")
    return action, failures


def section_checks(date: str) -> list[str]:
    action, failures = check_action(date)
    lines = ["## Action checks", "", f"Current action: {action['id']} · {action['name']}.", ""]
    if not action["checks"]:
        return lines + ["This action has no checks.", ""]
    names = ", ".join(f"`{k}`" for k in action["checks"])
    lines += [f"- {f}" for f in failures] or [f"All checks passed on {date} ({names})."]
    return lines + [""]


def section_candidates(threads: list[dict], tasks: list[dict], days: list[dict]) -> list[str]:
    found = []
    convo = [r for r in threads if t.num(r["replies"]) > 0]
    if convo:
        mid = median(per_reply(r) for r in convo)
        long = [r for r in convo if per_reply(r) > LONG_THREAD_FACTOR * mid]
        if long:
            names = ", ".join(f"{r['name']} ({money(per_reply(r))}/reply)" for r in long)
            found.append(f"**Split long threads.** Median cost per reply is {money(mid)}; these are above "
                         f"{LONG_THREAD_FACTOR:g}x that: {names}. Start a fresh thread per task and hand over "
                         "through a short file or memory note instead of the whole conversation.")
        high = [r for r in convo if r.get("effort") in ("high", "xhigh", "max")]
        normal = [r for r in convo if r.get("effort") in ("low", "medium")]
        if high and normal:
            h, n = median(per_reply(r) for r in high), median(per_reply(r) for r in normal)
            found.append(f"**Keep higher effort for hard steps only.** Threads at high effort or above cost "
                         f"{money(h)} per reply against {money(n)} at medium or below. Thread length differs "
                         "too, so this is not a controlled comparison.")
    coord = sum(t.num(r["cost_usd"]) for r in threads if r["kind"] == "coordinator")
    cloud = sum(t.num(r["cost_usd"]) for r in threads)
    if cloud and coord / cloud > 0.15:
        found.append(f"**Keep project-chat conversations short.** The coordinator is {coord / cloud:.0%} of "
                     "cloud cost; long discussions there are better moved into a thread.")
    recent = days[-7:]
    total = sum(d["total"] for d in recent)
    if total and sum(d["untracked"] for d in recent) / total > 0.3:
        found.append("**Log more work as tasks.** Over 30% of the last 7 days' spend is not inside a task, "
                      "so the before/after comparison misses it.")
    done = [r for r in tasks if r["scope"] == "task" and r["status"] == "done"]
    by_type = defaultdict(list)
    for r in done:
        by_type[r["task_type"]].append(t.num(r["correction_rounds"]))
    for task_type, rounds in by_type.items():
        if len(rounds) >= MIN_SAMPLE and median(rounds) >= 3:
            found.append(f"**Agree the brief before starting `{task_type}` tasks.** They need a median of "
                         f"{median(rounds):g} correction rounds, and every round re-reads the thread.")
    lines = ["## Candidate actions (rule-based)", ""]
    lines += [f"{i}. {text}" for i, text in enumerate(found, 1)] or ["No rule fired."]
    return lines + [""]


def build(date: str) -> str:
    threads, tasks = t.read_rows(t.THREADS_CSV), t.read_rows(t.TASKS_CSV)
    days = daily_totals()
    parts = [f"# Token usage analysis · {date}", "",
             "Generated by `analyzer.py` from `data/`. Costs are API-equivalent estimates at list prices; "
             "on a Claude subscription they count against usage limits rather than a bill.", ""]
    parts += section_totals(threads, days) + section_checks(date) + section_days(days)
    parts += section_tasks(tasks, action_names()) + section_baseline(tasks)
    parts += section_candidates(threads, tasks, days)
    parts += ["## Judgment", "", "_Not generated. Added by hand or by the scheduled run, labelled as opinion._", ""]
    return "\n".join(parts)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--date", default=t.berlin_date(t.now_utc()))
    parser.add_argument("--stdout", action="store_true")
    parser.add_argument("--check-spike", action="store_true")
    parser.add_argument("--check-actions", action="store_true",
                        help="exit code 1 and one line per failure if the current action's checks fail")
    args = parser.parse_args()
    if args.check_actions:
        action, failures = check_action(args.date)
        print("\n".join(failures) if failures else f"{action['id']}: all checks passed")
        sys.exit(1 if failures else 0)
    if args.check_spike:
        days = daily_totals()
        spike = bool(days) and days[-1]["spike"]
        print("spike" if spike else "normal")
        sys.exit(1 if spike else 0)
    report = build(args.date)
    if args.stdout:
        print(report)
        return
    out = t.ANALYSIS / f"{args.date}.md"
    out.parent.mkdir(exist_ok=True)
    marker = "## Judgment"
    old = out.read_text(encoding="utf-8") if out.exists() else ""
    if marker in old:  # re-running on the same day keeps a judgment already written
        report = report[:report.index(marker)] + marker + old.split(marker, 1)[1]
    out.write_text(report, encoding="utf-8")
    print(f"Wrote {out.relative_to(t.REPO_ROOT)}")


if __name__ == "__main__":
    main()
