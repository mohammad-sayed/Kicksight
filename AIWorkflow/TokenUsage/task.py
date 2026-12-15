"""Record the start and finish of a task, so its token cost can be measured.

Cloud thread (the agent passes its own usage totals, from its session record):
    python task.py start  --source cloud --thread "Build the Android design system" \
        --type ds-component --title "Info row" --usage '{"input_tokens": 1, ...}' --replies 12
    python task.py finish --source cloud --thread "Build the Android design system" \
        --corrections 1 --usage '{...}' --replies 19

Claude Code on this PC (usage is read from the local session log):
    python task.py start  --source cli --type spec --title "Slice 1 specify"
    python task.py finish --source cli --corrections 0

Other commands: `abandon` (same arguments as finish, without --corrections) and `list`.
"""
from __future__ import annotations

import argparse
import json
import sys

import tokenlib as t

USAGE_KEYS = {  # session record name -> our column
    "input_tokens": "input", "output_tokens": "output",
    "cache_read_tokens": "cache_read", "cache_write_tokens": "cache_write",
    "cost_usd": "cost_usd",
}


def cloud_counters(args) -> dict:
    if not args.usage:
        sys.exit("--usage is required for --source cloud")
    usage = json.loads(args.usage)
    counters = {col: t.fmt_counter(col, t.num(usage.get(key, usage.get(col))))
                for key, col in USAGE_KEYS.items()}
    counters["replies"] = str(args.replies or 0)
    return counters


def snapshot(args) -> tuple[str, str, dict]:
    """(thread label, session key, counters) for the calling agent."""
    if args.source == "cloud":
        if not args.thread:
            sys.exit("--thread is required for --source cloud")
        return args.thread, args.thread, cloud_counters(args)
    session = args.session or t.latest_cli_session()
    if session is None:
        sys.exit("No Claude Code session log found for this project")
    return t.cli_label(session), session, t.cli_session_totals(session)


def cli_model(session: str) -> str:
    models = [r["model"] for r in t.read_cli_usage() if r["session"] == session and not r["prompt"]]
    return max(set(models), key=models.count) if models else ""


def start(args) -> None:
    open_rows = t.read_rows(t.OPEN_TASKS_CSV)
    label, session, counters = snapshot(args)
    today = t.berlin_date(t.now_utc())
    stamp = today.replace("-", "")
    used = [r["task_id"] for r in open_rows + t.read_rows(t.TASKS_CSV) if r["task_id"].startswith(f"T-{stamp}")]
    task_id = f"T-{stamp}-{len(used) + 1:02d}"
    open_rows.append({
        "task_id": task_id, "task_type": args.type, "title": args.title, "thread": label,
        "session": session, "role": args.role, "source": args.source,
        "model": args.model or (cli_model(session) if args.source == "cli" else ""),
        "effort": args.effort, "action": args.action or t.current_action()["id"],
        "started": today, **counters,
    })
    t.write_rows(t.OPEN_TASKS_CSV, t.OPEN_TASK_FIELDS, open_rows)
    print(f"Started {task_id} ({args.type}: {args.title})")


def find_open(args, open_rows: list[dict], session: str) -> dict:
    if args.task_id:
        matches = [r for r in open_rows if r["task_id"] == args.task_id]
    else:
        matches = [r for r in open_rows if r["session"] == session]
    if len(matches) != 1:
        sys.exit(f"Expected one open task, found {len(matches)}; pass --task-id")
    return matches[0]


def close(args, status: str) -> None:
    open_rows = t.read_rows(t.OPEN_TASKS_CSV)
    _, session, end = snapshot(args)
    task = find_open(args, open_rows, session)
    row = {k: task.get(k, "") for k in t.TASK_FIELDS}
    row.update(t.diff(end, task))
    row.update(scope="task", status=status, finished=t.berlin_date(t.now_utc()),
               correction_rounds=str(args.corrections) if status == "done" else "")
    tasks = t.read_rows(t.TASKS_CSV)
    tasks.append(row)
    t.write_rows(t.TASKS_CSV, t.TASK_FIELDS, tasks)
    t.write_rows(t.OPEN_TASKS_CSV, t.OPEN_TASK_FIELDS, [r for r in open_rows if r is not task])
    print(f"{task['task_id']} {status}: ${float(row['cost_usd']):.2f} over {row['replies']} replies")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("start", "finish", "abandon"):
        p = sub.add_parser(name)
        p.add_argument("--source", choices=["cloud", "cli"], required=True)
        p.add_argument("--thread", help="cloud thread title")
        p.add_argument("--session", help="CLI session id (default: the most recent)")
        p.add_argument("--usage", help="cloud: JSON usage totals from the session record")
        p.add_argument("--replies", type=int, help="cloud: replies so far in the thread")
        p.add_argument("--task-id")
        if name == "start":
            p.add_argument("--type", required=True, help="task type from README.md")
            p.add_argument("--title", required=True)
            p.add_argument("--role", default="general")
            p.add_argument("--action", help="action id from actions.md (default: latest)")
            p.add_argument("--model", default="")
            p.add_argument("--effort", default="")
        if name == "finish":
            p.add_argument("--corrections", type=int, required=True)
    sub.add_parser("list")
    args = parser.parse_args()

    if args.command == "start":
        start(args)
    elif args.command == "finish":
        close(args, "done")
    elif args.command == "abandon":
        close(args, "abandoned")
    else:
        for r in t.read_rows(t.OPEN_TASKS_CSV):
            print(f"{r['task_id']}  {r['started']}  {r['task_type']:<16} {r['title']}  ({r['thread']})")


if __name__ == "__main__":
    main()
