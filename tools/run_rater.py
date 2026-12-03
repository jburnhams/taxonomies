#!/usr/bin/env python3
"""Run one rater the M6 way and record how it was run (method v1.1 M6, proposed M10).

A rater called through a vendor's agent CLI is run in a new empty directory, read-only,
with tools off, the prompt as the only input, and no user-level settings or memory
loaded where the CLI allows. The run is recorded in a JSON file (CLI and version, model,
effort, date, isolation, prompt and answer hashes) that `tools/check_round.py` reads, so a
report cannot name a model the run did not use, or leave out how it was isolated.

The CLI's own built-in system prompt cannot be removed: the record says so (M6).

Usage:
  python3 tools/run_rater.py cli claude PROMPT --run-json RUN.json [--out ANSWER] [--extract csv]
                             [--model M] [--effort E]
  python3 tools/run_rater.py cli codex  PROMPT --run-json RUN.json [--out ANSWER] [--extract csv]
                             [--model M] [--effort E]
  python3 tools/run_rater.py subagent CONVERSATION_ID --family gemini --prompt PROMPT
                             --run-json RUN.json [--out ANSWER] [--extract csv] [--model-note TEXT]
                             [--deviation TEXT ...]

`cli` writes the answer text (or, with --extract csv, only its `id,...` rows) to --out and the
raw output next to RUN.json. `subagent` reads a finished Antigravity subagent's transcript,
takes the message it sent back as the answer, and records how many tool calls other than
that reply it made (zero is the isolation evidence; the model id is not in the transcript,
so say what is known with --model-note).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

CSV_ROW = re.compile(r"^(id|[A-Za-z][\w.\-]*),[^\s,][^\n]*$")
SYSTEM_PROMPT_CAVEAT = "The CLI's built-in system prompt cannot be removed (M6)."
TIMEOUT_S = 600


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def extract_csv(text: str) -> str:
    """Keep only CSV rows (`id,...` header and `<id>,<value>` rows); drop fences and commentary."""
    rows = [ln.strip() for ln in text.splitlines() if CSV_ROW.match(ln.strip())]
    if not rows:
        raise ValueError("no CSV rows found in the rater's answer")
    return "\n".join(rows) + "\n"


def tool_version(tool: str) -> str:
    out = subprocess.run([tool, "--version"], capture_output=True, text=True, timeout=60)
    lines = (out.stdout or out.stderr).strip().splitlines()
    return lines[-1].strip() if lines else "unknown"


def run_claude(prompt: str, cwd: Path, model: str | None, effort: str | None) -> tuple[str, str, str]:
    cmd = [
        "claude", "-p", "--tools", "", "--no-session-persistence", "--disable-slash-commands",
        "--strict-mcp-config", "--setting-sources", "", "--output-format", "json",
    ]
    if model:
        cmd += ["--model", model]
    if effort:
        cmd += ["--effort", effort]
    res = subprocess.run(cmd, input=prompt, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT_S)
    try:
        data = json.loads(res.stdout)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"claude gave no JSON (exit {res.returncode}): {res.stderr[:300]}") from e
    if data.get("is_error"):
        raise RuntimeError(f"claude failed: {data.get('result') or data.get('api_error')}")
    models = sorted(data.get("modelUsage", {}))
    if not models:
        raise RuntimeError("claude reported no model in modelUsage; the run cannot be recorded")
    return data["result"], ", ".join(models), res.stdout


def run_codex(prompt: str, cwd: Path, model: str | None, effort: str | None) -> tuple[str, str, str]:
    out_file = cwd / "answer.txt"
    cmd = ["codex", "exec", "--sandbox", "read-only", "--skip-git-repo-check", "-C", str(cwd), "-o", str(out_file)]
    if model:
        cmd += ["-m", model]
    if effort:
        cmd += ["-c", f"model_reasoning_effort={effort}"]
    cmd.append("-")
    res = subprocess.run(cmd, input=prompt, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT_S)
    raw = res.stdout + res.stderr
    if res.returncode != 0 or not out_file.exists():
        raise RuntimeError(f"codex failed (exit {res.returncode}): {raw.strip().splitlines()[-1][:300] if raw.strip() else ''}")
    m = re.search(r"^model:\s*(\S+)", raw, re.M)
    e = re.search(r"^reasoning effort:\s*(\S+)", raw, re.M)
    if not m:
        raise RuntimeError("codex printed no model line; the run cannot be recorded")
    return out_file.read_text(encoding="utf-8"), m.group(1), raw + (f"\n[effort {e.group(1)}]" if e else "")


def finish(args: argparse.Namespace, record: dict, answer: str, raw: str) -> None:
    run_json = Path(args.run_json)
    run_json.parent.mkdir(parents=True, exist_ok=True)
    if args.extract == "csv":
        answer = extract_csv(answer)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(answer if answer.endswith("\n") else answer + "\n", encoding="utf-8")
        record["answer_file"] = out.name
        record["answer_sha256"] = sha256(out.read_text(encoding="utf-8"))
    raw_path = run_json.with_suffix(".raw.txt")
    raw_path.write_text(raw, encoding="utf-8")
    record["raw_file"] = raw_path.name
    run_json.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"recorded {run_json} ({record['family']}, {record['model']})")


def cmd_cli(args: argparse.Namespace) -> int:
    prompt = Path(args.prompt).read_text(encoding="utf-8")
    runner = {"claude": run_claude, "codex": run_codex}[args.tool]
    with tempfile.TemporaryDirectory(prefix="rater-") as tmp:
        cwd = Path(tmp)
        assert not any(cwd.iterdir()), "the working directory must start empty"
        answer, model, raw = runner(prompt, cwd, args.model, args.effort)
    record = {
        "family": {"claude": "claude", "codex": "openai"}[args.tool],
        "route": "cli",
        "tool": args.tool,
        "tool_version": tool_version(args.tool),
        "model": model,
        "effort": args.effort or "unset (CLI default)",
        "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "isolation": {
            "empty_cwd": True,
            "tools_off": args.tool == "claude",
            "read_only": True,
            "user_settings_and_memory": "not loaded (--setting-sources '')" if args.tool == "claude" else "not controlled",
        },
        "system_prompt_caveat": SYSTEM_PROMPT_CAVEAT,
        "deviations": [],
        "prompt_file": Path(args.prompt).name,
        "prompt_sha256": sha256(prompt),
    }
    if args.tool == "codex":
        record["isolation"]["tools_off"] = False
        record["deviations"].append("codex exec has no tools-off switch; read-only sandbox in an empty directory instead")
    finish(args, record, answer, raw)
    return 0


def cmd_subagent(args: argparse.Namespace) -> int:
    logs = Path.home() / ".gemini/antigravity/brain" / args.conversation_id / ".system_generated/logs"
    path = logs / "transcript_full.jsonl"
    if not path.exists():
        path = logs / "transcript.jsonl"
    reply, other = None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        step = json.loads(line)
        for call in step.get("tool_calls") or []:
            if call.get("name") == "send_message":
                reply = (call.get("args") or {}).get("Message")
            else:
                other.append(call.get("name"))
    if reply is None:
        raise RuntimeError(f"no send_message reply found in {path}")
    prompt = Path(args.prompt).read_text(encoding="utf-8")
    record = {
        "family": args.family,
        "route": "subagent",
        "tool": "antigravity subagent (research type)",
        "tool_version": "not exposed",
        "model": args.model_note or "not exposed in the transcript",
        "effort": "not exposed",
        "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "isolation": {
            "empty_cwd": False,
            "tools_off": False,
            "read_only": True,
            "tool_calls_other_than_reply": len(other),
            "tool_names_other_than_reply": sorted(set(n for n in other if n)),
        },
        "system_prompt_caveat": SYSTEM_PROMPT_CAVEAT,
        "deviations": [
            "the subagent had read-only file and search tools and the workspace available; it was told not to use them, "
            f"and its transcript shows {len(other)} tool call(s) other than the reply",
            *args.deviation,
        ],
        "conversation_id": args.conversation_id,
        "prompt_file": Path(args.prompt).name,
        "prompt_sha256": sha256(prompt),
    }
    finish(args, record, reply, json.dumps({"transcript": str(path).replace(str(Path.home()), "~"), "reply": reply}, ensure_ascii=False))
    return 1 if other else 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="mode", required=True)
    c = sub.add_parser("cli")
    c.add_argument("tool", choices=["claude", "codex"])
    c.add_argument("prompt")
    c.add_argument("--model")
    c.add_argument("--effort")
    s = sub.add_parser("subagent")
    s.add_argument("conversation_id")
    s.add_argument("--family", required=True, choices=["gemini", "claude", "openai"])
    s.add_argument("--prompt", required=True)
    s.add_argument("--model-note")
    s.add_argument("--deviation", action="append", default=[], help="an extra deviation to record (repeatable)")
    for x in (c, s):
        x.add_argument("--run-json", required=True)
        x.add_argument("--out")
        x.add_argument("--extract", choices=["csv"])
    args = p.parse_args(argv)
    try:
        return cmd_cli(args) if args.mode == "cli" else cmd_subagent(args)
    except (RuntimeError, ValueError, subprocess.TimeoutExpired, OSError) as e:
        print(f"run_rater: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
