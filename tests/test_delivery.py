"""Replay hook events against private temporary repositories. No network."""
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from delivery_trial import PLUGIN, SKILL, fixture, isolated_env

HELPER = PLUGIN / SKILL


class Delivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="delivery test ")
        self.addCleanup(temp.cleanup)
        self.env = isolated_env()
        self.repo = fixture(Path(temp.name) / "demo", HELPER)
        self.head = self.git("rev-parse", "HEAD")
        self.remote = self.git("rev-parse", "origin/main")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, env=self.env, text=True).strip()

    def helper(self, *args, event=None, fail=False):
        run = subprocess.run([sys.executable, HELPER, *args], cwd=self.repo, env=self.env,
                             input=json.dumps(event), text=True, capture_output=True)
        self.assertEqual(bool(run.returncode), fail, run.stderr)
        return run.stdout

    def hook(self, kind, session="one", **data):
        event = dict(hook_event_name=kind, cwd=str(self.repo), session_id=session, **data)
        return json.loads(self.helper("hook", event=event) or "{}").get("hookSpecificOutput", {})

    def pre(self, command, session="one"):
        return self.hook("PreToolUse", session, tool_input={"command": command}).get("permissionDecision")

    def preview(self, mode="both", target="main", display=True):
        args = ["review", mode]
        if mode != "commit":
            args += ["--remote", "origin", "--target", target]
        if mode != "push":
            args += ["--message", "Prevent duplicate saves"]
        report = json.loads(self.helper(*args))
        self.key = report["review"]
        self.command = shlex.join(["python3", str(HELPER), "apply", self.key])
        if display:
            self.hook("Stop", last_assistant_message="Review\n" + report["footer"])
        return report

    def confirm(self, mode="both", target="main"):
        report = self.preview(mode, target)
        self.hook("UserPromptSubmit", prompt=report["reply"])
        self.assertEqual(self.pre(self.command, "other"), "deny")
        self.assertIsNone(self.pre(self.command))
        return report

    def test_both(self):
        report = self.confirm()
        self.assertIn(self.head, report["outgoing"])
        self.assertIn("README.md", report["outgoing"])
        self.assertIn("favorites.py", report["staged"])
        self.assertIn("favorites.py", report["unstaged"])
        self.assertEqual(report["untracked"], "notes.txt")
        self.helper("apply", self.key)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.git("rev-parse", "origin/main"))
        self.assertNotIn("return len", self.git("show", "HEAD:favorites.py"))
        self.assertIn("return len", self.git("diff"))
        self.assertEqual(self.pre(self.command), "deny")
        self.helper("apply", self.key, fail=True)

    def test_no_implicit_approval(self):
        for command in ["git commit -m x", "git -C . push", "git status && git push",
                        "/usr/bin/git push", "git -c foo.bar=true commit"]:
            self.assertEqual(self.pre(command), "deny")
        self.assertIsNone(self.pre("git diff --cached"))
        self.assertIsNone(self.pre("echo 'git push'"))
        self.assertIsNone(self.pre("python3 delivery.py review commit --message 'Explain git push'"))
        for reply in ["确认提交", "好", "为什么要推送？", "确认提交并推送，先等等"]:
            self.preview()
            self.hook("UserPromptSubmit", prompt=reply)
            self.assertEqual(self.pre(self.command), "deny")
            self.helper("apply", self.key, fail=True)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_cancelled_review_cannot_be_rearmed(self):
        report = self.preview()
        self.hook("UserPromptSubmit", prompt="取消")
        self.hook("Stop", last_assistant_message="已取消\n" + report["footer"])
        self.hook("UserPromptSubmit", prompt=report["reply"])
        self.assertEqual(self.pre(self.command), "deny")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_footer_and_session(self):
        for template in ["确认提交 | {key}", "{footer}\n取消", "{footer}\n{footer}"]:
            report = self.preview(display=False)
            self.hook("Stop", last_assistant_message=template.format(key=self.key, **report))
            self.hook("UserPromptSubmit", prompt=report["reply"])
            self.assertEqual(self.pre(self.command), "deny")
        report = self.preview()
        self.hook("Stop", "other", last_assistant_message=report["footer"])
        self.hook("UserPromptSubmit", "other", prompt=report["reply"])
        self.assertEqual(self.pre(self.command, "other"), "deny")
        self.hook("UserPromptSubmit", prompt=report["reply"])
        self.assertIsNone(self.pre(self.command))

    def test_index_changes_during_remote_lookup(self):
        self.confirm()
        # Inject the race in the helper process. A POSIX PATH shim cannot
        # intercept git.exe on Windows. All Git operations still run for real.
        probe = """
import sys
sys.path.insert(0, sys.argv[1])
import delivery
git = delivery.git
def concurrent_git(*args, **kwargs):
    if args[0] == "ls-remote":
        git("add", "notes.txt")
    return git(*args, **kwargs)
delivery.git = concurrent_git
delivery.execute(sys.argv[2])
"""
        result = subprocess.run([sys.executable, "-c", probe, str(HELPER.parent), self.key],
                                cwd=self.repo, env=self.env, text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("State changed", result.stderr)
        self.assertIn("notes.txt", self.git("diff", "--cached", "--name-only"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_changed_files(self):
        for path in ["favorites.py", "notes.txt"]:
            self.confirm()
            (self.repo / path).write_text("edited again")
            self.helper("apply", self.key, fail=True)
        self.confirm("commit")
        self.git("add", "notes.txt")
        self.helper("apply", self.key, fail=True)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_remote_changed(self):
        self.confirm()
        self.git("push", "origin", "main")
        self.helper("apply", self.key, fail=True)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_separate(self):
        self.confirm("commit")
        self.helper("apply", self.key)
        self.assertEqual(self.git("rev-parse", "origin/main"), self.remote)
        self.confirm("push", "new-branch")
        self.helper("apply", self.key)
        self.assertEqual(self.git("rev-parse", "origin/new-branch"), self.git("rev-parse", "HEAD"))

    def test_changed_message_stops_push(self):
        hook = self.repo / ".git/hooks/commit-msg"
        hook.write_text('#!/bin/sh\necho edited >> "$1"\n')
        hook.chmod(0o755)
        self.confirm()
        self.helper("apply", self.key, fail=True)
        self.assertNotEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.git("rev-parse", "origin/main"), self.remote)


if __name__ == "__main__":
    unittest.main()
