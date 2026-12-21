"""Thin runner for one fresh-session rater call, with a run record (format of tools/run_rater.py).

Adds the Antigravity CLI (`agy`) as a route, which run_rater.py does not have, without
editing run_rater.py (another branch is changing it). Each call runs in a new empty
directory with only the prompt. Claude and Codex go through run_rater's own runners.
"""
import json, re, subprocess, sys, tempfile, hashlib, time, threading
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "tools"))
import run_rater as rr

AGY_MODELS = {"carbon": "Gemini Carbon (High)", "neon": "Gemini Neon (High)", "neon-x": "Gemini Neon (XHigh)"}
_versions = {}
_lock = threading.Lock()

def version(tool):
    with _lock:
        if tool not in _versions:
            _versions[tool] = rr.tool_version(tool)
    return _versions[tool]

def run_agy(prompt, cwd, model_key):
    cmd = ["agy", "--model", AGY_MODELS[model_key], "--sandbox", "--output-format", "text", "-p", prompt]
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=rr.TIMEOUT_S)
    if res.returncode != 0 or not res.stdout.strip():
        raise RuntimeError(f"agy failed (exit {res.returncode}): {(res.stderr or res.stdout)[:300]}")
    return res.stdout.strip(), AGY_MODELS[model_key], res.stdout + "\n--stderr--\n" + res.stderr

def run_free(prompt, model="free"):
    """strata-models' free group through its chat endpoint (the service picks the model; it is recorded)."""
    import urllib.request
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": 8192}).encode()
    req = urllib.request.Request("http://127.0.0.1:8366/v1/chat/completions", data=body, method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=rr.TIMEOUT_S) as resp:
        raw = resp.read().decode()
    d = json.loads(raw)
    txt = (d.get("choices") or [{}])[0].get("message", {}).get("content")
    if not txt or not txt.strip(): raise RuntimeError("empty answer: " + raw[:200])
    return txt.strip(), "strata-models free group: " + d.get("strata", {}).get("model", d.get("model", "?")), raw

API_MODELS = {"gneon": "gemini-4-neon", "gcarbon": "gemini-4-carbon"}

def run_gemini_api(prompt, model, attempts=6):
    """Gemini API, paid key (Jonathan, 2026-12-14): generateContent with only the prompt; no system instruction, tools or files."""
    import urllib.request, urllib.error
    key = rr.read_key("GEMINI_API_KEY")
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    for n in range(attempts):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body, method="POST",
                                     headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=rr.TIMEOUT_S) as resp:
                raw = resp.read().decode()
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or n == attempts - 1: raise RuntimeError(f"gemini api HTTP {e.code}")
            time.sleep(20 * (n + 1))
    d = json.loads(raw)
    parts = d["candidates"][0]["content"]["parts"]
    txt = "".join(p.get("text", "") for p in parts if not p.get("thought"))
    if not txt.strip(): raise RuntimeError("empty answer")
    return txt.strip(), d.get("modelVersion", model), raw

def call(reader, prompt, attempts=3):
    """reader: claude | claude-opus | openai | opencode | free | gneon | gcarbon (Gemini API) | carbon | neon | neon-x (agy). Returns (answer, record_fields)."""
    last = None
    for n in range(attempts):
        try:
            with tempfile.TemporaryDirectory(prefix="rater-") as tmp:
                cwd = Path(tmp)
                if reader == "claude":
                    ans, model, raw = rr.run_claude(prompt, cwd, "claude-sonnet-5-5", None); tool = "claude"; fam = "claude"
                elif reader == "claude-opus":
                    ans, model, raw = rr.run_claude(prompt, cwd, "claude-opus-5-5", None); tool = "claude"; fam = "claude"
                elif reader == "openai":
                    ans, model, raw = rr.run_codex(prompt, cwd, None, None); tool = "codex"; fam = "openai"
                elif reader == "opencode":
                    ans, model, raw = run_free(prompt, "iceman-contributor-free-opencode-api"); tool = "strata-models"; fam = "opencode"
                elif reader == "free":
                    ans, model, raw = run_free(prompt); tool = "strata-models"; fam = "other-free"
                elif reader in API_MODELS:
                    ans, model, raw = run_gemini_api(prompt, API_MODELS[reader]); tool = "gemini-api"; fam = "gemini"
                else:
                    ans, model, raw = run_agy(prompt, cwd, reader); tool = "agy"; fam = "gemini"
            rec = {"family": fam, "route": "api (strata-models chat)" if tool == "strata-models" else "api (generateContent)" if tool == "gemini-api" else "cli", "tool": tool, "tool_version": "n/a" if tool in ("strata-models", "gemini-api") else version(tool), "model": model,
                   "effort": "API default" if tool == "gemini-api" else "High (set in model name)" if tool == "agy" else ("service default" if tool == "strata-models" else "unset (CLI default)"),
                   "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
                   "isolation": {"empty_cwd": True, "tools_off": tool in ("claude", "strata-models", "gemini-api"), "read_only": True,
                                 "user_settings_and_memory": {"strata-models": "none: an API call with the prompt only", "claude": "not loaded (--setting-sources '')",
                                    "codex": "user config ignored; ~/.codex/AGENTS.md still loaded",
                                    "gemini-api": "none: generateContent with only the prompt", "agy": "not switched off (agy has no such flag); --sandbox, new empty directory"}[tool]},
                   "system_prompt_caveat": rr.SYSTEM_PROMPT_CAVEAT,
                   "deviations": [] if tool in ("claude", "strata-models", "gemini-api") else (
                        ["tools_off: codex exec has no tools-off switch; read-only sandbox in an empty directory instead",
                         "user_settings_and_memory: ~/.codex/AGENTS.md is still loaded"] if tool == "codex" else
                        ["tools_off: agy has no tools-off switch; --sandbox in a new empty directory instead",
                         "user_settings_and_memory: agy's own settings and memory cannot be switched off"]),
                   "prompt_sha256": rr.sha256(prompt)}
            return ans, rec, raw
        except Exception as e:  # retry transient failures
            last = e; time.sleep(3 * (n + 1))
    raise last

def save(dirpath, stem, prompt, ans, rec, raw):
    d = Path(dirpath); d.mkdir(parents=True, exist_ok=True)
    (d / f"{stem}.prompt.md").write_text(prompt, encoding="utf-8")
    (d / f"{stem}.answer.md").write_text(ans + "\n", encoding="utf-8")
    (d / f"{stem}.raw.txt").write_text(raw, encoding="utf-8")
    rec = dict(rec, prompt_file=f"{stem}.prompt.md", answer_file=f"{stem}.answer.md",
               answer_sha256=rr.sha256((d / f"{stem}.answer.md").read_text(encoding="utf-8")), raw_file=f"{stem}.raw.txt")
    (d / f"{stem}.json").write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
