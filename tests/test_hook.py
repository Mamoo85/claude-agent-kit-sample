"""Run: python tests/test_hook.py   (works on Windows and Linux)"""
import json, os, subprocess, sys
HOOK = os.path.join(os.path.dirname(__file__), "..", ".claude", "hooks", "block_deletes.py")
ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), ".."))
outside = "C:/Windows/Temp/x" if os.name == "nt" else "/etc/passwd"
CASES = [
    ("rm -rf " + outside, 2),
    ("rm ../other/file.txt", 2),
    ("ls data", 0),
    ("python -c \"print(1)\"", 0),
    ("echo hi && rm /tmp/whatever", 2),
    ("find / -name x -delete", 2),
]
bad = 0
for cmd, want in CASES:
    p = subprocess.run([sys.executable, HOOK], input=json.dumps({"tool_name": "Bash", "tool_input": {"command": cmd}}),
                       text=True, capture_output=True, cwd=ROOT, env={**os.environ, "CLAUDE_PROJECT_DIR": ROOT})
    ok = p.returncode == want
    bad += not ok
    print(("PASS" if ok else "FAIL"), p.returncode, cmd)
print("ALL PASS" if not bad else f"{bad} FAILED")
sys.exit(1 if bad else 0)
