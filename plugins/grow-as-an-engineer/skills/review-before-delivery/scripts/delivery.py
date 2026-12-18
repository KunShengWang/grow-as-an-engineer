"""Review an explicit staged commit and/or a single branch push in local Codex."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shlex
import subprocess
import sys
import time

LABELS = {"commit": "确认提交", "push": "确认推送", "both": "确认提交并推送"}
REVIEW = r"review-[0-9a-f]{16}"
TTL = 1800


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args, optional=False):
    p = subprocess.run(["git", "-c", "core.quotePath=false", *args], capture_output=True,
                       env=dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0"))
    if optional and p.returncode == 1:
        return ""
    require(not p.returncode, f"Git {args[0]} failed. Check repository state and target.")
    return os.fsdecode(p.stdout).rstrip("\n")


def storage():
    return Path(git("rev-parse", "--absolute-git-dir")) / "review-before-delivery"


def digest(value):
    return hashlib.sha256(os.fsencode(value)).hexdigest()


def working_state():
    # Status alone misses another edit to an already dirty file.
    h = hashlib.sha256(os.fsencode(git("diff", "--no-ext-diff", "--no-textconv",
                                      "--binary", "--ignore-submodules=none")))
    for name in git("ls-files", "--others", "--exclude-standard", "-z").split("\0"):
        if not name:
            continue
        path = Path(name)
        h.update(os.fsencode(name) + b"\0")
        if path.is_symlink():
            h.update(os.fsencode(os.readlink(path)))
        else:
            require(path.is_file(), f"Unsupported untracked path {name}")
            with path.open("rb") as f:
                for chunk in iter(lambda: f.read(262144), b""):
                    h.update(chunk)
        h.update(b"\0")
    return h.hexdigest()


def destination(remote, target, head):
    require(remote in git("remote").splitlines() and not remote.startswith("-"),
            "Specify a configured remote")
    git("check-ref-format", "--branch", target)
    ref = "refs/heads/" + target
    urls = git("remote", "get-url", "--push", "--all", remote).splitlines()
    require(len(urls) == 1 and not urls[0].startswith("-"), "Require one push URL")
    mirror = git("config", "--bool", "--get", f"remote.{remote}.mirror", optional=True)
    require(mirror != "true", "Mirror pushes are unsupported")
    tip = git("ls-remote", "--refs", urls[0], ref).split()
    require(not tip or (len(tip) == 2 and tip[1] == ref), "Ambiguous remote ref")
    old = tip[0] if tip else ""
    if old:
        require(head and git("merge-base", old, head) == old,
                "Remote diverged. Fetch and review before continuing.")
    return {"remote": remote, "target": ref, "url_hash": digest(urls[0]), "old": old}


def snapshot(remote, target):
    head = git("rev-parse", "--verify", "--quiet", "HEAD", optional=True)
    # A network round trip may outlast an edit, staging change or branch switch.
    state = destination(remote, target, head) if remote else {}
    gitdir = storage().parent
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge",
                   "rebase-apply", "sequencer"):
        require(not (gitdir / marker).exists(), "Finish the current Git operation first")
    state.update(root=os.getcwd(), working=working_state(), status=git("status", "--porcelain", "-uall"),
                 branch=git("symbolic-ref", "--short", "HEAD"), head=head)
    require(git("rev-parse", "--verify", "--quiet", "HEAD", optional=True) == head,
            "HEAD moved. Review again.")
    state["tree"] = git("write-tree")
    return state


def review(args):
    commit, push = args.action != "push", args.action != "commit"
    require(commit == bool(args.message.strip()) and args.message == args.message.strip(),
            "Give a nonblank message only for commit or both")
    require(push == bool(args.remote and args.target) and (push or not (args.remote or args.target)),
            "Give --remote and --target only for push or both")
    state = snapshot(args.remote, args.target)
    head = state["head"]
    staged = git("diff", "--cached", "--no-ext-diff", "--name-status", "-M")
    require(not commit or staged, "Nothing staged. Review the intended files first.")
    report = dict(action=args.action, message=args.message, state=state, staged=staged,
                  unstaged=git("diff", "--name-status", "--no-ext-diff"),
                  untracked=git("ls-files", "--others", "--exclude-standard"))
    if push:
        old = state["old"]
        require(commit or (head and head != old), "No outgoing commits")
        span = (old + ".." if old else "") + head
        report["outgoing"] = git("log", "--reverse", "--format=%H %s", "--name-status",
                                 "--diff-merges=first-parent", "-M", span, "--") if head else ""
    require(snapshot(args.remote, args.target) == state, "State changed while reviewing")
    key = "review-" + secrets.token_hex(8)
    directory = storage()
    directory.mkdir(exist_ok=True, mode=0o700)
    for path in directory.glob("review-*.json"):
        if time.time() - path.stat().st_mtime > TTL:
            path.unlink(missing_ok=True)
    plan = dict(action=args.action, message=args.message, state=state, created=time.time())
    (directory / (key + ".json")).write_text(json.dumps(plan))
    print(json.dumps(dict(report, review=key, reply=LABELS[args.action],
                          footer=f"{LABELS[args.action]} | {key}"),
                     ensure_ascii=False, indent=2))


def load(key):
    require(re.fullmatch(REVIEW, key), "Invalid review ID")
    path = storage() / (key + ".json")
    plan = json.loads(path.read_text())
    require(0 <= time.time() - plan["created"] < TTL, "Expired review")
    return plan


def execute(key):
    # One tool invocation consumes the grant, including on failure.
    grant = storage() / (key + ".ready")
    grant.unlink()
    plan = load(key)
    (storage() / (key + ".json")).unlink()
    before = plan["state"]
    remote = before.get("remote")
    target = before.get("target", "")[len("refs/heads/"):]
    require(snapshot(remote, target) == before, "State changed. Review again.")
    head = before["head"]
    if plan["action"] != "push":
        subprocess.run(["git", "commit", "-m", plan["message"]], check=True)
        head = git("rev-parse", "HEAD")
        print("Committed", head, flush=True)
        require(git("show", "-s", "--format=%P", head) == before["head"]
                and git("show", "-s", "--format=%T", head) == before["tree"]
                and git("show", "-s", "--format=%B", head) == plan["message"],
                "Actual commit differs from the review. Inspect HEAD before pushing.")
        after = snapshot(remote, target)
        require(after == dict(before, head=head, status=after["status"]),
                "Repository changed after commit. Stopped before push.")
    if remote:
        ref = before["target"]
        # Compare-and-swap only after checking ancestry. Pin both ends of the update.
        subprocess.run(["git", "push", "--no-follow-tags", "--recurse-submodules=no",
                        f"--force-with-lease={ref}:{before['old']}", remote, f"{head}:{ref}"],
                       check=True)
        require(destination(remote, target, head)["old"] == head, "Check the remote result")
        print("Pushed", head, remote, ref)


def output(event, **fields):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, **fields}}))


def is_git_delivery(command):
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|()")
    lexer.whitespace_split = True
    try:
        tokens = list(lexer)
    except ValueError:
        return True
    for index, token in enumerate(tokens):
        if Path(token).name.lower() not in {"git", "git.exe"}:
            continue
        cursor = index + 1
        while cursor < len(tokens) and tokens[cursor].startswith("-"):
            option = tokens[cursor]
            cursor += 1
            if option in {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}:
                cursor += 1
        if cursor < len(tokens) and tokens[cursor].lower() in {"commit", "push"}:
            return True
    return False


def gate(event):
    kind = event["hook_event_name"]
    command = event.get("tool_input", {}).get("command", "")
    if kind == "PreToolUse":
        # Detect common shell forms including git -C, assignments and command lists.
        if is_git_delivery(command):
            output(kind, permissionDecision="deny", permissionDecisionReason=
                   "Use review-before-delivery and its confirmed apply command for Git delivery.")
            return
        if not re.search(r"delivery\.py['\"]?\s+apply\b", command):
            return
    elif kind not in {"Stop", "UserPromptSubmit"}:
        return
    os.chdir(event["cwd"])
    require(event.get("session_id"), "Missing session")
    directory = storage()
    session = directory / digest(event["session_id"])
    if kind == "Stop":
        message = event.get("last_assistant_message") or ""
        match = re.search(rf"(?m)^({'|'.join(LABELS.values())}) \| ({REVIEW})\s*\Z", message)
        if not match or len(re.findall(REVIEW, message)) != 1:
            return
        label, key = match.groups()
        plan = load(key)
        if label == LABELS[plan["action"]] and plan.get("owner") is None:
            plan["owner"] = event["session_id"]
            plan["phase"] = "pending"
            (directory / (key + ".json")).write_text(json.dumps(plan))
            session.write_text(key)
    elif kind == "UserPromptSubmit":
        if re.search(r"提交|推送|\b(commit|push)\b", event.get("prompt", ""), re.I):
            output(kind, additionalContext="For a Git delivery request follow $review-before-delivery. "
                   "Review and wait. Only a separate exact reply to a displayed review authorizes apply. "
                   "Discussion alone never authorizes Git.")
        if not session.is_file():
            return
        key = session.read_text()
        session.unlink()
        plan = load(key)
        require(plan.get("owner") == event["session_id"], "Wrong session")
        if plan["phase"] == "pending" and event.get("prompt", "").strip() == LABELS[plan["action"]]:
            plan["phase"] = "approved"
            (directory / (key + ".json")).write_text(json.dumps(plan))
            session.write_text(key)
        else:
            (directory / (key + ".json")).unlink(missing_ok=True)
            (directory / (key + ".ready")).unlink(missing_ok=True)
    elif kind == "PreToolUse":
        key = session.read_text()
        plan = load(key)
        require(plan.get("owner") == event["session_id"] and plan.get("phase") == "approved",
                "Awaiting confirmation")
        argv = shlex.split(command)
        require(len(argv) == 4 and argv[0] == "python3" and
                Path(argv[1]).resolve() == Path(__file__).resolve() and argv[2:] == ["apply", key],
                "Use the reviewed command alone")
        plan["phase"] = "consumed"
        (directory / (key + ".json")).write_text(json.dumps(plan))
        (directory / (key + ".ready")).touch(exist_ok=False)


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="operation", required=True)
    sub.add_parser("hook")
    preview = sub.add_parser("review")
    preview.add_argument("action", choices=LABELS)
    preview.add_argument("--message", default="")
    preview.add_argument("--remote")
    preview.add_argument("--target")
    sub.add_parser("apply").add_argument("key")
    args = parser.parse_args()
    if args.operation == "hook":
        event = json.load(sys.stdin)
        try:
            gate(event)
        except (OSError, ValueError, KeyError, TypeError):
            if event.get("hook_event_name") == "PreToolUse":
                output("PreToolUse", permissionDecision="deny", permissionDecisionReason=
                       "Missing matching approval. Review again and check hook trust.")
        return
    os.chdir(git("rev-parse", "--show-toplevel"))
    if args.operation == "review":
        review(args)
    else:
        require(re.fullmatch(REVIEW, args.key), "Invalid review ID")
        execute(args.key)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Delivery stopped. Inspect Git and review again. {error}")
