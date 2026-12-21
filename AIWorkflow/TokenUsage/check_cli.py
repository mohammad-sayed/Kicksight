"""Claude Code hook (UserPromptSubmit): warn when this session's context is over
the current action's `context_tokens` limit.

Claude Code passes the session details as JSON on stdin. Text printed here is
added to the conversation, so the agent sees the warning and passes it on.
It never blocks the prompt.
"""
from __future__ import annotations

import json
import sys

import tokenlib as t


def last_context(transcript: str) -> int:
    """Tokens sent with the latest model call: the size of the conversation now."""
    size = 0
    with open(transcript, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            usage = (entry.get("message") or {}).get("usage")
            if entry.get("type") == "assistant" and usage and not entry.get("isSidechain"):
                size = (usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0)
                        + usage.get("cache_creation_input_tokens", 0))
    return size


def main() -> None:
    try:
        hook = json.load(sys.stdin)
        action = t.current_action()
        limit = action["checks"].get("context_tokens")
        if not limit or not hook.get("transcript_path"):
            return
        size = last_context(hook["transcript_path"])
        if size > limit:
            print(f"Token usage check ({action['id']} · {action['name']}): this session carries "
                  f"{size / 1000:.0f}k tokens of context, over the {limit / 1000:.0f}k limit. "
                  "Stop here: finish or pause the current step, write a short handoff note, "
                  "and ask the user to continue in a fresh session.")
    except Exception:  # a broken check must never get in the way of the prompt
        return


if __name__ == "__main__":
    main()
