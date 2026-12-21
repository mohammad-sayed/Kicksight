"""Shared helpers for the token usage scripts: file locations, CSV I/O,
day boundaries, prices and reading Claude Code's local session logs.

Standard library only, so every script runs with a plain `python`.
"""
from __future__ import annotations

import csv
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
ANALYSIS = HERE / "analysis"
REPO_ROOT = HERE.parents[1]

THREADS_CSV = DATA / "threads.csv"
DAILY_CSV = DATA / "daily.csv"
TASKS_CSV = DATA / "tasks.csv"
OPEN_TASKS_CSV = DATA / "open-tasks.csv"  # local working state, git-ignored

COUNTERS = ["input", "output", "cache_read", "cache_write", "cost_usd", "replies"]

THREAD_FIELDS = ["name", "kind", "source", "model", "effort", "first_seen",
                 "last_snapshot", "last_active_date", "context_tokens", *COUNTERS,
                 "untracked_by_day"]
DAILY_FIELDS = ["date", "source", "cost_usd", "task_cost_usd", "untracked_cost_usd",
                "active_threads"]
TASK_FIELDS = ["task_id", "task_type", "title", "thread", "role", "model", "effort",
               "source", "scope", "action", "status", "started", "finished",
               *COUNTERS, "correction_rounds"]
OPEN_TASK_FIELDS = ["task_id", "task_type", "title", "thread", "session", "role",
                    "model", "effort", "source", "action", "started", *COUNTERS]

# USD per million tokens, Anthropic first-party list prices (checked 2026-12-15).
# Cloud threads report their own cost; these prices are only needed for local
# Claude Code logs, which record tokens but not cost. Cache writes: 5-minute
# writes cost 1.25x input, 1-hour writes 2x input.
PRICES = {
    "claude-fable-5-2": {"input": 8.00, "output": 40.00, "cache_read": 0.20},
    "claude-opus-5-5": {"input": 4.00, "output": 20.00, "cache_read": 0.20},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00, "cache_read": 0.10},
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50, "cache_read": 0.01},
}


# ---------- actions ----------

def actions() -> list[dict]:
    """Actions from actions.md in order: id, name, start date and checks {name: limit}."""
    path = HERE / "actions.md"
    if not path.exists():
        return []
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    out = []
    for block in re.split(r"^(?=## A\d+)", text, flags=re.M)[1:]:
        head = re.match(r"## (A\d+)\b[ ·:-]*(.*)", block)
        start = re.search(r"\*\*From:\*\*\s*(\d{4}-\d{2}-\d{2})", block)
        checks_line = re.search(r"^\*\*Checks:\*\*(.*)$", block, re.M)
        checks = dict(re.findall(r"`(\w+)\s*<=\s*([\d.]+)`", checks_line.group(1))) if checks_line else {}
        out.append({"id": head.group(1), "name": head.group(2).strip(),
                    "from": start.group(1) if start else "",
                    "checks": {k: float(v) for k, v in checks.items()}})
    return out


def current_action() -> dict:
    found = actions()
    return found[-1] if found else {"id": "A0", "name": "Baseline", "from": "", "checks": {}}


# ---------- dates ----------

def _last_sunday(year: int, month: int) -> datetime:
    day = datetime(year, month + 1, 1, tzinfo=timezone.utc) - timedelta(days=1)
    return day - timedelta(days=(day.weekday() + 1) % 7)


def berlin_date(moment: datetime) -> str:
    """Calendar date in Europe/Berlin (CET/CEST), without needing tzdata on Windows."""
    moment = moment.astimezone(timezone.utc)
    dst_start = _last_sunday(moment.year, 3).replace(hour=1)
    dst_end = _last_sunday(moment.year, 10).replace(hour=1)
    offset = 2 if dst_start <= moment < dst_end else 1
    return (moment + timedelta(hours=offset)).date().isoformat()


def parse_time(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


# ---------- CSV ----------

def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fields})


def num(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def fmt_counter(name: str, value: float) -> str:
    return f"{value:.4f}" if name == "cost_usd" else str(int(round(value)))


def diff(end: dict, start: dict) -> dict:
    return {k: fmt_counter(k, num(end.get(k)) - num(start.get(k))) for k in COUNTERS}


# ---------- prices ----------

def price_for(model: str) -> dict | None:
    for key, price in PRICES.items():
        if model.startswith(key):
            return price
    return None


def cost_of(model: str, usage: dict) -> float | None:
    price = price_for(model)
    if price is None:
        return None
    cache = usage.get("cache_creation") or {}
    write_5m = cache.get("ephemeral_5m_input_tokens")
    write_1h = cache.get("ephemeral_1h_input_tokens")
    if write_5m is None and write_1h is None:  # older logs: assume 5-minute writes
        write_5m, write_1h = usage.get("cache_creation_input_tokens", 0), 0
    m = 1_000_000
    return (usage.get("input_tokens", 0) * price["input"] / m
            + usage.get("output_tokens", 0) * price["output"] / m
            + usage.get("cache_read_input_tokens", 0) * price["cache_read"] / m
            + (write_5m or 0) * price["input"] * 1.25 / m
            + (write_1h or 0) * price["input"] * 2.0 / m)


# ---------- Claude Code (CLI) local logs ----------

def cli_log_dir() -> Path | None:
    """Folder where Claude Code keeps this project's session logs."""
    base = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "projects"
    if not base.exists():
        return None
    expected = base / re.sub(r"[^A-Za-z0-9]", "-", str(REPO_ROOT))
    if expected.exists():
        return expected
    matches = [p for p in base.iterdir() if p.is_dir() and p.name.endswith("-" + REPO_ROOT.name)]
    return matches[0] if len(matches) == 1 else None


def _is_prompt(entry: dict, message: dict) -> bool:
    """A message the person typed (not a tool result or an injected note)."""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return False
    content = message.get("content")
    if isinstance(content, str):
        return True
    return isinstance(content, list) and any(
        isinstance(b, dict) and b.get("type") == "text" for b in content)


def read_cli_usage() -> list[dict]:
    """Records from this project's CLI sessions (subagents included): one per
    model request (with its tokens and cost) and one per prompt the person typed.

    Claude Code can write the same reply more than once while it streams,
    so replies are de-duplicated by message id and request id.
    """
    folder = cli_log_dir()
    if folder is None:
        return []
    seen, records = set(), []
    for path in sorted(folder.rglob("*.jsonl")):
        with path.open(encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue
                message = entry.get("message") or {}
                if _is_prompt(entry, message):
                    records.append({"session": entry.get("sessionId") or path.stem,
                                    "time": parse_time(entry["timestamp"]), "prompt": True})
                    continue
                usage = message.get("usage")
                model = message.get("model", "")
                if entry.get("type") != "assistant" or not usage or model.startswith("<"):
                    continue
                key = (message.get("id"), entry.get("requestId"))
                if key in seen:
                    continue
                seen.add(key)
                cost = cost_of(model, usage)
                records.append({
                    "session": entry.get("sessionId") or path.stem,
                    "time": parse_time(entry["timestamp"]),
                    "model": model,
                    "input": usage.get("input_tokens", 0),
                    "output": usage.get("output_tokens", 0),
                    "cache_read": usage.get("cache_read_input_tokens", 0),
                    "cache_write": usage.get("cache_creation_input_tokens", 0),
                    "cost_usd": cost if cost is not None else 0.0,
                    "priced": cost is not None,
                    "prompt": False,
                })
    return records


def cli_session_totals(session: str, until: datetime | None = None) -> dict:
    totals = {k: 0.0 for k in COUNTERS}
    for r in read_cli_usage():
        if r["session"] != session or (until is not None and r["time"] > until):
            continue
        if r["prompt"]:
            totals["replies"] += 1  # one exchange per prompt, like a thread reply
        else:
            for k in ("input", "output", "cache_read", "cache_write", "cost_usd"):
                totals[k] += r[k]
    return {k: fmt_counter(k, v) for k, v in totals.items()}


def cli_label(session: str) -> str:
    """Public name for a local session: a short, meaningless prefix of its random id."""
    return f"CLI {session[:8]}"


def task_threads_on(date: str, source: str) -> set[str]:
    """Threads that had a task open, or finished one, on the given date."""
    names = {r["thread"] for r in read_rows(OPEN_TASKS_CSV)
             if r["source"] == source and r["started"] <= date}
    names |= {r["thread"] for r in read_rows(TASKS_CSV)
              if r["source"] == source and r["scope"] == "task"
              and r["started"] <= date and r["finished"] == date}
    return names


def latest_cli_session() -> str | None:
    folder = cli_log_dir()
    if folder is None:
        return None
    logs = sorted(folder.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    return logs[-1].stem if logs else None
