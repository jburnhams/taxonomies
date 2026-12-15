#!/usr/bin/env python3
"""Run one rater the M6 way and record how it was run (method v1.1 M6, proposed M10).

A rater called through a vendor's agent CLI is run in a new empty directory, read-only,
with tools off, the prompt as the only input, and no user-level settings or memory
loaded where the CLI allows. The run is recorded in a JSON file (CLI and version, model,
effort, date, isolation, prompt and answer hashes) that `tools/check_round.py` reads, so a
report cannot name a model the run did not use, or leave out how it was isolated.

What a CLI cannot switch off is recorded as a deviation, not hidden. The CLI's own
built-in system prompt cannot be removed (M6). The Codex CLI still loads the user's
~/.codex/AGENTS.md after `--ignore-user-config`; no supported switch removes it.

Usage:
  python3 tools/run_rater.py cli claude PROMPT --run-json RUN.json [--out ANSWER] [--extract csv]
                             [--model M] [--effort E]
  python3 tools/run_rater.py cli codex  PROMPT --run-json RUN.json [--out ANSWER] [--extract csv]
                             [--model M] [--effort E]
  python3 tools/run_rater.py cli opencode PROMPT --family F --model PROVIDER/MODEL --run-json RUN.json
                             [--out ANSWER] [--extract csv]
  python3 tools/run_rater.py api gemini PROMPT --run-json RUN.json [--out ANSWER] [--extract csv]
                             [--model M] [--paid]
  python3 tools/run_rater.py api strata-models PROMPT --family F --model KEY --run-json RUN.json
                             [--out ANSWER] [--extract csv]
  python3 tools/run_rater.py subagent CONVERSATION_ID --family gemini --prompt PROMPT
                             --run-json RUN.json [--out ANSWER] [--extract csv] [--model-note TEXT]
                             [--deviation TEXT ...]

`cli` writes the raw output next to RUN.json as soon as the rater returns (before any
extraction, so a paid answer is never lost), then the answer text (or, with --extract csv,
only its `id,...` rows) to --out. `subagent` reads a finished Antigravity subagent's
transcript, takes the message it sent back as the answer, and saves a redacted copy of its
tool-call history (`RUN.transcript.json`: step, tool name and the reply, no other
arguments) so the recorded count of tool calls other than that reply can be checked by
anyone. The model id is not in the transcript, so say what is known with --model-note.
Paths in the record are as given on the command line: run from the round's directory.

`api gemini` calls Google AI Studio's generateContent with only the prompt: no system
instruction, no tools, no files, no memory, default sampling. That is cleaner isolation than any
CLI gives. By default it uses the free-tier key (GEMINI_FREE_API_KEY, from the environment or from
~/.config/strata-models/secrets.env, where strata-models documents it). `--paid` uses the paid
GEMINI_API_KEY instead, only when the owner has said so: its spend is tracked in strata-models'
ledger, which does not see a direct call, so keep such runs few and say how many were made.
The key is read, used in a request header and never printed or stored.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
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
    cmd = [
        "codex", "exec", "--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral",
        "--ignore-user-config", "--ignore-rules", "-c", "project_doc_max_bytes=0", "-c", 'web_search="disabled"',
        "-C", str(cwd), "-o", str(out_file),
    ]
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


def run_opencode(prompt: str, cwd: Path, model: str | None, effort: str | None) -> tuple[str, str, str]:
    """OpenCode (its Go plan and free models): `opencode run --agent plan` in an empty folder, prompt on stdin, the answer from the
    text events of the JSON stream. `plan` is its read-only agent; the CLI has no reasoning-effort switch, so `effort` is refused."""
    if not model:
        raise RuntimeError("opencode needs --model PROVIDER/MODEL (opencode models lists them)")
    if effort:
        raise RuntimeError("opencode run has no reasoning-effort switch; pick a model variant in --model (provider/model#variant)")
    cmd = ["opencode", "run", "--archived", "--format", "json", "--agent", "plan", "-m", model]
    res = subprocess.run(cmd, input=prompt, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT_S)
    events: list[dict] = []
    for line in res.stdout.splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(e, dict):
            events.append(e)
    parts = [e["part"] for e in events if isinstance(e.get("part"), dict)]
    # The plan agent is read-only by its name alone, which a user's config could change: a rater that used any tool is refused.
    tools = sorted({str(x.get("tool") or x.get("type")) for x in parts if x.get("type") in ("tool", "tool-call", "tool_use")})
    if tools:
        raise RuntimeError(f"the opencode rater used tools ({', '.join(tools)}); a rater must answer from the prompt alone (M6)")
    text = "".join(str(x.get("text") or "") for x in parts if x.get("type") == "text")
    if res.returncode != 0 or not text.strip():
        raise RuntimeError(f"opencode failed (exit {res.returncode}): {(res.stderr or res.stdout).strip()[-300:]}")
    return text, model, res.stdout


SECRETS_ENV = Path.home() / ".config/strata-models/secrets.env"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
GEMINI_DEFAULT_MODEL = "gemini-3.8-flash"


def read_key(name: str, env_file: Path = SECRETS_ENV) -> str:
    """The key's value from the environment, else from strata-models' secrets file; never printed."""
    if os.environ.get(name):
        return os.environ[name]
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            k, _, v = line.partition("=")
            if k.strip() == name and v.strip():
                return v.strip().strip("'\"")
    raise RuntimeError(f"{name} is in neither the environment nor {env_file}")


def run_gemini_api(prompt: str, model: str, key: str, attempts: int = 6) -> tuple[str, str, str]:
    """One generateContent call with only the prompt. The free tier answers 429/503 now and then: retry."""
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
    last = ""
    for n in range(1, attempts + 1):
        req = urllib.request.Request(GEMINI_URL.format(model=model), data=body, method="POST",
                                     headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
                raw = resp.read().decode("utf-8")
            break
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}"
            if e.code not in (429, 500, 503) or n == attempts:
                raise RuntimeError(f"gemini api failed: {last}") from e
        except urllib.error.URLError as e:
            last = f"network: {e.reason}"
            if n == attempts:
                raise RuntimeError(f"gemini api failed: {last}") from e
        time.sleep(10 * n)
    data = json.loads(raw)
    cands = data.get("candidates") or []
    parts = (cands[0].get("content", {}).get("parts") if cands else None) or []
    text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
    if not text.strip():
        raise RuntimeError(f"gemini api returned no text (finish: {cands[0].get('finishReason') if cands else 'no candidates'})")
    return text, data.get("modelVersion") or model, raw


STRATA_MODELS_URL = "http://127.0.0.1:8366"


def run_strata_models(prompt: str, model: str, base: str, max_tokens: int, app: str = "taxonomies") -> tuple[str, str, str]:
    """A `text` job on the strata-models service (its OpenCode Go and free models, among others): queued with the prompt and a `max_tokens`
    cap as its params, polled until it finishes. The service keeps the plan's usage windows and the budgets, so this is the way to reach
    OpenCode Go. An answer the model stopped short of (its finish reason is a length cut) is refused, not kept as a partial one."""
    def call(method: str, path: str, body: dict | None = None) -> dict:
        req = urllib.request.Request(base + path, method=method, headers={"Content-Type": "application/json"},
                                     data=None if body is None else json.dumps(body).encode("utf-8"))
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"strata-models at {base}: HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}") from e
        except urllib.error.URLError as e:
            raise RuntimeError(f"strata-models at {base}: {e}") from e
    job = call("POST", "/api/jobs", {"role": "text", "params": {"prompt": prompt, "max_tokens": max_tokens}, "app": app, "model": model})
    deadline = time.monotonic() + 3600
    while job.get("status") in ("queued", "running"):
        if time.monotonic() > deadline:
            raise RuntimeError(f"strata-models job {job.get('id')} was still {job.get('status')} after an hour")
        job = call("GET", f"/api/jobs/{int(job['id'])}?wait=30")
    result = job.get("result") or {}
    text = result.get("text") if isinstance(result, dict) else None
    if job.get("status") != "done" or not isinstance(text, str) or not text.strip():
        raise RuntimeError(f"strata-models job {job.get('id')} {job.get('status')}: {job.get('error') or 'no text'}")
    finish = str(result.get("finish") or "")
    if finish.upper() in ("MAX_TOKENS", "LENGTH", "MAX_OUTPUT_TOKENS"):
        raise RuntimeError(f"strata-models job {job['id']} stopped at the {max_tokens}-token cap (finish {finish}); raise --max-tokens")
    return text, f"{model} (job {job['id']})", json.dumps(job)


def save_raw(run_json: Path, raw: str) -> None:
    run_json.parent.mkdir(parents=True, exist_ok=True)
    run_json.with_suffix(".raw.txt").write_text(raw, encoding="utf-8")


def finish(args: argparse.Namespace, record: dict, answer: str) -> None:
    """Write the answer and the record. The raw output is already on disk, so a failure here loses nothing."""
    run_json = Path(args.run_json)
    if args.extract == "csv":
        try:
            answer = extract_csv(answer)
        except ValueError as e:
            raise ValueError(f"{e}; the raw output is kept at {run_json.with_suffix('.raw.txt')}") from e
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(answer if answer.endswith("\n") else answer + "\n", encoding="utf-8")
        record["answer_file"] = args.out
        record["answer_sha256"] = sha256(out.read_text(encoding="utf-8"))
    record["raw_file"] = run_json.with_suffix(".raw.txt").name
    run_json.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"recorded {run_json} ({record['family']}, {record['model']})")


def cmd_cli(args: argparse.Namespace) -> int:
    prompt = Path(args.prompt).read_text(encoding="utf-8")
    if args.family and args.tool != "opencode":
        raise ValueError(f"--family is for the opencode route (it serves every family's models); {args.tool} is one family's own CLI")
    runner = {"claude": run_claude, "codex": run_codex, "opencode": run_opencode}[args.tool]
    if args.tool == "opencode" and not args.family:
        raise ValueError("opencode serves models of every family: say whose with --family claude, openai or gemini")
    version = tool_version(args.tool)  # before the paid call, so a metadata failure cannot lose an answer
    with tempfile.TemporaryDirectory(prefix="rater-") as tmp:
        cwd = Path(tmp)
        assert not any(cwd.iterdir()), "the working directory must start empty"
        answer, model, raw = runner(prompt, cwd, args.model, args.effort)
    save_raw(Path(args.run_json), raw)
    claude = args.tool == "claude"
    opencode = args.tool == "opencode"
    reported = re.search(r"^reasoning effort:\s*(\S+)", raw, re.M)  # codex prints it; claude does not
    record = {
        "family": args.family if opencode else ("claude" if claude else "openai"),
        "route": "cli",
        "tool": args.tool,
        "tool_version": version,
        "model": model,
        "effort": args.effort or (f"{reported.group(1)} (reported by the CLI)" if reported else "unset (CLI default)"),
        "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "isolation": {
            "empty_cwd": True,
            "tools_off": claude,
            "read_only": True,
            "user_settings_and_memory": "not loaded (--setting-sources '')" if claude else (
                "not disabled: opencode has no switch for its user config or rules; run in an empty folder with its read-only plan agent, "
                "and refused if its events show any tool used"
                if opencode else
                "user config ignored (--ignore-user-config, --ignore-rules, project_doc_max_bytes=0); "
                "~/.codex/AGENTS.md is still loaded"
            ),
        },
        "system_prompt_caveat": SYSTEM_PROMPT_CAVEAT,
        "deviations": [] if claude else ([
            "route: the model is reached through OpenCode (Go plan), not its vendor's own CLI (method M4 names codex exec and agy -p)",
            "tools_off: `opencode run` has no tools-off switch; its read-only plan agent in an empty directory instead",
            "user_settings_and_memory: opencode's own config and rules are not switched off (none refer to this repo)",
        ] if opencode else [
            "tools_off: codex exec has no tools-off switch; a read-only sandbox in an empty directory instead",
            "user_settings_and_memory: no supported switch removes the user's ~/.codex/AGENTS.md "
            "(a probe on 2026-12-03 showed the reader answering from it); its content is about repo workflow",
        ]),
        "prompt_file": args.prompt,
        "prompt_sha256": sha256(prompt),
    }
    finish(args, record, answer)
    return 0


def cmd_api(args: argparse.Namespace) -> int:
    prompt = Path(args.prompt).read_text(encoding="utf-8")
    if args.provider == "strata-models":
        if args.paid:
            raise ValueError("--paid is for the gemini route; strata-models picks its own keys")
        args.url = args.url or STRATA_MODELS_URL
        args.max_tokens = args.max_tokens or 64000
        return cmd_strata_models(args, prompt)
    if args.family or args.url or args.max_tokens:
        raise ValueError("--family, --url and --max-tokens are for the strata-models route; the gemini route takes --model and --paid")
    key_name = "GEMINI_API_KEY" if args.paid else "GEMINI_FREE_API_KEY"
    key = read_key(key_name)
    answer, model, raw = run_gemini_api(prompt, args.model or GEMINI_DEFAULT_MODEL, key)
    save_raw(Path(args.run_json), raw)  # the response carries no credential
    record = {
        "family": "gemini",
        "route": "api",
        "tool": "Google AI Studio generateContent (v1beta)",
        "tool_version": "v1beta",
        "model": model,
        "effort": "default (no thinking or sampling settings sent)",
        "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "isolation": {
            "empty_cwd": True,
            "tools_off": True,
            "read_only": True,
            "user_settings_and_memory": "not loaded (an API call carries only the prompt)",
        },
        "system_prompt_caveat": "No system instruction was sent; the model's own training is the only thing behind the prompt.",
        "deviations": [],
        "credential": ("GEMINI_API_KEY (paid; used with the owner's permission; a direct call, so not in "
                       "strata-models' spend ledger)" if args.paid else "GEMINI_FREE_API_KEY (free tier; the paid key was not used)"),
        "prompt_file": args.prompt,
        "prompt_sha256": sha256(prompt),
    }
    finish(args, record, answer)
    return 0


def cmd_strata_models(args: argparse.Namespace, prompt: str) -> int:
    if not (args.family and args.model):
        raise ValueError("strata-models needs --family (whose model it is) and --model (its key: GET /api/roles/text/models)")
    answer, model, raw = run_strata_models(prompt, args.model, args.url, args.max_tokens)
    save_raw(Path(args.run_json), raw)
    record = {
        "family": args.family,
        "route": "api",
        "tool": f"strata-models POST /api/jobs, role text ({args.url})",
        "tool_version": "service on the home server",
        "model": model,
        "effort": "default (the model's own; no sampling settings sent)",
        "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "isolation": {
            "empty_cwd": True,
            "tools_off": True,
            "read_only": True,
            "user_settings_and_memory": "not loaded (a text job carries only the prompt)",
        },
        "max_tokens": args.max_tokens,
        "system_prompt_caveat": "No system prompt was sent by this tool; the model's provider may add its own.",
        "deviations": [
            "route: reached through strata-models' queue (its OpenCode Go plan windows and budgets), not the vendor's own CLI"
        ],
        "prompt_file": args.prompt,
        "prompt_sha256": sha256(prompt),
    }
    finish(args, record, answer)
    return 0


def cmd_subagent(args: argparse.Namespace) -> int:
    logs = Path.home() / ".gemini/antigravity/brain" / args.conversation_id / ".system_generated/logs"
    path = logs / "transcript_full.jsonl"
    if not path.exists():
        path = logs / "transcript.jsonl"
    reply, steps = None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        step = json.loads(line)
        calls = []
        for call in step.get("tool_calls") or []:
            name = call.get("name")
            if name == "send_message":
                reply = (call.get("args") or {}).get("Message")
                calls.append({"name": name, "message": reply})
            else:
                calls.append({"name": name, "arguments": sorted(call.get("args") or {})})
        if calls:
            steps.append({"step_index": step.get("step_index"), "tool_calls": calls})
    if reply is None:
        raise RuntimeError(f"no send_message reply found in {path.name}")
    other = [c["name"] for s in steps for c in s["tool_calls"] if c["name"] != "send_message"]
    run_json = Path(args.run_json)
    save_raw(run_json, json.dumps({"reply": reply}, ensure_ascii=False))
    tr_text = json.dumps({"conversation_id": args.conversation_id, "source": path.name, "steps": steps},
                         indent=2, ensure_ascii=False) + "\n"
    tr_path = run_json.with_suffix(".transcript.json")
    tr_path.write_text(tr_text, encoding="utf-8")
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
            "tool_names_other_than_reply": sorted(set(other)),
        },
        "system_prompt_caveat": SYSTEM_PROMPT_CAVEAT,
        "deviations": [
            "empty_cwd, tools_off: the subagent had read-only file and search tools and the workspace available; it was "
            f"told not to use them, and its transcript shows {len(other)} tool call(s) other than the reply",
            *args.deviation,
        ],
        "transcript_file": tr_path.name,
        "transcript_sha256": sha256(tr_text),
        "conversation_id": args.conversation_id,
        "prompt_file": args.prompt,
        "prompt_sha256": sha256(prompt),
    }
    finish(args, record, reply)
    return 1 if other else 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="mode", required=True)
    c = sub.add_parser("cli")
    c.add_argument("tool", choices=["claude", "codex", "opencode"])
    c.add_argument("prompt")
    c.add_argument("--model")
    c.add_argument("--effort")
    c.add_argument("--family", choices=["claude", "openai", "gemini"], help="whose model it is (required for opencode)")
    a = sub.add_parser("api")
    a.add_argument("provider", choices=["gemini", "strata-models"])
    a.add_argument("prompt")
    a.add_argument("--model")
    a.add_argument("--paid", action="store_true", help="use the paid GEMINI_API_KEY (only with the owner's say-so)")
    a.add_argument("--family", help="strata-models: whose model it is (claude, openai, gemini, zhipu, ...)")
    a.add_argument("--url", help=f"strata-models' address (default {STRATA_MODELS_URL})")
    a.add_argument("--max-tokens", type=int, help="strata-models: the answer's token cap, thinking included (default 64000)")
    s = sub.add_parser("subagent")
    s.add_argument("conversation_id")
    s.add_argument("--family", required=True, choices=["gemini", "claude", "openai"])
    s.add_argument("--prompt", required=True)
    s.add_argument("--model-note")
    s.add_argument("--deviation", action="append", default=[], help="an extra deviation to record (repeatable)")
    for x in (c, a, s):
        x.add_argument("--run-json", required=True)
        x.add_argument("--out")
        x.add_argument("--extract", choices=["csv"])
    args = p.parse_args(argv)
    try:
        return {"cli": cmd_cli, "api": cmd_api, "subagent": cmd_subagent}[args.mode](args)
    except (RuntimeError, ValueError, subprocess.TimeoutExpired, OSError) as e:
        print(f"run_rater: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
