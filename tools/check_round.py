#!/usr/bin/env python3
"""Check a taxonomy round's evidence against its claims (proposed method v1.1 M10).

Reviews of the learning domain's stage 3 to 3d rounds kept finding the same thing: a
`results.md` saying more than the files under it showed. A pass claimed for two model
families where three are required, "zero leakage" where an item copied a glossary
sentence, a name test scored 6/6 where the readers' guesses missed the point, a run with
no model or isolation recorded, prompts regenerated from a glossary that had since
changed, an approved term revised without a retest. This tool reads a round's
`round.json` manifest and checks each of those mechanically, so the report cannot get
ahead of the evidence and a reviewer does not have to find it.

A round opts in by having `round.json`; rounds without one are legacy and skipped.

Usage:
  python3 tools/check_round.py domains/learning/rounds/stage3d-round-1 [--base origin/main]
  python3 tools/check_round.py --all [--base origin/main]
  python3 tools/check_round.py --stamp domains/learning/rounds/stage3d-round-1 [--restamp]

`--stamp` records, in the manifest, the version of each tested term (a hash of its
Definition, Scope and Aliases in the glossary) after checking that the definitions the
raters saw still match the glossary. Coverage for the glossary-diff warning counts only
while a term still has the stamped version, so a later revision is not hidden by an old round;
stamping a term whose version has changed is refused unless `--restamp` says it was retested.

Exit 1 if any manifest fails or the base ref does not exist. Warnings (a glossary term
changed or added with no round covering it) do not fail the check: they say what a
reviewer should ask. Manifest format: design/method-v1.1.md M10.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

LEAK_WORDS = 4  # an item sharing this many words in a row with the definitions shown to raters copies them (pre-fix stage 3d items: 5 at worst; clean items: 3)
MIN_ITEMS_T8 = 30
MIN_PER_VALUE = 5
MIN_FAMILIES_T8 = 3
SCORES = {"clear", "partial", "missed"}
DISPOSITIONS = {"kept", "kept-with-note", "rename-recommended", "renamed", "retest-pending"}
RUN_KEYS = {
    "family", "route", "tool", "tool_version", "model", "effort", "date_utc", "isolation",
    "system_prompt_caveat", "deviations", "prompt_file", "prompt_sha256",
}
ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Result:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    report: list[str] = field(default_factory=list)

    def err(self, msg: str) -> None:
        self.errors.append(msg)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_text(path.read_text(encoding="utf-8"))


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def norm(text: str) -> str:
    return " ".join(text.split())


def beside(shown: str, key: str, text: str, window: int) -> bool:
    """True if `text` occurs in `shown` with `key` just before it (a label or id and its own text, in any order of items)."""
    i = shown.find(norm(text))
    while i != -1:
        if key in shown[max(0, i - window):i]:
            return True
        i = shown.find(norm(text), i + 1)
    return False


def longest_shared_run(a: list[str], b: list[str]) -> int:
    """Length of the longest run of words that appears in both lists, in the same order."""
    best = 0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
        prev = cur
    return best


def load_json(path: Path, res: Result, what: str) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        res.err(f"{what}: cannot read {path.name}: {e}")
        return None


def check_run(rd: Path, run_rel: str, prompt_rel: str | None, res: Result, what: str) -> dict | None:
    """Validate one run record: its isolation (every unmet field disclosed), its prompt, and its transcript."""
    run = load_json(rd / run_rel, res, what)
    if run is None:
        return None
    missing = sorted(RUN_KEYS - set(run))
    if missing:
        res.err(f"{what}: run record {run_rel} lacks {', '.join(missing)}")
        return run
    iso, devs = run["isolation"], run["deviations"]
    if run["route"] in ("cli", "api"):
        if not (iso.get("empty_cwd") and iso.get("read_only")):
            res.err(f"{what}: {run_rel} is a {run['route'].upper()} run but was not in an empty, read-only directory (M6)")
        unmet = [k for k, ok in (
            ("tools_off", iso.get("tools_off")),
            ("user_settings_and_memory", str(iso.get("user_settings_and_memory", "")).startswith("not loaded")),
        ) if not ok]
    elif run["route"] == "subagent":
        unmet = ["empty_cwd", "tools_off"]
        if iso.get("tool_calls_other_than_reply") != 0:
            res.err(f"{what}: {run_rel} subagent made tool calls other than its reply: "
                    f"{iso.get('tool_names_other_than_reply')}")
        check_transcript(rd, run_rel, run, res, what)
    else:
        res.err(f"{what}: {run_rel} has unknown route {run['route']!r}")
        unmet = []
    for k in unmet:
        if not any(k in d for d in devs):
            res.err(f"{what}: {run_rel} did not meet isolation field `{k}` and does not name it in `deviations`")
    if prompt_rel is None:
        res.err(f"{what}: no saved prompt is named for {run_rel}, so its hash cannot be checked")
    else:
        pf = rd / prompt_rel
        if not pf.exists():
            res.err(f"{what}: prompt {prompt_rel} is missing")
        elif sha256_file(pf) != run["prompt_sha256"]:
            res.err(f"{what}: prompt {prompt_rel} has changed since {run_rel} ran (hash differs); "
                    "regenerating prompts from a changed glossary would put different words beside the same ratings")
    return run


def check_transcript(rd: Path, run_rel: str, run: dict, res: Result, what: str) -> None:
    """A subagent's tool-call count must be checkable from a transcript kept in the repo."""
    name = run.get("transcript_file")
    tp = (rd / run_rel).parent / name if name else None
    if tp is None or not tp.exists():
        res.err(f"{what}: {run_rel} is a subagent run with no saved transcript; its tool-call count cannot be checked")
        return
    if sha256_file(tp) != run.get("transcript_sha256"):
        res.err(f"{what}: transcript {name} has changed since {run_rel} recorded it")
    steps = json.loads(tp.read_text(encoding="utf-8")).get("steps", [])
    others = sum(1 for s in steps for c in s.get("tool_calls", []) if c.get("name") != "send_message")
    if others != run["isolation"].get("tool_calls_other_than_reply"):
        res.err(f"{what}: {run_rel} records {run['isolation'].get('tool_calls_other_than_reply')} other tool calls, "
                f"its transcript shows {others}")


def read_answers(path: Path, res: Result, what: str) -> dict[str, str]:
    rows = list(csv.reader(path.read_text(encoding="utf-8").splitlines()))
    out: dict[str, str] = {}
    for r in rows[1:]:
        if len(r) < 2:
            continue
        if r[0] in out:
            res.err(f"{what}: {path.name} answers item {r[0]} twice")
        out[r[0]] = r[1]
    return out


def check_agreement(rd: Path, chk: dict, res: Result, runs: list[dict], claims_t8: bool) -> float:
    """One classification check. Returns the longest copied run of words over its items."""
    cid, kind = chk["id"], chk["kind"]
    what = f"check {cid}"
    if kind not in {"facet-agreement", "supplementary"}:
        res.err(f"{what}: kind must be facet-agreement or supplementary")
        return 0
    with (rd / chk["items"]).open(encoding="utf-8", newline="") as f:
        items = list(csv.DictReader(f))
    ids = [r["id"] for r in items]
    if len(set(ids)) != len(ids):
        res.err(f"{what}: repeated item ids")
    gold = {r["id"]: r[chk["gold_column"]] for r in items}
    values = chk["values"]
    floor = chk.get("min_per_value", MIN_PER_VALUE)
    if kind == "facet-agreement":
        floor = max(floor, MIN_PER_VALUE)  # a manifest cannot lower the method's floor for a formal test (M3)
    counts = {v: sum(1 for g in gold.values() if g == v) for v in values}
    stray = sorted({g for g in gold.values() if g not in values})
    if stray:
        res.err(f"{what}: intended values not in `values`: {', '.join(stray)}")
    thin = [v for v, n in counts.items() if n < floor]
    if thin:
        res.err(f"{what}: values with fewer than {floor} items: {', '.join(thin)}")
    defs = load_json(rd / chk["definitions"], res, what) or {}
    src = words(" ".join(str(v) for v in defs.values()))
    worst, worst_id = 0, ""
    for r in items:
        n = longest_shared_run(words(r["text"]), src)
        if n > worst:
            worst, worst_id = n, r["id"]
    if worst >= LEAK_WORDS:
        res.err(f"{what}: item {worst_id} copies {worst} words in a row from the definitions raters saw (limit {LEAK_WORDS - 1})")
    answers: dict[str, dict[str, str]] = {}
    families: list[str] = []
    for rt in chk["raters"]:
        run = check_run(rd, rt["run"], rt["prompt"], res, what)
        if run is None or not (rd / rt["answers"]).exists():
            res.err(f"{what}: missing run or answers for {rt['run']}")
            continue
        runs.append(run)
        families.append(run["family"])
        pf = rd / rt["prompt"]
        if pf.exists():  # the files measured above are the files this reader was shown
            shown = norm(pf.read_text(encoding="utf-8"))
            lost = [r["id"] for r in items if not beside(shown, r["id"], r["text"], 24)]
            if lost:
                res.err(f"{what}: {rt['prompt']} does not show items {', '.join(lost[:4])} with their ids and text: "
                        f"{chk['items']} is not what this reader saw")
            gone = [k for k, v in defs.items() if not beside(shown, k, str(v), 60)]
            if gone:
                res.err(f"{what}: {rt['prompt']} does not show the frozen definition of {', '.join(gone)} under its label: "
                        f"{chk['definitions']} is not what this reader saw")
        ans = read_answers(rd / rt["answers"], res, what)
        if set(ans) != set(ids):
            res.err(f"{what}: {rt['answers']} does not answer exactly the items (missing {sorted(set(ids) - set(ans))[:3]}, extra {sorted(set(ans) - set(ids))[:3]})")
        # `Unsorted` is a legitimate answer (S6: nothing is forced into a value); it is counted as disagreement with the
        # intended value, but is not an error. Items are never intended to be Unsorted, so it is not a value to be sampled.
        bad = sorted({a for a in ans.values() if a not in values and a != "Unsorted"})
        if bad:
            res.err(f"{what}: {rt['answers']} uses labels outside `values`: {', '.join(bad)}")
        h = run.get("answer_sha256")
        if h and h != sha256_file(rd / rt["answers"]):
            res.err(f"{what}: {rt['answers']} has changed since {rt['run']} recorded it")
        answers[run["family"]] = ans
    if len(set(families)) != len(families):
        res.err(f"{what}: two raters from the same model family; T8 needs different families")
    fams = len(set(families))
    unanimous = sum(1 for i in ids if len({a.get(i) for a in answers.values()}) == 1)
    acc = {f: sum(1 for i in ids if a.get(i) == gold[i]) for f, a in answers.items()}
    if kind == "facet-agreement":
        if fams < MIN_FAMILIES_T8:
            res.err(f"{what}: a facet agreement test needs {MIN_FAMILIES_T8} model families, has {fams}")
        if len(items) < MIN_ITEMS_T8:
            res.err(f"{what}: a facet agreement test needs {MIN_ITEMS_T8} items, has {len(items)}")
    elif claims_t8 is False and fams < 2:
        res.err(f"{what}: even a supplementary check needs two model families")
    res.report.append(
        f"check {cid} ({kind}): {len(items)} items, {fams} families, unanimous {unanimous}/{len(ids)}, "
        f"matching intended {acc}, longest copied run {worst} words"
    )
    return worst


def check_reader(rd: Path, r: dict, res: Result, runs: list[dict], what: str) -> dict | None:
    """One name-test reading: a recorded run, a saved prompt and answer, and a guess taken from that answer."""
    run = check_run(rd, r.get("run", ""), r.get("prompt"), res, what)
    if run is None:
        return None
    runs.append(run)
    if r.get("score") not in SCORES or not r.get("why") or not r.get("guess"):
        res.err(f"{what}: each reader needs `guess`, `score` ({'/'.join(sorted(SCORES))}) and `why`")
    ap = r.get("answers")
    if not ap or not (rd / ap).exists():
        res.err(f"{what}: reader {r.get('run')} has no saved answer file (`answers`)")
    else:
        if run.get("answer_sha256") and run["answer_sha256"] != sha256_file(rd / ap):
            res.err(f"{what}: {ap} has changed since {r['run']} recorded it")
        if r.get("guess") and norm(r["guess"]) not in norm((rd / ap).read_text(encoding="utf-8")):
            res.err(f"{what}: the guess recorded for {r['run']} is not in {ap}")
    if not isinstance(r.get("rubric_blind"), bool):
        res.err(f"{what}: reader {r.get('run')} needs `rubric_blind` (was the key_idea written before this guess was read?)")
    elif r["rubric_blind"] is False and not r.get("supplementary"):
        res.err(f"{what}: reader {r.get('run')} was scored without a pre-written key_idea, so it can only be `supplementary`")
    if r.get("supplementary") and not r.get("supplementary_reason"):
        res.err(f"{what}: a supplementary reading needs a `supplementary_reason`")
    return run


def check_t9(rd: Path, manifest: dict, res: Result, runs: list[dict]) -> tuple[int, int]:
    """Every label gets readers from two families, a rubric set beforehand, and an honest disposition.

    A reading marked `supplementary` (one that broke the one-label-per-session rule, say) is kept as
    evidence but counts neither toward the score nor toward the two families.
    """
    t9 = manifest.get("t9")
    if not t9:
        res.err("t9: the manifest has no `t9` section")
        return 0, 0
    if not manifest.get("t9_meta", {}).get("scored_by"):
        res.err("t9_meta: needs `scored_by` (who scored the guesses; a score is a judgement, which the tool records but cannot check)")
    wanted = set(manifest.get("terms", [])) | set(manifest.get("revised_terms", []))
    got = {e.get("term") for e in t9}
    if wanted - got:
        res.err(f"t9: no name test for {', '.join(sorted(wanted - got))} (new and revised terms are all tested, M8)")
    clear = total = 0
    for entry, single in [*((e, True) for e in t9), *((e, False) for e in manifest.get("contrastive", []))]:
        label = entry.get("label") or " / ".join(entry.get("labels", []))
        what = f"t9 `{label}`" if single else f"contrastive `{label}`"
        if not entry.get("key_idea"):
            res.err(f"{what}: no key_idea; the rubric is written before the guesses are read")
        fams: set[str] = set()
        scores: list[str] = []
        for r in entry.get("readers", []):
            run = check_reader(rd, r, res, runs, what)
            if run is None or r.get("supplementary"):
                continue
            fams.add(run["family"])
            scores.append(r.get("score", ""))
        if len(fams) < 2:
            msg = f"{what}: counted readers come from {len(fams)} model famil{'y' if len(fams) == 1 else 'ies'}; needs two"
            if not single and entry.get("pending"):
                res.warnings.append(f"{msg} (pending: {entry['pending']})")
            else:
                res.err(msg)
        if single:
            clear += scores.count("clear")
            total += len(scores)
        if scores and scores.count("clear") < len(scores):
            if entry.get("disposition") not in DISPOSITIONS - {"kept"} or not entry.get("disposition_note"):
                res.err(f"{what}: not every reader was clear, so it needs a `disposition` "
                        f"({', '.join(sorted(DISPOSITIONS - {'kept'}))}) and a `disposition_note`")
        elif entry.get("disposition") not in {None, "kept"}:
            res.err(f"{what}: every reader was clear but disposition is {entry.get('disposition')!r}")
    return clear, total


def check_round(rd: Path) -> Result:
    res = Result()
    manifest = load_json(rd / "round.json", res, "manifest")
    if manifest is None:
        return res
    claims_t8 = bool(manifest.get("claims", {}).get("t8"))
    runs: list[dict] = []
    worst = 0.0
    formal = 0
    for chk in manifest.get("checks", []):
        worst = max(worst, check_agreement(rd, chk, res, runs, claims_t8))
        formal += chk.get("kind") == "facet-agreement"
    if claims_t8 and not formal:
        res.err("claims.t8 is true but no check is a facet-agreement test")
    clear, total = check_t9(rd, manifest, res, runs)
    res.report.append(f"t9: clear {clear}/{total} counted single-label readings")
    versions = manifest.get("term_versions", {})
    for t in sorted(set(manifest.get("terms", [])) | set(manifest.get("revised_terms", []))):
        if t not in versions:
            res.err(f"term_versions: `{t}` has no stamped version (run `check_round.py --stamp`)")
    results = rd / "results.md"
    if not results.exists():
        res.err("results.md is missing")
        return res
    text = results.read_text(encoding="utf-8")
    m = re.search(r"T9 clear:\s*(\d+)/(\d+)", text)
    if not m:
        res.err("results.md must state the name-test score as `T9 clear: N/M` (N clear readings of M)")
    elif (int(m.group(1)), int(m.group(2))) != (clear, total):
        res.err(f"results.md says T9 clear: {m.group(1)}/{m.group(2)} but the manifest's scores give {clear}/{total}")
    if re.search(r"zero[- ]leakage|no leakage|leak-free", text, re.I):
        res.err("results.md claims no leakage; a word-overlap check shows copying, not its absence (an item can "
                "cue its label in other words), so report the measured longest copied run instead")
    if not claims_t8 and re.search(r"\b(T8|J23)\b[^\n]*\bPass", text):
        res.err("results.md reports T8/J23 as passed but the manifest does not claim T8")
    unique = {(r["route"], r["family"], r["model"], r["tool"], r["tool_version"]): r for r in runs}
    for run in unique.values():
        key = run["model"] if run["route"] in ("cli", "api") else run["tool"]
        if key not in text:
            res.err(f"results.md does not state the {run['family']} run's {'model' if run['route'] in ('cli', 'api') else 'tool'}: {key!r}")
        if run["route"] == "cli" and run["tool_version"] not in text:
            res.err(f"results.md does not state the CLI version {run['tool_version']!r}")
    if unique and "system prompt" not in text.lower():
        res.err("results.md must say the CLI's own system prompt could not be removed (M6)")
    return res


def parse_terms(text: str) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n(.*?)(?=^### |^## |\Z)", text, re.M | re.S):
        out[m.group(2)] = dict(re.findall(r"^- \*\*([^*]+)\*\*: (.*)$", m.group(3), re.M))
    return out


def term_version(fields: dict[str, str]) -> str:
    """What a term means, for retest purposes: its definition, scope and aliases."""
    return sha256_text("\n".join(fields.get(k, "") for k in ("Definition", "Scope", "Aliases")))[:16]


def glossary_terms(domain: str) -> dict[str, dict[str, str]]:
    g = ROOT / "domains" / domain / "glossary.md"
    return parse_terms(g.read_text(encoding="utf-8")) if g.exists() else {}


def base_exists(base: str) -> bool:
    return subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"], cwd=ROOT,
                          capture_output=True).returncode == 0


def glossary_changes(base: str) -> tuple[set[tuple[str, str]], set[tuple[str, str]]]:
    """(domain, term) pairs added, and approved terms whose meaning changed, since `base`.
    A glossary absent at `base` is a new domain: all its terms are added."""
    added: set[tuple[str, str]] = set()
    revised: set[tuple[str, str]] = set()
    for g in sorted((ROOT / "domains").glob("*/glossary.md")):
        domain = g.parent.name
        rel = g.relative_to(ROOT).as_posix()
        old = subprocess.run(["git", "show", f"{base}:{rel}"], cwd=ROOT, capture_output=True, text=True)
        before = parse_terms(old.stdout) if old.returncode == 0 else {}
        for tid, f in parse_terms(g.read_text(encoding="utf-8")).items():
            if tid not in before:
                added.add((domain, tid))
            elif before[tid].get("Status") == "approved" and term_version(before[tid]) != term_version(f):
                revised.add((domain, tid))
    return added, revised


def covered_terms() -> set[tuple[str, str]]:
    """(domain, term) pairs a manifest has tested at the version the glossary still has."""
    out: set[tuple[str, str]] = set()
    for mf in ROOT.glob("domains/*/rounds/*/round.json"):
        try:
            m = json.loads(mf.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        domain = m.get("domain", mf.parts[-4])
        now = glossary_terms(domain)
        for t, v in m.get("term_versions", {}).items():
            if t in now and term_version(now[t]) == v:
                out.add((domain, t))
    return out


def stamp(rd: Path, restamp: bool = False) -> int:
    """Record each tested term's version, after checking the raters saw today's definitions.

    A term that already has a stamped version which differs from today's has changed since it was
    tested (an alias change, say, which the frozen definitions do not show). Stamping again would
    make the old round cover a change no reader tested, so it is refused unless `restamp` says the
    evidence was renewed."""
    mf = rd / "round.json"
    m = json.loads(mf.read_text(encoding="utf-8"))
    domain = m["domain"]
    now = glossary_terms(domain)
    terms = sorted(set(m.get("terms", [])) | set(m.get("revised_terms", [])))
    bad = [t for t in terms if t not in now]
    if bad:
        print(f"ERROR: not in domains/{domain}/glossary.md: {', '.join(bad)}")
        return 1
    stale = []
    for chk in m.get("checks", []):
        for tid, frozen in (json.loads((rd / chk["definitions"]).read_text(encoding="utf-8"))).items():
            if tid in terms:
                seen = dict(re.findall(r"^- \*\*([^*]+)\*\*: (.*)$", frozen, re.M))
                if any(seen.get(k) != now[tid].get(k) for k in ("Definition", "Scope")):
                    stale.append(tid)
    if stale:
        print(f"ERROR: the definitions raters saw no longer match the glossary for {', '.join(sorted(set(stale)))}; "
              "retest before stamping")
        return 1
    # The frozen definitions do not carry Aliases (raters are not shown them), so a first stamp cannot confirm
    # that the aliases are the ones tested; it records what the glossary says now. A later alias change is caught
    # by the refusal below, not silently absorbed.
    changed = [t for t in terms if t in m.get("term_versions", {}) and m["term_versions"][t] != term_version(now[t])]
    if changed and not restamp:
        print(f"ERROR: {', '.join(changed)} changed since this round stamped it; retest it, then run "
              "`--stamp --restamp` once the round's evidence has been renewed")
        return 1
    m["term_versions"] = {t: term_version(now[t]) for t in terms}
    mf.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"stamped {len(terms)} term version(s) in {mf}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("rounds", nargs="*")
    p.add_argument("--all", action="store_true")
    p.add_argument("--stamp", action="store_true", help="record term versions in the named rounds' manifests")
    p.add_argument("--restamp", action="store_true", help="with --stamp: accept terms changed since they were stamped (after a retest)")
    p.add_argument("--base", help="git ref to compare glossaries against, e.g. origin/main")
    args = p.parse_args(argv)
    if args.stamp:
        return max((stamp(Path(r), args.restamp) for r in args.rounds), default=0)
    dirs = [Path(r) for r in args.rounds]
    if args.all:
        dirs += sorted(m.parent for m in ROOT.glob("domains/*/rounds/*/round.json"))
    legacy = len(list(ROOT.glob("domains/*/rounds/*"))) - len(list(ROOT.glob("domains/*/rounds/*/round.json")))
    failed = 0
    for rd in dirs:
        res = check_round(rd)
        print(f"== {rd}")
        for line in res.report:
            print(f"   {line}")
        for w in res.warnings:
            print(f"   WARN: {w}")
        for e in res.errors:
            print(f"   ERROR: {e}")
        failed += bool(res.errors)
        if not res.errors:
            print("   OK")
    if args.base:
        if not base_exists(args.base):
            print(f"ERROR: base ref {args.base!r} does not exist, so glossary changes cannot be compared")
            failed += 1
        else:
            added, revised = glossary_changes(args.base)
            covered = covered_terms()
            for domain, t in sorted((added | revised) - covered):
                kind = "revised" if (domain, t) in revised else "added"
                print(f"WARN: {domain} glossary term `{t}` was {kind} since {args.base} and no round with a manifest "
                      "has tested it at this version (a revised approved term is retested, M8; a new one is name-tested)")
    if args.all:
        print(f"{len(dirs)} round(s) with a manifest checked; {legacy} legacy round(s) have none and were skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
