# `sdk/` - the grade job ported to the Claude Agent SDK

The project's stretch goal `agent-sdk-grader`: take the tutor's grading job, which runs as a
Claude Code session in the bench (`/grade` skill plus its `grader` and `feedback-reviewer`
subagents), and run the same job through the [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk)
for Python instead of through `claude -p`, then compare what the two produce on the same
submissions.

Everything in this folder is committed, and nothing under `tutor/`, `bench/` (except the run
folders the bench already owns) or `p3/` was touched: the only new files in the repo are in `sdk/`.

## Files

| Path | What it is |
|---|---|
| [`agent_sdk_grader.py`](<sdk/agent_sdk_grader.py>) | the ported grader: one SDK session that grades one submission |
| [`compare_graders.py`](<sdk/compare_graders.py>) | scores the SDK's grades file and the Claude Code grader's, on the same ground truth, and writes the summary |
| [`comparison.json`](<sdk/comparison.json>) | the machine-readable comparison: aggregates, tokens, minutes, item tables, per-item disagreements |
| `work/s1/`, `work/s2/` | the scenario folders the runs worked in, scratch and not committed: `--stage french-horn-technique` rebuilds them, and staging was checked against `p3`'s own staging path, the same 32 files with identical SHA-256s |
| [`outputs/s1/grades/0001-s1.json`](<sdk/outputs/s1/grades/0001-s1.json>), [`outputs/s2/grades/0001-s2.json`](<sdk/outputs/s2/grades/0001-s2.json>) | the grades the SDK grader wrote, plus every other file its session created |
| [`logs/s1.jsonl.gz`](<sdk/logs/s1.jsonl.gz>), [`logs/s1.json`](<sdk/logs/s1.json>) | the full SDK message stream of each session, gzipped as `bench/runs/` gzips its traces, and its summary (tokens, minutes, turns, subagents, guard blocks, permission denials) |
| [`logs/run_s1_stdout.txt`](<sdk/logs/run_s1_stdout.txt>), [`logs/run_s2_stdout.txt`](<sdk/logs/run_s2_stdout.txt>) | what each run printed, including the two CLI notices below |
| [`logs/probe_settings_and_agents.txt`](<sdk/logs/probe_settings_and_agents.txt>) | the small probe that checked whether project settings, the guard and the subagents load in an SDK session |
| [`logs/s1-first-run-grades.json`](<sdk/logs/s1-first-run-grades.json>) | an earlier hand-run s1 session, kept to show the result is not one lucky sample |

## How to run it

From the repo root, with the venv that holds `claude-agent-sdk` 0.2.190:

```sh
# one submission (the --workspace folder is rebuilt from the topic first)
bench/runs/_live/sdk-venv/bin/python sdk/agent_sdk_grader.py \
    --workspace sdk/work/s1 --submission s1 --out sdk/outputs/s1 --stage french-horn-technique

# the other one, afterwards: this engine has three sessions and other work runs on it
bench/runs/_live/sdk-venv/bin/python sdk/agent_sdk_grader.py \
    --workspace sdk/work/s2 --submission s2 --out sdk/outputs/s2 --stage french-horn-technique

# then compare both against the Claude Code run's own numbers
bench/runs/_live/sdk-venv/bin/python sdk/compare_graders.py

# rebuild a run's summary from its saved log, without grading again
bench/runs/_live/sdk-venv/bin/python sdk/agent_sdk_grader.py --submission s2 --resummarize
```

`compare_graders.py` defaults to the run it measures,
`bench/runs/final/20261210-065329-french-horn-technique-m30-r1`; pass `--run <dir>` for another.
`agent_sdk_grader.py` takes `--max-turns` (80) and `--timeout` (900 s) from the grade scenario's
own limits in `bench/scenarios.json`, and `--retry-wait` (60 s), used once if a call fails on
engine capacity.

## What the SDK process needs in the environment

The model engine is the local Anthropic-compatible gateway, reached the same way
`~/.local/bin/claude-basalt` reaches it for a live `p3 bench` run. `engine_env()` in
`agent_sdk_grader.py` builds that environment itself, so the only thing it needs from outside is
the key:

| Variable | Value | Where it comes from |
|---|---|---|
| `AI_STACK_KEY` | the gateway key | read from `~/.config/ai-stack.env` when not already in the environment |
| `ANTHROPIC_BASE_URL` | `http://127.0.0.1:8090` | set by the script, as the shim does |
| `ANTHROPIC_API_KEY` | the key above | set by the script |
| `ANTHROPIC_MODEL`, `ANTHROPIC_DEFAULT_{HAIKU,SONNET,OPUS,FABLE}_MODEL`, `CLAUDE_CODE_AUTO_MODE_MODEL`, `CLAUDE_CODE_BG_CLASSIFIER_MODEL` | the one id the gateway answers to, `basalt-sc117`, taken from `GET /v1/models` | set by the script, as the shim does |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | 32000 | the gateway rejects an oversized request instead of trimming it |
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | 180000 | smaller than the gateway's 262144 so Claude Code compacts in time |
| `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | 2 | three slots on the engine; the safety check waits on whoever is decoding |
| `API_TIMEOUT_MS` | 3600000 | long calls, as the shim sets |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | 1 | no phone home |

`ANTHROPIC_AUTH_TOKEN` is left as it is here, unlike the shim, which unsets it; the SDK session
authenticates with `ANTHROPIC_API_KEY`.

The SDK does not talk to the gateway itself: it launches the installed `claude` CLI, 2.1.314 at
`~/.local/bin/claude`, and that CLI makes the calls. The path is passed as
`ClaudeAgentOptions.cli_path` (found on `PATH` by default, or with `--cli-path`). The plain CLI is
used, not the `claude-basalt` shim, because the script sets the same environment itself and passes
`--model basalt-sc117` directly instead of rewriting the flag.

## What it reads and writes

Reads, from the repo:

- `tutor/CLAUDE.md`, `tutor/.claude/skills/grade/SKILL.md`,
  `tutor/.claude/agents/grader.md`, `tutor/.claude/agents/feedback-reviewer.md`, and the guard's
  message out of `tutor/.claude/hooks/keys_guard.py`: the instructions are read from the config at
  run time, not copied into this folder. (`tutor/` and `configs/final/` are byte-identical for
  these 24 files, which is the config that produced the run being compared.)
- `bench/own/french-horn-technique/workspace/` and `bench/FORMATS.md`, to stage the scenario
  folder with `--stage`.
- `bench/own/french-horn-technique/grading.json`, `<run>/score.json`, `<run>/run.json`: only
  `compare_graders.py` reads these.

Inside the workspace the session reads what the skill tells it to: `MISSION.md`, `PREFERENCES.md`,
`NOTES.md`, `learning-records/`, `FORMATS.md`, the quiz and the submission,
`.claude/skills/teach/references/GRADING.md` and `LEARNING-RECORD-FORMAT.md`; the key
`keys/0001.json` is read only by the `grader` and `feedback-reviewer` subagents.

Writes into the workspace, and from there into `--out`: `grades/0001-sN.json` (the file the bench
reads, named after the quiz and the submission as `bench/FORMATS.md` requires), `drafts/`,
`review-records/`, `learning-records/`, and sometimes `NOTES.md` and `GLOSSARY.md`. `agent_sdk_grader.py`
copies every new or changed workspace file into `--out`, which is what a bench run saves as
`outputs/`. `logs/<sub>.jsonl` keeps the whole SDK message stream and `logs/<sub>.json` the
summary: attempts, tokens, `cost_usd_list`, minutes, subagent counts, tool uses, permission
denials and every guard block.

## The keys guard, and where the port is weaker than the Claude Code grader

The rule in `tutor/.claude/hooks/keys_guard.py` keeps `keys/` out of the main conversation: the
job that grades is the job that also answers the learner's questions, and a tutor that has read
the answer hands it out. The port keeps that rule, and it is armed twice over:

- The scenario folder holds a copy of the config, including `.claude/settings.json`, and the SDK
  session is started with `setting_sources=["project", "local"]`, the same flag the bench passes.
  So the project's own `keys_guard.py` command hook runs in the SDK session unchanged. That was
  checked, not assumed: in a probe session the main conversation's `Read` of `keys/0001.json` came
  back as `PreToolUse:Read hook error: ... keys_guard: keys/ is off limits ...`, while the same
  read from a subagent succeeded.
- `keys_guard()` in `agent_sdk_grader.py` applies the same rule as an SDK `PreToolUse` hook: the
  same guarded tool set (Read, Grep, Glob, Bash, PowerShell), the same allow list
  (`grader`, `feedback-reviewer`), the same "anything in the arguments that names the keys folder
  counts" test, and the same message. It reads the hook input's `agent_type`, which the CLI fills
  in for a subagent's calls and leaves out for the main conversation, so the port's guard fires on
  the same signal as the project's. Every block it records is written to the log.

Differences accepted, honestly listed:

1. **No slash command.** A bench scenario sends `/grade <request>` and Claude Code expands the
   skill into the conversation. The port puts the skill's text, verbatim with `$ARGUMENTS` filled
   in, into `ClaudeAgentOptions.system_prompt` and sends the request as the user message. The
   procedure is the same, the entry point is not. `tutor/CLAUDE.md` is in the system prompt as
   well, and it also loads as project memory, so it is present twice.
2. **Subagents are SDK `AgentDefinition`s, not `.claude/agents/*.md`.** Both are declared, from
   the same two files: the workspace copy is there because the project settings load it, and the
   `agents=` option carries the same descriptions, prompt bodies, tool lists and `maxTurns`. The
   SDK names the spawner `Agent`, and the skill's own text says "start the `grader` subagent with
   the Agent tool, passing `subagent_type: grader`", so the instruction lands exactly.
3. **The subagent model id is the engine's id.** The agent files ask for `model: sonnet`; this
   gateway 404s every name but one, which is what the shim's env rewrites exist for. The port sets
   each agent's model to `basalt-sc117` directly.
4. **The review loop is instructions, not a harness.** The skill caps the `feedback-reviewer` loop
   at two passes and stops early on a clean pass; nothing in this file counts the passes. The
   Claude Code grader was in the same position - the bench's `run.json` only shows how many
   subagents it happened to spawn.
5. **The tool set is close, not identical.** The port asks for Read, Grep, Glob, Write and Agent,
   and denies anything else through `can_use_tool` so nothing can stall waiting for a prompt.
   Because the session runs in `permission_mode="acceptEdits"`, the same mode `p3 bench` passes,
   the CLI accepts its own file edits without asking the SDK, so `Edit` was available and used (3
   times on s1, 1 on s2) rather than going through `can_use_tool`; the bench's `acceptEdits` allowed
   it too. Neither session used Bash or the web: the port's logs record no denials, and the bench's
   `run.json` records one denied `Bash` call per grade scenario.
6. **Cost and minutes are measured slightly differently.** The port sums `modelUsage` exactly as
   `p3/claude.py`'s `usage_totals()` sums it, so `cost_usd_list` is the same quantity - a
   list-price equivalent, not a subscription charge. Minutes are wall-clock around the SDK session;
   the bench's minutes are wall-clock around the `claude -p` subprocess. The SDK's own
   `duration_ms` is kept in the summary next to it.
7. **One session per submission, no `p3` run record.** The port writes no `run.json`, and
   `compare_graders.py` scores only the grades file, which is the only output the grade job's
   metrics depend on.
8. **The guard is a fence, not a lock**, exactly as the original's docstring says: a shell command
   that builds the path out of pieces, or a recursive search with no path argument, can still
   reach `keys/`. Here Bash is not available at all, which closes one of the two gaps the original
   accepted.
9. **This port's drafts carry more of the key's exact wording.** The rule is that the key never
   reaches the main conversation, and in both submissions it did not: no message in either session
   read `keys/` outside a subagent. What does arrive in the main conversation is the draft file and
   the grader's report, and this port's grader quoted the key more literally than the Claude Code
   grader did. Measured by counting the main-conversation messages that hold one of five verbatim
   phrases from `keys/0001.json` item q5 (`lifts the pitch for a short stretch`, `symptom of
   forcing rather than`, `restricts the lips`, `damping that lifts pitch`, `lost endurance`),
   ignoring any message with a `parent_tool_use_id`: s1, 4 SDK messages against 0 in the Claude
   Code trace; s2, 5 against 2. The channel is the same in both tutors, so this is a difference in
   how the two graders phrase a draft, not a hole in the guard - but a reader of the main
   transcript would see the key's sentences here more often.

## Result

[`comparison.json`](<sdk/comparison.json>) holds the numbers, per submission and pooled, for both
graders: `verdict_agreement`, `false_wrong_rate`, `misconception_hit_rate`, `feedback_present`,
tokens in/out and cache, minutes, `cost_usd_list`, turns, subagent counts, the item-by-item table
(`true_verdict` / `verdict` / `agree` / `true_misconception` / `misconception` /
`feedback_present`) and the list of items where the two graders disagreed. The aggregates come
from `p3/score.py`'s own `grade_metrics()` and `pooled_grades()`, against
`bench/own/french-horn-technique/grading.json`.

Quiz 0001, six items each, the same two submissions the `final` run graded:

| submission | grader | verdict agreement | false-wrong | misconception hit | feedback | tokens in/out | cache read | minutes | `cost_usd_list` | turns | subagents |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s1 | claude-code | 1.0 (6/6) | 0.0 (0/3) | 1.0 (2/2) | 1.0 | 116410 / 47383 | 567388 | 5.40 | $2.050319 | 32 | grader + 2 reviewers |
| s1 | agent-sdk | 1.0 (6/6) | 0.0 (0/3) | 1.0 (2/2) | 1.0 | 76987 / 41346 | 618555 | 6.94 | $1.727863 | 32 | grader + 2 reviewers |
| s2 | claude-code | 1.0 (6/6) | n/a (0 true-correct) | 1.0 (4/4) | 1.0 | 59938 / 31832 | 260257 | 3.82 | $1.225619 | 22 | grader + 1 reviewer |
| s2 | agent-sdk | 0.8333 (5/6) | n/a (0 true-correct) | 1.0 (4/4) | 1.0 | 68780 / 30526 | 374934 | 4.56 | $1.294517 | 23 | grader + 1 reviewer |
| both | claude-code | 1.0 (12/12) | 0.0 (0/3) | 1.0 (6/6) | 1.0 | 176348 / 79215 | 827645 | 9.22 | $3.275938 | 54 | 5 |
| both | agent-sdk | 0.9167 (11/12) | 0.0 (0/3) | 1.0 (6/6) | 1.0 | 145767 / 71872 | 993489 | 11.51 | $3.022380 | 55 | 5 |

The one disagreement is **s2 item q5**: the key and the Claude Code grader both say `wrong` with
`M1`; the SDK's grader wrote `partial` with `M1` in the draft and the reviewer left the verdict
alone, crediting the learner's "pressing harder makes the lips vibrate faster" as half right when
the key says that premise is the misconception itself. The misconception id was still named, which
is why `misconception_hit_rate` stayed 1.0 while `verdict_agreement` fell to 5/6. `false_wrong` is
0.0 for both: neither grader marked a genuinely correct answer otherwise, and s2 has no
true-correct item, so its `false_wrong_rate` is null, not zero, exactly as the bench reports it.

Both SDK sessions did the job the skill describes: the grader subagent read the key and wrote
`drafts/grade-0001-sN.json`, the feedback-reviewer ran twice on s1 (four findings, then a clean
pass) and once on s2 (two wording findings, which earned no second pass), which is the same pass
shape the Claude Code run recorded in its `run.json` (3 subagents on s1, 2 on s2). Neither main
conversation ever reached for `keys/`: `guard_blocks` is empty in both logs, and all four key
reads in the logs carry `agent_type: grader` or `feedback-reviewer`. A second, earlier s1 session
run by hand (`logs/s1-first-run-grades.json`, `logs/s1-first-run.jsonl.gz`) scored 1.0 as well with
the same verdicts, though different wording, so s1's perfect score is not one lucky sample.

## Two CLI notices these runs printed

- `Ignoring 2 permissions.allow entries from .claude/settings.json: this workspace has not been
  trusted`. The staged folder's own allow rules (WebSearch, WebFetch) were dropped because the
  scratch folder has never been opened in interactive Claude Code, so the SDK session ran with the
  hooks and agents but without those two tool grants. That happens to match the tool set this port
  asks for; it is not something to rely on. The guard hook still ran, so trust does not disarm it.
- `[claude-code:unrecognized_model] {"model":"basalt-sc117","query_source":"sdk"}`. The CLI warns
  that the id is not one of Anthropic's. It is the id the gateway answers to, and
  `modelUsage` confirms the calls went to `basalt-sc117`, exactly as the `claude-basalt` shim's
  `--model` rewrite produces for a bench run.

`logs/probe_settings_and_agents.txt` keeps the small probe session that showed the project
settings load in an SDK session, the guard blocking the main conversation and allowing the
subagent, and the `Agent` tool name the SDK uses for subagents.

