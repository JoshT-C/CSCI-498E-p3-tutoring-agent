#!/usr/bin/env python3
"""Keep keys/ away from the tutor's main conversation.

A PreToolUse hook: Claude Code writes the tool call to our stdin as JSON, and we
either let it go ahead (exit 0) or block it (exit 2, with the reason on stderr so
the model reads it and does something else).

The rule, and why each agent is on the list:

  main conversation   no agent_type in the input   blocked from keys/
                      it is /teach, /tutor, /quiz or /grade talking to the
                      learner, and a tutor that can read the answer key can
                      hand out the answer.
  grader              allowed. It grades a submission against the key, which
                      is the one job in this tutor that cannot be done without
                      reading keys/NNNN.json.
  feedback-reviewer   allowed. It checks a graded draft's verdicts and feedback
                      against the key, so it needs the key and nothing else.

No other subagent is allowed, and no agent at all is allowed to write: this hook
matches Read, Grep, Glob, Bash and PowerShell, so the quiz skill can still write
a key once with its file-writing tool.

Gaps I know about and accepted: a shell command that builds the path out of
pieces so the word keys never appears in it, and a recursive search with no path
argument, which reaches keys/ anyway. The block is a fence against a tutor that
reaches for the key, not a lock. Over-blocking is the safe direction, so any
string in the call that mentions the keys folder counts.
"""

import json
import re
import sys

ALLOWED_AGENTS = {"grader", "feedback-reviewer"}

# The settings entry's matcher already limits us to these five tools; checking it
# here as well means the script decides the same way whether or not the matcher
# did, and a call to Write, Edit or anything else is simply not ours to judge.
GUARDED_TOOLS = {"Read", "Grep", "Glob", "Bash", "PowerShell"}

# `keys` as its own path element or word: keys/, keys\, ./keys, "keys", cd keys;
# also matches the word inside a shell command such as `cat keys/*.json`.
KEYS_TOKEN = re.compile(r"(?:^|[^A-Za-z0-9_])keys(?:$|[^A-Za-z0-9_])", re.IGNORECASE)

MESSAGE = (
    "keys_guard: keys/ is off limits in the tutor's main conversation, so this "
    "call is blocked. The answer key is kept from the job that talks to the "
    "learner, because a tutor that can read it can hand out the answer. What to "
    "do instead: work from quizzes/NNNN.json and what is already in drafts/, and "
    "for the key itself start the grader subagent with subagent_type: grader and "
    "ask it to read keys/NNNN.json and report what you need; the "
    "feedback-reviewer may read it too. Write the final key once with your "
    "file-writing tool, which is not blocked."
)


def mentions_keys(value):
    """True if anything in this tool's arguments names the keys folder."""
    if isinstance(value, str):
        return bool(KEYS_TOKEN.search(value))
    if isinstance(value, dict):
        return any(mentions_keys(v) for v in value.values())
    if isinstance(value, list):
        return any(mentions_keys(v) for v in value)
    return False


def main():
    raw = sys.stdin.read()
    try:
        call = json.loads(raw)
    except ValueError:
        # Unreadable input says nothing about the call, and the hook entry sets
        # onFailure: block, so crashing would block every tool in every session.
        # Decide on purpose: let it through and say why on stderr.
        sys.stderr.write("keys_guard: could not read the hook input; allowing.\n")
        return 0
    if not isinstance(call, dict):
        sys.stderr.write("keys_guard: hook input was not an object; allowing.\n")
        return 0

    if call.get("tool_name") not in GUARDED_TOOLS:
        return 0

    agent = call.get("agent_type")
    if isinstance(agent, str) and agent in ALLOWED_AGENTS:
        return 0
    if not mentions_keys(call.get("tool_input")):
        return 0

    tool = call.get("tool_name", "the tool")
    sys.stderr.write(MESSAGE + "\n")
    sys.stderr.write("keys_guard blocked %s%s.\n" % (
        tool, " (agent_type %s)" % agent if isinstance(agent, str) else " in the main conversation"))
    return 2


if __name__ == "__main__":
    sys.exit(main())
