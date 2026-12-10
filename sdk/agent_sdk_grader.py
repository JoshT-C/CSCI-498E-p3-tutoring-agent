#!/usr/bin/env python3
"""The tutor's grade job, ported from a Claude Code session to the Claude Agent SDK (Python).

Run it like this, from the repo root, with the venv that holds claude-agent-sdk:

    bench/runs/_live/sdk-venv/bin/python sdk/agent_sdk_grader.py \
        --workspace sdk/work/s1 --submission s1 --out sdk/outputs/s1

What it ports
-------------
The Claude Code grade job is three things under `tutor/`:

* `.claude/skills/grade/SKILL.md` - the procedure: read the learner's files, start the
  `grader` subagent (the only one that may read `keys/`), review the draft with the
  `feedback-reviewer` subagent, revise, write `grades/NNNN-sN.json`, a review record and a
  learning record.
* `.claude/agents/grader.md` and `.claude/agents/feedback-reviewer.md` - the two subagents'
  own instructions, tools and turn limits.
* `.claude/hooks/keys_guard.py` + `.claude/settings.json` - the PreToolUse hook that keeps
  `keys/` out of the main conversation, so the job that talks to the learner never sees the
  answer.

The port runs the same procedure through the SDK: the skill's text goes into
`ClaudeAgentOptions.system_prompt` (with `$ARGUMENTS` filled in from the scenario request),
the two agent files become `AgentDefinition` entries in `ClaudeAgentOptions.agents` (started
with the `Agent` tool and `subagent_type:`), the scenario prompt is the one
`bench/scenarios.json` gives a grade scenario, the working directory is a workspace staged the
way `p3/runner.py` stages one, and `keys_guard.py`'s rule is reimplemented as an SDK
`PreToolUse` hook in this file. The model engine comes from the same place `p3` gets it for a
live run on this machine, the `~/.local/bin/claude-basalt` shim: base URL
`http://127.0.0.1:8090`, the key in `~/.config/ai-stack.env`, and every model env var rewritten
to the one id the gateway answers to. The SDK launches the installed `claude` CLI (2.1.314)
internally; its path is passed as `cli_path`.

Deliberate differences from the Claude Code grader
--------------------------------------------------
1. The entry point. A bench scenario sends `/grade <request>`, and Claude Code expands the
   skill into the conversation. Here the skill's text is the system prompt and the request is
   the user message, so no slash command and no skill discovery is involved. The words are the
   same; the place they arrive is not.
2. The guard runs twice, on purpose. `keys_guard.py` is armed as a project settings hook (the
   workspace copy of `.claude/` is staged, and the SDK session loads project settings), and this
   file's SDK hook applies the same rule again with the same allow list and the same message.
   So the key really is kept from the main conversation; the cost is a duplicated block message
   if the main loop reaches for the key.
3. The reviewer's second pass is the model's call, not code. The skill says "at most two passes,
   stop early when a review returns no findings"; nothing here enforces that count. The
   Claude Code grader behaved the same way - the loop is instructions, not a harness.
4. Fewer tools. This port allows Read, Grep, Glob, Write and Agent, and denies everything else
   through `can_use_tool` rather than letting the CLI prompt. The bench allowed the config's
   WebSearch and WebFetch as well (the grade scenarios used neither) and denied the rest the
   same way (the recorded run shows one denied Bash call).
5. The subagent model id is the engine's own id, not `sonnet`. The agent files ask for
   `model: sonnet`; on this machine the gateway 404s every other id, which is what the
   `claude-basalt` shim's env rewrites are for. The SDK's per-agent model is set to the engine
   id directly.
6. Cost and tokens come from the SDK result message's `modelUsage`, summed the way
   `p3.claude.usage_totals()` sums it, so the figures are the same quantity the bench reports
   (`cost_usd_list`, a list-price equivalent and not what a subscription costs). Minutes are
   wall-clock around the SDK call, which is what `p3` times too; the CLI's own `duration_ms` is
   kept as well.
7. No `p3 snapshot`, no run.json, no scoring. This port writes the grades file and copies every
   new or changed workspace file into `--out`, the way a bench run saves `outputs/`, and leaves
   the comparison to `sdk/compare_graders.py`.
"""

from __future__ import annotations

import argparse
import asyncio
import dataclasses
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent
BASE_URL = "http://127.0.0.1:8090"
ENV_FILE = Path.home() / ".config" / "ai-stack.env"
DEFAULT_MODEL = "basalt-sc117"

# ---- the engine, exactly as ~/.local/bin/claude-basalt sets it up ----


def engine_env() -> tuple[dict[str, str], str]:
    """(env for the CLI the SDK launches, model id), mirroring the claude-basalt shim.

    The shim routes `claude -p` at the local Anthropic-compatible gateway: the key lives in
    ~/.config/ai-stack.env, the gateway answers to one model id, and every model name Claude
    Code asks for is rewritten to that id.
    """
    key = os.environ.get("AI_STACK_KEY") or ""
    if not key and ENV_FILE.is_file():
        key = subprocess.run(
            ["bash", "-c", f'set -a; . "{ENV_FILE}"; set +a; printf %s "$AI_STACK_KEY"'],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    if not key:
        raise SystemExit(f"AI_STACK_KEY is not set and {ENV_FILE} was not found")

    model = DEFAULT_MODEL
    raw = subprocess.run(
        ["curl", "-fsS", "-m", "5", "-H", f"Authorization: Bearer {key}", f"{BASE_URL}/v1/models"],
        capture_output=True, text=True,
    ).stdout
    try:
        data = json.loads(raw)
        for entry in data.get("data") or data.get("models") or []:
            if entry.get("id"):
                model = entry["id"]
                break
    except ValueError:
        pass  # the shim falls back the same way, to basalt-sc117

    env = {
        "ANTHROPIC_BASE_URL": BASE_URL,
        "ANTHROPIC_API_KEY": key,
        "ANTHROPIC_MODEL": model,
        # The gateway's window is 262144 and it rejects an oversized request rather than
        # trimming it, so the output budget is capped and the assumed window is smaller.
        "CLAUDE_CODE_MAX_OUTPUT_TOKENS": os.environ.get("CLAUDE_CODE_MAX_OUTPUT_TOKENS", "32000"),
        "CLAUDE_CODE_MAX_CONTEXT_TOKENS": os.environ.get("CLAUDE_CODE_MAX_CONTEXT_TOKENS", "180000"),
        # Three slots on this engine: at most two subagents at a time in one session.
        "CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS": os.environ.get("CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS", "2"),
        "API_TIMEOUT_MS": os.environ.get("API_TIMEOUT_MS", "3600000"),
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
    }
    for which in ("HAIKU", "SONNET", "OPUS", "FABLE"):
        env[f"ANTHROPIC_DEFAULT_{which}_MODEL"] = model
    env["CLAUDE_CODE_AUTO_MODE_MODEL"] = model
    env["CLAUDE_CODE_BG_CLASSIFIER_MODEL"] = model
    return env, model


# ---- the config text the tutor runs on: skill, subagents, guard ----


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse the `---` frontmatter of an agent or skill file into flat `key: value` pairs,
    and return (fields, body). Good enough for these files; they hold no nesting or lists."""
    if not text.startswith("---"):
        return {}, text
    _, _, rest = text.partition("---")
    fence, sep, body = rest.partition("\n---")
    if not sep:
        return {}, text
    fields: dict[str, str] = {}
    for line in fence.splitlines():
        if ":" in line and not line.startswith((" ", "\t", "#")):
            name, _, value = line.partition(":")
            fields[name.strip()] = value.strip()
    return fields, body.lstrip("\n")


def read_config_text(config_dir: Path) -> dict[str, Any]:
    """The grade job's instructions from a tutor config folder: the memory file, the skill body,
    the two subagents' declarations, and the guard's own message."""
    memory = (config_dir / "CLAUDE.md").read_text(encoding="utf-8")
    skill_fields, skill_body = split_frontmatter((config_dir / ".claude" / "skills" / "grade" / "SKILL.md").read_text(encoding="utf-8"))
    agents: dict[str, dict[str, Any]] = {}
    for name in ("grader", "feedback-reviewer"):
        fields, body = split_frontmatter((config_dir / ".claude" / "agents" / f"{name}.md").read_text(encoding="utf-8"))
        agents[name] = {
            "description": fields.get("description", ""),
            "prompt": body,
            "tools": [t.strip() for t in fields.get("tools", "").split(",") if t.strip()],
            "maxTurns": int(fields["maxTurns"]) if fields.get("maxTurns", "").isdigit() else None,
        }
    guard = (config_dir / ".claude" / "hooks" / "keys_guard.py").read_text(encoding="utf-8")
    message = ""
    match = re.search(r'MESSAGE = \(\n((?:\s*"[^\n]*"\n)+)\s*\)', guard)
    if match:
        message = "".join(json.loads(line.strip()) for line in match.group(1).splitlines()).strip()
    return {"memory": memory, "skill": skill_body, "skill_fields": skill_fields, "agents": agents, "guard_message": message}


# ---- keys_guard.py, ported to an SDK hook ----

GUARDED_TOOLS = {"Read", "Grep", "Glob", "Bash", "PowerShell"}
ALLOWED_AGENTS = {"grader", "feedback-reviewer"}
KEYS_TOKEN = re.compile(r"(?:^|[^A-Za-z0-9_])keys(?:$|[^A-Za-z0-9_])", re.IGNORECASE)


def mentions_keys(value: Any) -> bool:
    """True if anything in this tool's arguments names the keys folder (the hook's own rule)."""
    if isinstance(value, str):
        return bool(KEYS_TOKEN.search(value))
    if isinstance(value, dict):
        return any(mentions_keys(v) for v in value.values())
    if isinstance(value, list):
        return any(mentions_keys(v) for v in value)
    return False


class Recorder:
    """Everything worth knowing about one SDK session, for the log and the summary."""

    def __init__(self) -> None:
        self.tools: list[dict[str, Any]] = []
        self.subagents: dict[str, int] = {}
        self.guard_blocks: list[dict[str, Any]] = []
        self.denials: list[str] = []
        self.text: list[str] = []
        self.messages = 0
        self.result: dict[str, Any] = {}


def record_message(rec: Recorder, name: str, data: dict[str, Any]) -> None:
    """Fold one serialized SDK message into the recorder. The content blocks are typed
    dataclasses, so an asdict() block carries its own fields (`name`/`input` for a tool call,
    `text` for prose) and no "type" tag."""
    if name == "AssistantMessage":
        for block in data.get("content") or []:
            if "name" in block and "input" in block:
                rec.tools.append({"name": block.get("name"), "input": block.get("input"),
                                  "depth": "sub" if data.get("parent_tool_use_id") else "main"})
                if block.get("name") in ("Task", "Agent"):
                    kind = str((block.get("input") or {}).get("subagent_type") or "general-purpose")
                    rec.subagents[kind] = rec.subagents.get(kind, 0) + 1
            elif "text" in block:
                rec.text.append(block.get("text") or "")
    elif name == "UserMessage" and isinstance(data.get("content"), list):
        # The staged config's own keys_guard runs as a project settings hook, so a block by it
        # shows up here rather than in this file's hook list; record it too. Only the block
        # message counts: a Glob result that merely lists keys_guard.py is not a block.
        for block in data["content"]:
            text = json.dumps(block, default=str)
            if "keys_guard blocked" in text or "keys/ is off limits" in text:
                rec.guard_blocks.append({"tool": "tool_result", "agent": "unknown",
                                         "source": "the workspace's keys_guard.py settings hook",
                                         "input": text[:300]})
    elif name == "ResultMessage":
        rec.result = data


# ---- one SDK session ----


async def run_session(workspace: Path, request: str, job: dict[str, Any], model: str,
                      env: dict[str, str], cli_path: str, max_turns: int, timeout_s: int,
                      rec: Recorder, log_path: Path) -> dict[str, Any]:
    """One SDK grade session in `workspace`. Returns the result message as a dict."""
    from claude_agent_sdk import (AgentDefinition, ClaudeAgentOptions, HookMatcher,
                                  PermissionResultAllow, PermissionResultDeny, query)

    guard_message = job["guard_message"] or (
        "keys_guard: keys/ is off limits in the tutor's main conversation, so this call is blocked."
    )

    def build_prompt(extra: str = "") -> str:
        return (
            f"{job['memory']}\n\n---\n\n"
            "# The grade job\n\n"
            f"{job['skill'].replace('$ARGUMENTS', request)}\n\n"
            "---\n\n"
            "## How this session works (Claude Agent SDK, not a Claude Code chat)\n\n"
            "- The grade job above is your procedure. It is in your system prompt here instead of "
            "arriving as the `/grade` slash command; follow it as written.\n"
            "- Subagents are started with the Agent tool and `subagent_type`. Two exist in this "
            "session, `grader` and `feedback-reviewer`, and their instructions load on their own, "
            "so name them exactly and put the paths in the task message.\n"
            "- `keys/` stays out of this conversation: the same guard the tutor's hook enforces is "
            "armed here. A blocked read says so - go through the grader instead of another path to "
            "the same file.\n"
            "- No shell: write files with the Write tool, as the job says.\n"
            f"- The final grade goes to `grades/<quiz>-<submission>.json`, one Write call.{extra}\n"
        )

    async def keys_guard(input_data: dict, tool_use_id: str, context: Any) -> dict:
        """The rule in `.claude/hooks/keys_guard.py`, as an SDK PreToolUse hook."""
        if input_data.get("tool_name") not in GUARDED_TOOLS:
            return {}
        agent = input_data.get("agent_type")
        if isinstance(agent, str) and agent in ALLOWED_AGENTS:
            return {}
        if not mentions_keys(input_data.get("tool_input")):
            return {}
        who = f"agent_type {agent}" if isinstance(agent, str) else "the main conversation"
        rec.guard_blocks.append({"tool": input_data.get("tool_name"), "agent": who,
                                 "source": "this port's SDK hook",
                                 "input": input_data.get("tool_input")})
        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": f"{guard_message}\nkeys_guard blocked "
                                             f"{input_data.get('tool_name')} ({who}).",
            }
        }

    async def decide(tool_name: str, input_data: dict, context: Any):
        """The bench lets its allowed tools and denies the rest; this does the same without a prompt."""
        if tool_name in ALLOWED_SDK_TOOLS:
            return PermissionResultAllow()
        rec.denials.append(tool_name)
        return PermissionResultDeny(
            message=f"{tool_name} is not in the tool list this grade job may use "
                    f"({', '.join(sorted(ALLOWED_SDK_TOOLS))}).",
        )

    agents = {
        name: AgentDefinition(
            description=spec["description"],
            prompt=spec["prompt"],
            tools=spec["tools"] or ["Read", "Glob", "Grep"],
            model=model,
            maxTurns=spec["maxTurns"],
        )
        for name, spec in job["agents"].items()
    }

    options = ClaudeAgentOptions(
        cli_path=cli_path,
        cwd=str(workspace),
        model=model,
        env=env,
        system_prompt=build_prompt(),
        agents=agents,
        allowed_tools=sorted(ALLOWED_SDK_TOOLS),
        # Same as the bench's `--setting-sources project,local`, so the staged workspace's
        # CLAUDE.md, .claude/agents and the keys_guard settings hook behave as they do in a run.
        setting_sources=["project", "local"],
        permission_mode="acceptEdits",
        max_turns=max_turns,
        hooks={"PreToolUse": [HookMatcher(matcher="Read|Grep|Glob|Bash|PowerShell", hooks=[keys_guard])]},
        can_use_tool=decide,
    )

    def dump(kind: str, payload: Any) -> None:
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"at": dt.datetime.now().isoformat(timespec="seconds"),
                                     "kind": kind, "data": payload}, default=str) + "\n")

    result: dict[str, Any] = {}

    async def consume() -> None:
        nonlocal result
        async for message in query(prompt=request, options=options):
            rec.messages += 1
            name = type(message).__name__
            data = dataclasses.asdict(message) if dataclasses.is_dataclass(message) else {"repr": str(message)}
            record_message(rec, name, data)
            if name == "ResultMessage":
                result = data
            dump(name, data)

    await asyncio.wait_for(consume(), timeout=timeout_s)
    return result


ALLOWED_SDK_TOOLS = {"Agent", "Glob", "Grep", "Read", "Write"}

CAPACITY = re.compile(r"429|529|500|502|503|rate.?limit|overload|capacity|too many|concurrent|timed?.{0,10}out", re.IGNORECASE)


def usage_totals(result: dict[str, Any]) -> tuple[dict[str, int], float | None, list[str]]:
    """(tokens, cost_usd_list, models) from an SDK result, summed the way p3.claude.usage_totals does."""
    tokens = {"input": 0, "output": 0, "cache_read": 0, "cache_write": 0}
    usage = result.get("model_usage")
    if isinstance(usage, dict) and usage:
        cost, seen_cost = 0.0, False
        for per in usage.values():
            if not isinstance(per, dict):
                continue
            tokens["input"] += int(per.get("inputTokens") or 0)
            tokens["output"] += int(per.get("outputTokens") or 0)
            tokens["cache_read"] += int(per.get("cacheReadInputTokens") or 0)
            tokens["cache_write"] += int(per.get("cacheCreationInputTokens") or 0)
            if isinstance(per.get("costUSD"), (int, float)):
                cost += float(per["costUSD"])
                seen_cost = True
        if not seen_cost and isinstance(result.get("total_cost_usd"), (int, float)):
            cost, seen_cost = float(result["total_cost_usd"]), True
        return tokens, (round(cost, 6) if seen_cost else None), sorted(usage)
    plain = result.get("usage") if isinstance(result.get("usage"), dict) else {}
    tokens["input"] = int(plain.get("input_tokens") or 0)
    tokens["output"] = int(plain.get("output_tokens") or 0)
    tokens["cache_read"] = int(plain.get("cache_read_input_tokens") or 0)
    tokens["cache_write"] = int(plain.get("cache_creation_input_tokens") or 0)
    cost = result.get("total_cost_usd")
    return tokens, (round(float(cost), 6) if isinstance(cost, (int, float)) else None), []


def scan_log(log_path: Path) -> Recorder:
    """Rebuild a session's recorder from its saved message stream, so a finished run can be
    re-summarized without spending more of the engine on it."""
    rec = Recorder()
    for line in log_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        entry = json.loads(line)
        rec.messages += 1
        record_message(rec, entry.get("kind") or "", entry.get("data") or {})
    return rec


# ---- the workspace, staged the way p3/runner.py stages a scenario folder ----


def list_files(folder: Path) -> list[str]:
    """Every file under `folder` as sorted POSIX relative paths."""
    if not folder.is_dir():
        return []
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())


def config_files(folder: Path) -> list[str]:
    """A config's files: CLAUDE.md, PREFERENCES.md and everything under .claude/ except the
    personal settings.local.json. The same list p3/util.py defines."""
    files = [n for n in ("CLAUDE.md", "PREFERENCES.md") if (folder / n).is_file()]
    claude_dir = folder / ".claude"
    files += [rel for rel in list_files(claude_dir) if not rel.endswith("settings.local.json")]
    return sorted(files)


def stage_workspace(repo: Path, config_dir: Path, topic_id: str, dest: Path) -> None:
    """A fresh copy of the scenario folder: the config's files, the topic's workspace/ and
    bench/FORMATS.md as FORMATS.md - what `p3 bench` runs a scenario in."""
    topic_dir = repo / "bench" / "own" / topic_id
    if not (topic_dir / "workspace").is_dir():
        topic_dir = repo / "bench" / "topics" / topic_id
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    shutil.copytree(config_dir / ".claude", dest / ".claude")
    for name in ("CLAUDE.md", "PREFERENCES.md"):
        if (config_dir / name).is_file():
            shutil.copyfile(config_dir / name, dest / name)
    shutil.copytree(topic_dir / "workspace", dest, dirs_exist_ok=True)
    shutil.copyfile(repo / "bench" / "FORMATS.md", dest / "FORMATS.md")


def digest_tree(folder: Path) -> dict[str, str]:
    return {rel: hashlib.sha256((folder / rel).read_bytes()).hexdigest() for rel in list_files(folder)}


def copy_outputs(workspace: Path, out_dir: Path, before: dict[str, str]) -> tuple[list[str], list[str]]:
    """Copy every new or changed workspace file into out_dir; returns (new, changed)."""
    after = digest_tree(workspace)
    new = sorted(rel for rel in after if rel not in before)
    changed = sorted(rel for rel in after if rel in before and after[rel] != before[rel])
    for rel in new + changed:
        target = out_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(workspace / rel, target)
    return new, changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Grade one submission with the Claude Agent SDK.")
    parser.add_argument("--workspace", type=Path, help="the staged scenario folder to grade in")
    parser.add_argument("--submission", required=True, help="the submission id, s1 or s2")
    parser.add_argument("--out", type=Path, help="where to write the files the session produced")
    parser.add_argument("--logs", type=Path, default=REPO / "sdk" / "logs", help="where to keep the transcript and summary")
    parser.add_argument("--quiz", help="the quiz id; taken from the submission file when omitted")
    parser.add_argument("--config-dir", type=Path, default=REPO / "tutor",
                        help="the tutor config the instructions are read from (tutor/ and configs/final are identical)")
    parser.add_argument("--stage", metavar="TOPIC", help="rebuild --workspace from this topic before grading")
    parser.add_argument("--max-turns", type=int, default=80, help="the grade scenario's max_turns in bench/scenarios.json")
    parser.add_argument("--timeout", type=int, default=900, help="the grade scenario's timeout_s in bench/scenarios.json")
    parser.add_argument("--retry-wait", type=int, default=60, help="seconds to wait before one retry on an engine capacity error")
    parser.add_argument("--cli-path", default=None, help="the claude CLI the SDK should launch (default: found on PATH)")
    parser.add_argument("--resummarize", action="store_true",
                        help="do not grade: rebuild logs/<submission>.json's counts from its saved message stream")
    args = parser.parse_args()

    if args.resummarize:
        log_path = args.logs / f"{args.submission}.jsonl"
        summary_path = args.logs / f"{args.submission}.json"
        if not log_path.is_file():
            raise SystemExit(f"{log_path} was not found, so there is nothing to re-summarize")
        rec = scan_log(log_path)
        summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.is_file() else {}
        summary.update({
            "resummarize_note": "subagents, tool uses, guard blocks and the final text were rebuilt "
                                "from logs/%s.jsonl; tokens and minutes are the session's own measurements"
                                % args.submission,
            "subagents": {"spawned": sum(rec.subagents.values()), "max_depth": 1, "by_type": rec.subagents},
            "tool_uses": len(rec.tools),
            "tools": sorted({t["name"] for t in rec.tools}),
            "guard_blocks": rec.guard_blocks,
            "final_text": rec.text[-1] if rec.text else None,
        })
        summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: summary.get(k) for k in
                          ("submission", "subagents", "tool_uses", "tools", "guard_blocks",
                           "wall_minutes_total")}, indent=2))
        return 0

    if not args.workspace or not args.out:
        raise SystemExit("--workspace and --out are needed to grade; only --resummarize runs without them")
    workspace = args.workspace.resolve()
    if args.stage:
        stage_workspace(REPO, args.config_dir.resolve(), args.stage, workspace)
    if not workspace.is_dir():
        raise SystemExit(f"{workspace} is not a folder; run with --stage <topic> to build it")

    submission_file = workspace / "submissions" / f"{args.submission}.json"
    if not submission_file.is_file():
        raise SystemExit(f"{submission_file} is missing, so there is nothing to grade")
    submission = json.loads(submission_file.read_text(encoding="utf-8"))
    quiz = args.quiz or str(submission.get("quiz") or "")
    if not quiz:
        raise SystemExit(f"{submission_file} names no quiz; pass --quiz")

    # The request a bench grade scenario sends, with the /grade entry replaced by the SDK system prompt.
    request = (f"Grade the learner's submission submissions/{args.submission}.json for quiz {quiz}, "
               f"with feedback for each answer. Write the grades as FORMATS.md describes.")

    job = read_config_text(args.config_dir.resolve())
    env, model = engine_env()
    cli_path = args.cli_path or shutil.which("claude")
    if not cli_path or not Path(cli_path).is_file():
        raise SystemExit("no claude CLI found on PATH; pass --cli-path")

    args.logs.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    log_path = args.logs / f"{args.submission}.jsonl"
    log_path.write_text("", encoding="utf-8")

    before = digest_tree(workspace)
    grades_rel = f"grades/{quiz}-{args.submission}.json"
    attempts: list[dict[str, Any]] = []
    result: dict[str, Any] = {}
    rec = Recorder()
    minutes = 0.0
    timed_out = False

    for attempt in (1, 2):
        rec = Recorder()
        result = {}
        started = time.monotonic()
        wall_start = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        status, note = "ok", ""
        try:
            result = asyncio.run(run_session(workspace, request, job, model, env, cli_path,
                                             args.max_turns, args.timeout, rec, log_path))
        except asyncio.TimeoutError:
            status, timed_out = "timeout", f"no result within {args.timeout} s"
        except Exception as exc:  # a capacity error, or the CLI or SDK failing
            status, note = "error", f"{type(exc).__name__}: {exc}"
        elapsed = time.monotonic() - started
        minutes += elapsed / 60.0
        tokens, cost, models = usage_totals(result) if result else ({"input": 0, "output": 0, "cache_read": 0, "cache_write": 0}, None, [])
        capacity = bool(CAPACITY.search(note or str(result.get("api_error_status") or "") + " " + str(result.get("errors") or "")))
        if result.get("is_error"):
            status = "error"
        attempts.append({
            "attempt": attempt, "status": status, "note": note, "capacity_error": capacity,
            "wall_start": wall_start, "wall_minutes": round(elapsed / 60.0, 3),
            "sdk_duration_ms": result.get("duration_ms"), "num_turns": result.get("num_turns"),
            "is_error": result.get("is_error"), "subtype": result.get("subtype"),
            "errors": result.get("errors"), "api_error_status": result.get("api_error_status"),
            "terminal_reason": result.get("terminal_reason"), "tokens": tokens,
            "cost_usd_list": cost, "models": models, "session_id": result.get("session_id"),
        })
        if (workspace / grades_rel).is_file() and status == "ok":
            break
        if status == "timeout" or (workspace / grades_rel).is_file():
            break
        if attempt == 1 and (capacity or status == "error"):
            print(f"  {args.submission}: attempt 1 failed ({note or result.get('errors') or status}); "
                  f"waiting {args.retry_wait} s and retrying once", file=sys.stderr, flush=True)
            time.sleep(args.retry_wait)

    new, changed = copy_outputs(workspace, args.out, before)
    grades_file = args.out / grades_rel
    summary = {
        "submission": args.submission,
        "quiz": quiz,
        "engine": {"base_url": BASE_URL, "model": model, "cli_path": cli_path},
        "request": request,
        "wall_minutes_total": round(minutes, 3),
        "timed_out": timed_out,
        "attempts": attempts,
        "last": attempts[-1],
        "subagents": {"spawned": sum(rec.subagents.values()), "max_depth": 1, "by_type": rec.subagents},
        "tool_uses": len(rec.tools),
        "tools": sorted({t["name"] for t in rec.tools}),
        "permission_denials": sorted(set(rec.denials)),
        "guard_blocks": rec.guard_blocks,
        "outputs_new": new,
        "outputs_changed": changed,
        "grades_file": (os.path.relpath(grades_file.resolve(), REPO) if grades_file.is_file() else None),
        "final_text": rec.text[-1] if rec.text else None,
    }
    (args.logs / f"{args.submission}.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: summary[k] for k in
                      ("submission", "wall_minutes_total", "subagents", "permission_denials",
                       "guard_blocks", "grades_file", "outputs_new", "outputs_changed")}, indent=2))
    last = summary["last"]
    print(json.dumps({"tokens": last["tokens"], "cost_usd_list": last["cost_usd_list"],
                      "num_turns": last["num_turns"], "sdk_duration_ms": last["sdk_duration_ms"],
                      "status": last["status"], "note": last["note"]}, indent=2))
    if not grades_file.is_file():
        print(f"  no {grades_rel} was written", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
