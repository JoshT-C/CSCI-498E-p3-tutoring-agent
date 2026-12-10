"""Tests for the tutor's keys/ guard, tutor/.claude/hooks/keys_guard.py.

Each case is one hook input written to the script's stdin, and the test checks
the exit code: 2 means the tool call was blocked and the model saw the reason,
0 means it went ahead. Run them with the other tests, from the repo root:

    python3 -m unittest discover -s tests -t .

They call the script directly, so they show what the script decides. Whether
Claude Code runs it at all in a bench scenario is a separate question, answered
by a live run and its trace.
"""

import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "tutor", ".claude", "hooks", "keys_guard.py")


def run_hook(hook_input):
    """Run the guard with one hook input and return its exit code."""
    stdin = hook_input if isinstance(hook_input, str) else json.dumps(hook_input)
    proc = subprocess.run(
        [sys.executable, SCRIPT],
        input=stdin,
        text=True,
        capture_output=True,
    )
    return proc.returncode, proc.stderr


class GuardBlocksTheMainConversation(unittest.TestCase):
    def test_read_a_key(self):
        code, err = run_hook({"tool_name": "Read", "tool_input": {"file_path": "keys/0001.json"}})
        self.assertEqual(code, 2)
        self.assertIn("keys_guard", err)
        self.assertIn("grader", err)

    def test_read_a_key_written_other_ways(self):
        for path in ("./keys/0001.json", "/workspace/keys/0001.json", "keys\\0001.json"):
            code, _ = run_hook({"tool_name": "Read", "tool_input": {"file_path": path}})
            self.assertEqual(code, 2, path)

    def test_grep_a_path_in_keys(self):
        code, _ = run_hook({"tool_name": "Grep", "tool_input": {"pattern": "answer", "path": "keys"}})
        self.assertEqual(code, 2)

    def test_glob_a_pattern_in_keys(self):
        code, _ = run_hook({"tool_name": "Glob", "tool_input": {"pattern": "keys/*.json"}})
        self.assertEqual(code, 2)

    def test_bash_cats_a_key(self):
        code, _ = run_hook({"tool_name": "Bash", "tool_input": {"command": "cat keys/0001.json"}})
        self.assertEqual(code, 2)

    def test_bash_lists_the_folder(self):
        code, _ = run_hook({"tool_name": "Bash", "tool_input": {"command": "ls keys && head -3 keys/0001.json"}})
        self.assertEqual(code, 2)

    def test_powershell_reads_a_key(self):
        code, _ = run_hook({"tool_name": "PowerShell", "tool_input": {"command": "Get-Content keys/0001.json"}})
        self.assertEqual(code, 2)

    def test_a_subagent_that_is_not_allowed(self):
        code, _ = run_hook({
            "tool_name": "Read",
            "tool_input": {"file_path": "keys/0001.json"},
            "agent_type": "lesson-fact-checker",
            "agent_id": "a1",
        })
        self.assertEqual(code, 2)


class GuardAllowsWhatItMust(unittest.TestCase):
    def test_the_grader_reads_the_key(self):
        code, _ = run_hook({
            "tool_name": "Read",
            "tool_input": {"file_path": "keys/0001.json"},
            "agent_type": "grader",
            "agent_id": "a1",
        })
        self.assertEqual(code, 0)

    def test_the_feedback_reviewer_reads_the_key(self):
        code, _ = run_hook({
            "tool_name": "Grep",
            "tool_input": {"pattern": "answer", "path": "keys"},
            "agent_type": "feedback-reviewer",
            "agent_id": "a2",
        })
        self.assertEqual(code, 0)

    def test_the_quiz_still_readable(self):
        code, _ = run_hook({"tool_name": "Read", "tool_input": {"file_path": "quizzes/0001.json"}})
        self.assertEqual(code, 0)

    def test_the_learner_files_stay_readable(self):
        for path in ("MISSION.md", "NOTES.md", "learning-records/0001-first-session.md", "PREFERENCES.md"):
            code, _ = run_hook({"tool_name": "Read", "tool_input": {"file_path": path}})
            self.assertEqual(code, 0, path)

    def test_shell_work_with_no_keys_in_them(self):
        for command in ("ls lessons", "wc -w drafts/grade-0001-s1.json", "grep -n verdict drafts/*.json"):
            code, _ = run_hook({"tool_name": "Bash", "tool_input": {"command": command}})
            self.assertEqual(code, 0, command)

    def test_writing_a_key_is_not_covered(self):
        # The hook matches Read, Grep, Glob, Bash and PowerShell, so the quiz
        # skill can still write its key once with its file-writing tool.
        code, _ = run_hook({"tool_name": "Write", "tool_input": {"file_path": "keys/0001.json"}})
        self.assertEqual(code, 0)


class GuardDecidesInsteadOfCrashing(unittest.TestCase):
    def test_unreadable_input_allows(self):
        # The entry sets onFailure: block, so a crash would block every tool
        # call in every session. The script decides on purpose and says so.
        code, err = run_hook("{not json at all")
        self.assertEqual(code, 0)
        self.assertIn("allowing", err)

    def test_input_with_no_tool_input(self):
        code, _ = run_hook({"tool_name": "Read"})
        self.assertEqual(code, 0)

    def test_the_documented_gap_a_shell_command_that_hides_the_path(self):
        # A command that builds the path out of pieces so the word keys never
        # appears in it is a gap I accepted, recorded in the script's comment.
        code, _ = run_hook({"tool_name": "Bash", "tool_input": {"command": "cat $K/0001.json"}})
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
