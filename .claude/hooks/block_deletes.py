#!/usr/bin/env python3
"""PreToolUse hook (Bash). Blocks delete commands that touch anything outside this project.

Claude Code sends the tool call as JSON on stdin. Exit code 2 blocks the call and
shows stderr to Claude. Exit 0 lets it through. Works on Windows, Linux and Mac.
"""
import json, os, re, shlex, sys

DELETE_WORDS = {"rm", "rmdir", "del", "erase", "rd", "unlink", "shred", "remove-item", "ri"}


def project_dir():
    return os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())


def inside(path, root):
    try:
        full = os.path.realpath(os.path.join(root, os.path.expanduser(path)))
        return os.path.commonpath([full, root]) == root
    except ValueError:  # different drive on Windows
        return False


def check(command):
    """Return a reason string if the command must be blocked, else None."""
    root = project_dir()
    for part in re.split(r"[;&|\n]+", command):
        try:
            tokens = shlex.split(part, posix=(os.name != "nt"))
        except ValueError:
            tokens = part.split()
        if not tokens:
            continue
        if tokens[0].lower().strip("\"'") in DELETE_WORDS or (tokens[0] == "find" and "-delete" in tokens):
            targets = [t.strip("\"'") for t in tokens[1:] if not t.startswith("-") and not re.fullmatch(r"/[A-Za-z]", t)]
            if not targets:
                return "delete command with no clear target"
            for t in targets:
                if not inside(t, root):
                    return f"delete target outside the project: {t}"
            # inside the project is allowed by this hook (settings.json deny list still applies)
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except Exception:
        print("hook could not read input; blocking to be safe", file=sys.stderr)
        return 2
    if event.get("tool_name") != "Bash":
        return 0
    reason = check(event.get("tool_input", {}).get("command", ""))
    if reason:
        print(f"BLOCKED by block_deletes.py: {reason}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
