"""Tests for tools/run_rater.py and tools/check_round.py.  Run: python3 -m unittest tools.test_tools"""
from __future__ import annotations

import copy
import csv
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_round as cr  # noqa: E402
import run_rater as rr  # noqa: E402
import term  # noqa: E402


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def run_record(family: str, route: str, prompt_text: str, **over) -> dict:
    rec = {
        "family": family, "route": route, "tool": "claude" if route == "cli" else "antigravity subagent (research type)",
        "tool_version": "9.9.9 (Test CLI)" if route == "cli" else "not exposed",
        "model": f"{family}-model-1", "effort": "unset", "date_utc": "2026-12-03T00:00Z",
        "isolation": {"empty_cwd": True, "tools_off": True, "read_only": True, "user_settings_and_memory": "not loaded (flag)"}
        if route == "cli" else
        {"empty_cwd": False, "tools_off": False, "read_only": True, "tool_calls_other_than_reply": 0, "tool_names_other_than_reply": []},
        "system_prompt_caveat": rr.SYSTEM_PROMPT_CAVEAT,
        "deviations": [] if route == "cli" else ["empty_cwd, tools_off: the subagent had tools available"],
        "prompt_file": "p.md", "prompt_sha256": sha(prompt_text),
    }
    rec.update(over)
    return rec


class Fixture:
    """A small valid round: 10 items over two values, two families, one new term name-tested by both."""

    def __init__(self, root: Path) -> None:
        self.rd = root
        (root / "runs").mkdir()
        (root / "answers").mkdir()
        rows = [(f"i{n:02d}", f"Item number {n} mentions kiwi{n} and plum{n}", "alpha" if n <= 5 else "beta") for n in range(1, 11)]
        with (root / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["id", "text", "intended"])
            w.writerows(rows)
        defs = {"alpha": "Alpha is a sorting of apples.", "beta": "Beta is a sorting of bananas."}
        (root / "defs.json").write_text(json.dumps(defs), encoding="utf-8")
        self.prompt = "Sort the items.\n" + "\n".join(f"### {k}\n{v}" for k, v in defs.items()) + "\n" + "\n".join(f"- `{i}`: {t}" for i, t, _ in rows) + "\n"
        (root / "prompt.md").write_text(self.prompt, encoding="utf-8")
        self.t9prompt = "What does 'alpha thing' mean?\n"
        (root / "t9prompt.md").write_text(self.t9prompt, encoding="utf-8")
        for fam in ("claude", "gemini"):
            (root / "answers" / f"{fam}.csv").write_text("id,concept\n" + "".join(f"{i},{g}\n" for i, _, g in rows), encoding="utf-8")
            route = "cli" if fam == "claude" else "subagent"
            extra = {}
            if route == "subagent":
                tr = json.dumps({"steps": [{"step_index": 1, "tool_calls": [{"name": "send_message", "message": "x"}]}]})
                (root / "runs" / f"{fam}.transcript.json").write_text(tr, encoding="utf-8")
                extra = {"transcript_file": f"{fam}.transcript.json", "transcript_sha256": sha(tr)}
            (root / "runs" / f"{fam}.json").write_text(json.dumps(run_record(fam, route, self.prompt, **extra)), encoding="utf-8")
            (root / f"t9-{fam}.txt").write_text("apples\n", encoding="utf-8")
            (root / "runs" / f"t9-{fam}.json").write_text(json.dumps(run_record(fam, route, self.t9prompt, **extra)), encoding="utf-8")
        self.manifest = {
            "schema": 1, "round": "test", "domain": "x", "terms": ["alpha"], "revised_terms": [], "claims": {"t8": False},
            "term_versions": {"alpha": "abc"},
            "checks": [{
                "id": "c", "kind": "supplementary", "items": "items.csv", "gold_column": "intended", "values": ["alpha", "beta"],
                "min_per_value": 5, "definitions": "defs.json",
                "raters": [{"run": f"runs/{f}.json", "prompt": "prompt.md", "answers": f"answers/{f}.csv"} for f in ("claude", "gemini")],
            }],
            "t9_meta": {"scored_by": "test"},
            "t9": [{"label": "alpha thing", "term": "alpha", "key_idea": "sorting of apples",
                    "readers": [self.reader(f) for f in ("claude", "gemini")]}],
        }
        self.results = "T9 clear: 2/2\nclaude-model-1 on 9.9.9 (Test CLI); antigravity subagent (research type); the CLI system prompt stays.\n"
        self.write()

    def reader(self, fam: str) -> dict:
        return {"run": f"runs/t9-{fam}.json", "prompt": "t9prompt.md", "answers": f"t9-{fam}.txt", "guess": "apples",
                "score": "clear", "why": "says apples", "rubric_blind": True}

    def write(self) -> None:
        (self.rd / "round.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        (self.rd / "results.md").write_text(self.results, encoding="utf-8")


class WordTests(unittest.TestCase):
    def test_longest_shared_run(self) -> None:
        a = cr.words("The quick brown fox jumps over it")
        b = cr.words("A quick brown fox jumps high")
        self.assertEqual(cr.longest_shared_run(a, b), 4)
        self.assertEqual(cr.longest_shared_run(a, cr.words("nothing alike")), 0)

    def test_extract_csv_drops_fences_and_commentary(self) -> None:
        out = rr.extract_csv("Here you go:\n```\nid,concept\np01,alpha\np02,beta\n```\nDone.")
        self.assertEqual(out, "id,concept\np01,alpha\np02,beta\n")
        with self.assertRaises(ValueError):
            rr.extract_csv("no rows here")

    def test_term_version_follows_meaning_not_history(self) -> None:
        a = {"Definition": "d", "Scope": "s", "Aliases": "x", "History": "h1"}
        self.assertEqual(cr.term_version(a), cr.term_version({**a, "History": "h2"}))
        self.assertNotEqual(cr.term_version(a), cr.term_version({**a, "Definition": "d2"}))

    def test_base_ref_must_exist(self) -> None:
        self.assertTrue(cr.base_exists("HEAD"))
        self.assertFalse(cr.base_exists("no-such-ref-anywhere"))
        self.assertEqual(cr.main(["--base", "no-such-ref-anywhere"]), 1)

    def test_parse_terms(self) -> None:
        text = "### Alpha (`alpha`)\n\n- **Definition**: d\n- **Status**: approved\n\n### Beta (`beta`)\n\n- **Definition**: e\n"
        t = cr.parse_terms(text)
        self.assertEqual(t["alpha"]["Status"], "approved")
        self.assertEqual(t["beta"]["Definition"], "e")


def check_record(folder: Path, run: str, prompt: str) -> list[str]:
    """What check_round says of a run record the tool wrote: the repo's own checker, not a copy of its rules."""
    res = cr.Result()
    cr.check_run(folder, run, prompt, res, "test")
    return res.errors


class OpencodeTests(unittest.TestCase):
    """The OpenCode route, against a stand-in `opencode` that prints the JSON events the real one does."""

    def stand_in(self, tmp: Path, body: str) -> dict:
        script = tmp / "opencode"
        script.write_text("#!/bin/sh\n" + body)
        script.chmod(0o755)
        return dict(os.environ, PATH=f"{tmp}{os.pathsep}{os.environ['PATH']}")

    def test_the_answer_is_the_text_events_and_the_run_is_recorded_with_its_deviations(self) -> None:
        events = ('{"type":"step_start"}\n{"type":"text","part":{"type":"text","text":"id,v\\n"}}\n'
                  '{"type":"text","part":{"type":"text","text":"a,x\\n"}}\n{"type":"step_finish"}')
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            env = self.stand_in(tmp, "if [ \"$1\" = --version ]; then echo opencode v9.9.9; exit 0; fi\ncat >/dev/null\n"
                                     f"printf '%s' '{events}'\n")
            (tmp / "prompt.md").write_text("sort these")
            with mock.patch.dict(os.environ, env, clear=True):
                code = rr.main(["cli", "opencode", str(tmp / "prompt.md"), "--family", "openai", "--model", "opencode-go/some-model",
                                "--run-json", str(tmp / "run.json"), "--out", str(tmp / "answer.csv"), "--extract", "csv"])
            record = json.loads((tmp / "run.json").read_text())
            self.assertEqual(code, 0)
            self.assertEqual((tmp / "answer.csv").read_text(), "id,v\na,x\n")
            self.assertEqual((record["family"], record["tool"], record["tool_version"], record["model"]),
                             ("openai", "opencode", "opencode v9.9.9", "opencode-go/some-model"))
            self.assertTrue(any("OpenCode" in d for d in record["deviations"]))
            self.assertTrue(record["isolation"]["empty_cwd"] and record["isolation"]["read_only"])
            self.assertEqual(check_record(tmp, "run.json", "prompt.md"), [])

    def test_a_rater_that_used_a_tool_or_sent_odd_events_is_handled(self) -> None:
        events = ('"progress"\n[1,2]\n{"type":"text","part":{"type":"text","text":null}}\n'
                  '{"type":"tool","part":{"type":"tool","tool":"read"}}\n{"type":"text","part":{"type":"text","text":"x,y"}}')
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            env = self.stand_in(tmp, f"if [ \"$1\" = --version ]; then echo v1; exit 0; fi\ncat >/dev/null\nprintf '%s' '{events}'\n")
            (tmp / "prompt.md").write_text("x")
            with mock.patch.dict(os.environ, env, clear=True):
                code = rr.main(["cli", "opencode", str(tmp / "prompt.md"), "--family", "openai", "--model", "a/b", "--run-json", str(tmp / "r.json")])
            self.assertEqual(code, 2)  # the tool event is refused, the odd lines and null text did not crash it

    def test_it_needs_a_family_a_model_and_no_effort(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            (tmp / "prompt.md").write_text("x")
            base = ["cli", "opencode", str(tmp / "prompt.md"), "--run-json", str(tmp / "run.json")]
            self.assertEqual(rr.main(base + ["--model", "p/m"]), 2)  # whose model is it
            self.assertEqual(rr.main(base + ["--family", "openai"]), 2)  # which model
            self.assertEqual(rr.main(base + ["--family", "openai", "--model", "p/m", "--effort", "high"]), 2)


class StrataModelsTests(unittest.TestCase):
    """The strata-models route, against a stand-in service that queues a job and finishes it on the second look."""

    def serve(self, result: dict | None = None):
        import http.server
        import threading

        seen: list[tuple[str, str, str]] = []

        class Handler(http.server.BaseHTTPRequestHandler):
            polls = 0

            def reply(self, body: dict) -> None:
                data = json.dumps(body).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_POST(self) -> None:  # noqa: N802
                n = int(self.headers["Content-Length"])
                seen.append(("POST", self.path, self.rfile.read(n).decode()))
                self.reply({"id": 7, "status": "queued"})

            def do_GET(self) -> None:  # noqa: N802
                seen.append(("GET", self.path, ""))
                Handler.polls += 1
                done = Handler.polls > 1
                self.reply({"id": 7, "status": "done" if done else "running", "result": (result or {"text": "id,v\na,x\n"}) if done else None})

            def log_message(self, *a) -> None:
                pass

        server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        return server, seen

    def test_a_job_is_queued_polled_and_recorded_with_its_route_as_a_deviation(self) -> None:
        server, seen = self.serve()
        try:
            with tempfile.TemporaryDirectory() as t:
                tmp = Path(t)
                (tmp / "prompt.md").write_text("sort these")
                code = rr.main(["api", "strata-models", str(tmp / "prompt.md"), "--family", "zhipu", "--model", "glm-5.3-opencode-go",
                                "--url", f"http://127.0.0.1:{server.server_port}", "--run-json", str(tmp / "run.json"),
                                "--out", str(tmp / "answer.csv"), "--extract", "csv"])
                record = json.loads((tmp / "run.json").read_text())
                self.assertEqual(code, 0)
                self.assertEqual((tmp / "answer.csv").read_text(), "id,v\na,x\n")
                self.assertEqual((record["family"], record["route"], record["model"]), ("zhipu", "api", "glm-5.3-opencode-go (job 7)"))  # gitleaks:allow (a model name, not a key)
                self.assertTrue(any("strata-models" in d for d in record["deviations"]))
                body = json.loads(seen[0][2])
                self.assertEqual((body["role"], body["model"], body["params"]["prompt"]), ("text", "glm-5.3-opencode-go", "sort these"))
                self.assertTrue(seen[1][1].startswith("/api/jobs/7?wait="))
                self.assertEqual(body["params"]["max_tokens"], 64000)
                self.assertEqual(check_record(tmp, "run.json", "prompt.md"), [])
        finally:
            server.shutdown()

    def test_an_answer_cut_at_the_token_cap_is_refused(self) -> None:
        server, _ = self.serve({"text": "id,v\na,x\n", "finish": "MAX_TOKENS"})
        try:
            with tempfile.TemporaryDirectory() as t:
                tmp = Path(t)
                (tmp / "prompt.md").write_text("x")
                code = rr.main(["api", "strata-models", str(tmp / "prompt.md"), "--family", "z", "--model", "m", "--max-tokens", "100",
                                "--url", f"http://127.0.0.1:{server.server_port}", "--run-json", str(tmp / "r.json")])
                self.assertEqual(code, 2)
                self.assertFalse((tmp / "r.json").exists())
        finally:
            server.shutdown()

    def test_a_flag_for_another_route_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            (tmp / "prompt.md").write_text("x")
            run = ["--run-json", str(tmp / "r.json")]
            self.assertEqual(rr.main(["cli", "codex", str(tmp / "prompt.md"), "--family", "gemini", *run]), 2)
            self.assertEqual(rr.main(["api", "gemini", str(tmp / "prompt.md"), "--family", "gemini", *run]), 2)
            self.assertEqual(rr.main(["api", "strata-models", str(tmp / "prompt.md"), "--family", "f", "--model", "m", "--paid", *run]), 2)

    def test_it_needs_a_family_and_a_model(self) -> None:
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t)
            (tmp / "prompt.md").write_text("x")
            self.assertEqual(rr.main(["api", "strata-models", str(tmp / "prompt.md"), "--model", "m", "--run-json", str(tmp / "r.json")]), 2)
            self.assertEqual(rr.main(["api", "strata-models", str(tmp / "prompt.md"), "--family", "f", "--run-json", str(tmp / "r.json")]), 2)


class StampTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.rd = Path(self._tmp.name)
        frozen = "- **Definition**: Alpha is a sorting of apples.\n- **Scope**: Apples only."
        (self.rd / "defs.json").write_text(json.dumps({"alpha": frozen}), encoding="utf-8")
        (self.rd / "round.json").write_text(json.dumps({"domain": "x", "terms": ["alpha"], "checks": [{"definitions": "defs.json"}]}), encoding="utf-8")
        self.now = {"alpha": {"Definition": "Alpha is a sorting of apples.", "Scope": "Apples only.", "Aliases": "a"}}
        self._orig = cr.glossary_terms
        cr.glossary_terms = lambda domain: self.now
        self.addCleanup(lambda: setattr(cr, "glossary_terms", self._orig))

    def versions(self) -> dict:
        return json.loads((self.rd / "round.json").read_text(encoding="utf-8")).get("term_versions", {})

    def test_stamp_records_the_version(self) -> None:
        self.assertEqual(cr.stamp(self.rd), 0)
        self.assertEqual(self.versions()["alpha"], cr.term_version(self.now["alpha"]))

    def test_alias_only_change_cannot_be_restamped_without_a_retest(self) -> None:
        cr.stamp(self.rd)
        old = self.versions()["alpha"]
        self.now["alpha"] = {**self.now["alpha"], "Aliases": "a, alpha thing"}
        self.assertEqual(cr.stamp(self.rd), 1)
        self.assertEqual(self.versions()["alpha"], old)
        self.assertEqual(cr.stamp(self.rd, restamp=True), 0)
        self.assertNotEqual(self.versions()["alpha"], old)

    def test_changed_definition_is_refused_even_before_stamping(self) -> None:
        self.now["alpha"] = {**self.now["alpha"], "Definition": "Alpha is something else."}
        self.assertEqual(cr.stamp(self.rd), 1)
        self.assertEqual(self.versions(), {})


class RoundTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.fx = Fixture(Path(self._tmp.name))

    def errors(self) -> list[str]:
        self.fx.write()
        return cr.check_round(self.fx.rd).errors

    def has(self, needle: str) -> bool:
        return any(needle in e for e in self.errors())

    def edit_run(self, rel: str, **over) -> None:
        p = self.fx.rd / rel
        rec = json.loads(p.read_text(encoding="utf-8"))
        rec.update(over)
        p.write_text(json.dumps(rec), encoding="utf-8")

    def test_valid_round_passes(self) -> None:
        self.assertEqual(self.errors(), [])

    def test_facet_agreement_needs_three_families_and_thirty_items(self) -> None:
        self.fx.manifest["checks"][0]["kind"] = "facet-agreement"
        self.fx.manifest["claims"]["t8"] = True
        errs = " ".join(self.errors())
        self.assertIn("needs 3 model families", errs)
        self.assertIn("needs 30 items", errs)

    def test_formal_test_floor_cannot_be_lowered_by_the_manifest(self) -> None:
        with (self.fx.rd / "items.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            r["intended"] = "alpha" if r["id"] != "i10" else "beta"
        with (self.fx.rd / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "text", "intended"])
            w.writeheader()
            w.writerows(rows)
        self.fx.manifest["checks"][0].update(kind="facet-agreement", min_per_value=1)
        self.assertTrue(self.has("fewer than 5 items"))

    def test_unsorted_is_an_answer_but_another_label_is_not(self) -> None:
        path = self.fx.rd / "answers" / "claude.csv"
        lines = path.read_text(encoding="utf-8").splitlines()
        first = lines[1].split(",")[0]
        path.write_text("\n".join([lines[0], f"{first},Unsorted", *lines[2:]]) + "\n", encoding="utf-8")
        self.assertFalse(self.has("outside `values`"))
        path.write_text("\n".join([lines[0], f"{first},nonsense", *lines[2:]]) + "\n", encoding="utf-8")
        self.assertTrue(self.has("outside `values`"))

    def test_t8_claim_without_a_formal_check(self) -> None:
        self.fx.manifest["claims"]["t8"] = True
        self.assertTrue(self.has("no check is a facet-agreement"))

    def test_reporting_t8_pass_without_claiming_it(self) -> None:
        self.fx.results += "T8/J23: Pass\n"
        self.assertTrue(self.has("does not claim T8"))

    def test_changed_prompt_is_caught(self) -> None:
        (self.fx.rd / "prompt.md").write_text("A different prompt.\n", encoding="utf-8")
        self.assertTrue(self.has("has changed since"))

    def test_items_must_be_what_the_reader_saw(self) -> None:
        with (self.fx.rd / "items.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        rows[0]["text"] = "An edited item the reader never saw"
        with (self.fx.rd / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "text", "intended"])
            w.writeheader()
            w.writerows(rows)
        self.assertTrue(self.has("is not what this reader saw"))

    def test_definitions_must_be_what_the_reader_saw(self) -> None:
        (self.fx.rd / "defs.json").write_text(json.dumps({"alpha": "Alpha is something else.", "beta": "Beta is a sorting of bananas."}), encoding="utf-8")
        self.assertTrue(self.has("frozen definition of alpha"))

    def test_item_copying_definitions_is_caught(self) -> None:
        with (self.fx.rd / "items.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        rows[0]["text"] = "Alpha is a sorting of apples"
        with (self.fx.rd / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "text", "intended"])
            w.writeheader()
            w.writerows(rows)
        (self.fx.rd / "prompt.md").write_text(self.fx.prompt.replace(self.fx.prompt.split("- `i01`: ")[1].split("\n")[0], rows[0]["text"]), encoding="utf-8")
        self.edit_run("runs/claude.json", prompt_sha256=sha((self.fx.rd / "prompt.md").read_text(encoding="utf-8")))
        self.edit_run("runs/gemini.json", prompt_sha256=sha((self.fx.rd / "prompt.md").read_text(encoding="utf-8")))
        self.assertTrue(self.has("copies"))

    def test_zero_leakage_claim_is_refused(self) -> None:
        self.fx.results += "Zero-leakage items.\n"
        self.assertTrue(self.has("claims no leakage"))

    def test_thin_value_is_caught(self) -> None:
        self.fx.manifest["checks"][0]["min_per_value"] = 6
        self.assertTrue(self.has("fewer than 6 items"))

    def test_same_family_twice_is_caught(self) -> None:
        self.fx.manifest["checks"][0]["raters"][1]["run"] = "runs/claude.json"
        self.assertTrue(self.has("same model family"))

    def test_duplicate_answer_ids_are_caught(self) -> None:
        p = self.fx.rd / "answers" / "claude.csv"
        p.write_text(p.read_text(encoding="utf-8") + "i01,beta\n", encoding="utf-8")
        self.assertTrue(self.has("answers item i01 twice"))

    def test_answers_edited_after_the_run_are_caught(self) -> None:
        self.edit_run("runs/claude.json", answer_sha256="0" * 64)
        self.assertTrue(self.has("has changed since runs/claude.json recorded it"))

    def test_t9_score_must_match_results(self) -> None:
        self.fx.results = self.fx.results.replace("T9 clear: 2/2", "T9 clear: 3/3")
        self.assertTrue(self.has("manifest's scores give 2/2"))

    def test_unclear_label_needs_a_disposition(self) -> None:
        self.fx.manifest["t9"][0]["readers"][0]["score"] = "partial"
        self.fx.results = self.fx.results.replace("2/2", "1/2")
        self.assertTrue(self.has("needs a `disposition`"))
        self.fx.manifest["t9"][0]["disposition"] = "rename-recommended"
        self.fx.manifest["t9"][0]["disposition_note"] = "why"
        self.assertEqual(self.errors(), [])

    def test_every_new_term_is_name_tested_and_versioned(self) -> None:
        self.fx.manifest["terms"] = ["alpha", "gamma"]
        errs = " ".join(self.errors())
        self.assertIn("no name test for gamma", errs)
        self.assertIn("`gamma` has no stamped version", errs)

    def test_name_test_needs_two_families(self) -> None:
        self.fx.manifest["t9"][0]["readers"] = self.fx.manifest["t9"][0]["readers"][:1]
        self.fx.results = self.fx.results.replace("2/2", "1/1")
        self.assertTrue(self.has("needs two"))

    def test_a_supplementary_reading_is_kept_but_not_counted(self) -> None:
        extra = self.fx.reader("claude")
        extra.update(supplementary=True, score="missed")
        self.fx.manifest["t9"][0]["readers"].append(extra)
        self.assertTrue(self.has("needs a `supplementary_reason`"))
        extra["supplementary_reason"] = "saw two labels at once"
        self.assertEqual(self.errors(), [])  # still T9 clear: 2/2, still two families

    def test_every_name_test_reader_needs_a_saved_prompt_and_answer(self) -> None:
        del self.fx.manifest["t9"][0]["readers"][0]["prompt"]
        self.assertTrue(self.has("no saved prompt is named"))
        self.fx.manifest["t9"][0]["readers"][0]["prompt"] = "t9prompt.md"
        del self.fx.manifest["t9"][0]["readers"][0]["answers"]
        self.assertTrue(self.has("has no saved answer file"))

    def test_the_guess_must_come_from_the_saved_answer(self) -> None:
        self.fx.manifest["t9"][0]["readers"][0]["guess"] = "bananas"
        self.assertTrue(self.has("is not in t9-claude.txt"))

    def test_results_must_name_the_model(self) -> None:
        self.fx.results = "T9 clear: 2/2\nthe CLI system prompt stays.\n"
        self.assertIn("claude-model-1", " ".join(self.errors()))

    def test_unmet_isolation_must_be_disclosed(self) -> None:
        rec = json.loads((self.fx.rd / "runs/claude.json").read_text(encoding="utf-8"))
        rec["isolation"]["tools_off"] = False
        (self.fx.rd / "runs/claude.json").write_text(json.dumps(rec), encoding="utf-8")
        self.assertTrue(self.has("did not meet isolation field `tools_off`"))
        self.edit_run("runs/claude.json", deviations=["tools_off: this CLI cannot turn tools off"], isolation=rec["isolation"])
        self.assertEqual(self.errors(), [])

    def test_subagent_with_tool_calls_is_an_error(self) -> None:
        rec = json.loads((self.fx.rd / "runs/gemini.json").read_text(encoding="utf-8"))
        rec["isolation"]["tool_calls_other_than_reply"] = 2
        rec["isolation"]["tool_names_other_than_reply"] = ["view_file"]
        (self.fx.rd / "runs/gemini.json").write_text(json.dumps(rec), encoding="utf-8")
        self.assertTrue(self.has("tool calls other than its reply"))

    def test_subagent_transcript_must_exist_and_agree(self) -> None:
        (self.fx.rd / "runs/gemini.transcript.json").unlink()
        self.assertTrue(self.has("no saved transcript"))
        tr = json.dumps({"steps": [{"tool_calls": [{"name": "view_file"}, {"name": "send_message"}]}]})
        (self.fx.rd / "runs/gemini.transcript.json").write_text(tr, encoding="utf-8")
        self.edit_run("runs/gemini.json", transcript_sha256=sha(tr))
        self.assertTrue(self.has("records 0 other tool calls, its transcript shows 1"))

    def test_a_reading_scored_without_a_prewritten_rubric_cannot_count(self) -> None:
        r = self.fx.manifest["t9"][0]["readers"][1]
        r["rubric_blind"] = False
        self.assertTrue(self.has("can only be `supplementary`"))
        r.update(supplementary=True, supplementary_reason="read first")
        self.fx.manifest["t9"][0]["readers"].append(self.fx.reader("claude"))  # keep two counted families
        self.fx.manifest["t9"][0]["readers"][-1]["run"] = "runs/t9-claude.json"
        self.assertTrue(self.has("needs two"))  # only one counted family left

    def test_rubric_blind_must_be_stated(self) -> None:
        del self.fx.manifest["t9"][0]["readers"][0]["rubric_blind"]
        self.assertTrue(self.has("needs `rubric_blind`"))

    def test_an_item_swapped_with_another_is_caught(self) -> None:
        with (self.fx.rd / "items.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        rows[0]["text"], rows[1]["text"] = rows[1]["text"], rows[0]["text"]
        with (self.fx.rd / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "text", "intended"])
            w.writeheader()
            w.writerows(rows)
        self.assertTrue(self.has("with their ids and text"))

    def test_swapped_definitions_are_caught(self) -> None:
        (self.fx.rd / "defs.json").write_text(json.dumps({"alpha": "Beta is a sorting of bananas.", "beta": "Alpha is a sorting of apples."}), encoding="utf-8")
        self.assertTrue(self.has("under its label"))

    def test_contrastive_with_one_family_is_a_warning_only_when_pending(self) -> None:
        entry = {"labels": ["alpha thing", "beta thing"], "key_idea": "a pair",
                 "readers": [copy.deepcopy(self.fx.manifest["t9"][0]["readers"][0])]}
        self.fx.manifest["contrastive"] = [entry]
        self.assertTrue(self.has("needs two"))
        entry["pending"] = "second family limited"
        self.assertEqual(self.errors(), [])


if __name__ == "__main__":
    unittest.main()


class IntakeTests(unittest.TestCase):
    """term.py intake finds requests in any title form, or by the form's sections alone (#146-#160)."""

    def test_title_forms(self) -> None:
        self.assertEqual(term.title_parts("[term] learning: skill graph"), ("learning", "skill graph"))
        self.assertEqual(term.title_parts("Term request: rime (learning)"), ("learning", "rime"))
        self.assertEqual(term.title_parts("Term request: voice: pitch"), ("voice", "pitch"))
        self.assertEqual(term.title_parts("Term request: pulse"), ("", "pulse"))
        self.assertEqual(term.title_parts("Bump strata-react"), ("", ""))

    def test_request_without_label_or_title_form(self) -> None:
        body = "### Domain\n\nlearning\n\n### Ask\n\nnew\n\n### Word\n\nequator\n\n---\n_footer_"
        f = term.issue_fields(body)
        self.assertTrue(term.is_request("Please add equator", f))
        self.assertFalse(term.is_request("Bump the minor-and-patch group", term.issue_fields("Bumps x")))
        i = {"title": "Term request: equator (learning)", **f}
        self.assertEqual((term.issue_domain(i), term.issue_word(i)), ("learning", "equator"))
        i = {"title": "Term request: equator (learning)"}
        self.assertEqual((term.issue_domain(i), term.issue_word(i)), ("learning", "equator"))

    def test_form_offers_every_domain(self) -> None:
        # Intake finds domains from the glossaries, but the form lists them by hand: `sounds` and `world` were missed.
        root = Path(__file__).resolve().parent.parent
        form = (root / ".github" / "ISSUE_TEMPLATE" / "term-request.yml").read_text(encoding="utf-8")
        found = re.search(r"id: domain\n.*?options: \[([^\]]*)\]", form, re.S)
        assert found, "the form has no one-line list of domains"
        offered = [d.strip() for d in found[1].split(",")]
        self.assertCountEqual(offered, [p.parent.name for p in (root / "domains").glob("*/glossary.md")])
