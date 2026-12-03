"""Tests for tools/run_rater.py and tools/check_round.py.  Run: python3 -m unittest tools.test_tools"""
from __future__ import annotations

import copy
import csv
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_round as cr  # noqa: E402
import run_rater as rr  # noqa: E402


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def run_record(family: str, route: str, prompt_text: str, **over) -> dict:
    rec = {
        "family": family, "route": route, "tool": "claude" if route == "cli" else "antigravity subagent (research type)",
        "tool_version": "9.9.9 (Test CLI)" if route == "cli" else "not exposed",
        "model": f"{family}-model-1", "effort": "unset", "date_utc": "2026-12-03T00:00Z",
        "isolation": {"empty_cwd": True, "tools_off": True, "read_only": True} if route == "cli"
        else {"empty_cwd": False, "tools_off": False, "read_only": True, "tool_calls_other_than_reply": 0},
        "system_prompt_caveat": rr.SYSTEM_PROMPT_CAVEAT,
        "deviations": [] if route == "cli" else ["subagent could not be isolated"],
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
        self.prompt = "Sort the items.\n"
        (root / "prompt.md").write_text(self.prompt, encoding="utf-8")
        self.t9prompt = "What does 'alpha thing' mean?\n"
        (root / "t9prompt.md").write_text(self.t9prompt, encoding="utf-8")
        rows = [(f"i{n:02d}", f"Item number {n} mentions kiwi{n} and plum{n}", "alpha" if n <= 5 else "beta") for n in range(1, 11)]
        with (root / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["id", "text", "intended"])
            w.writerows(rows)
        (root / "defs.json").write_text(json.dumps({"alpha": "Alpha is a sorting of apples.", "beta": "Beta is a sorting of bananas."}), encoding="utf-8")
        for fam in ("claude", "gemini"):
            (root / "answers" / f"{fam}.csv").write_text("id,concept\n" + "".join(f"{i},{g}\n" for i, _, g in rows), encoding="utf-8")
            route = "cli" if fam == "claude" else "subagent"
            (root / "runs" / f"{fam}.json").write_text(json.dumps(run_record(fam, route, self.prompt)), encoding="utf-8")
            (root / "runs" / f"t9-{fam}.json").write_text(json.dumps(run_record(fam, route, self.t9prompt)), encoding="utf-8")
        self.manifest = {
            "schema": 1, "round": "test", "domain": "x", "terms": ["alpha"], "revised_terms": [], "claims": {"t8": False},
            "checks": [{
                "id": "c", "kind": "supplementary", "items": "items.csv", "gold_column": "intended", "values": ["alpha", "beta"],
                "min_per_value": 5, "definitions": "defs.json",
                "raters": [{"run": f"runs/{f}.json", "prompt": "prompt.md", "answers": f"answers/{f}.csv"} for f in ("claude", "gemini")],
            }],
            "t9_meta": {"scored_by": "test", "rubric_fixed_before_reading_guesses": True},
            "t9": [{"label": "alpha thing", "term": "alpha", "key_idea": "sorting of apples",
                    "readers": [{"run": f"runs/t9-{f}.json", "prompt": "t9prompt.md", "guess": "apples", "score": "clear", "why": "says apples"}
                                for f in ("claude", "gemini")]}],
        }
        self.results = "T9 clear: 2/2\nclaude-model-1 on 9.9.9 (Test CLI); antigravity subagent (research type); the CLI system prompt stays.\n"
        self.write()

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


class RoundTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.fx = Fixture(Path(self._tmp.name))

    def errors(self) -> list[str]:
        self.fx.write()
        return cr.check_round(self.fx.rd).errors

    def test_valid_round_passes(self) -> None:
        self.assertEqual(self.errors(), [])

    def test_facet_agreement_needs_three_families_and_thirty_items(self) -> None:
        self.fx.manifest["checks"][0]["kind"] = "facet-agreement"
        self.fx.manifest["claims"]["t8"] = True
        errs = " ".join(self.errors())
        self.assertIn("needs 3 model families", errs)
        self.assertIn("needs 30 items", errs)

    def test_t8_claim_without_a_formal_check(self) -> None:
        self.fx.manifest["claims"]["t8"] = True
        self.assertTrue(any("no check is a facet-agreement" in e for e in self.errors()))

    def test_reporting_t8_pass_without_claiming_it(self) -> None:
        self.fx.results += "T8/J23: Pass\n"
        self.assertTrue(any("does not claim T8" in e for e in self.errors()))

    def test_changed_prompt_is_caught(self) -> None:
        (self.fx.rd / "prompt.md").write_text("A different prompt.\n", encoding="utf-8")
        self.assertTrue(any("has changed since" in e for e in self.errors()))

    def test_item_copying_definitions_is_caught(self) -> None:
        with (self.fx.rd / "items.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        rows[0]["text"] = "Alpha is a sorting of apples"
        with (self.fx.rd / "items.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "text", "intended"])
            w.writeheader()
            w.writerows(rows)
        self.assertTrue(any("copies" in e for e in self.errors()))

    def test_zero_leakage_claim_is_refused(self) -> None:
        self.fx.results += "Zero-leakage items.\n"
        self.assertTrue(any("claims no leakage" in e for e in self.errors()))

    def test_thin_value_is_caught(self) -> None:
        self.fx.manifest["checks"][0]["min_per_value"] = 6
        self.assertTrue(any("fewer than 6 items" in e for e in self.errors()))

    def test_same_family_twice_is_caught(self) -> None:
        self.fx.manifest["checks"][0]["raters"][1]["run"] = "runs/claude.json"
        self.assertTrue(any("same model family" in e for e in self.errors()))

    def test_t9_score_must_match_results(self) -> None:
        self.fx.results = self.fx.results.replace("2/2", "2/2 of 3/3").replace("T9 clear: 2/2 of 3/3", "T9 clear: 3/3")
        self.assertTrue(any("manifest's scores give 2/2" in e for e in self.errors()))

    def test_unclear_label_needs_a_disposition(self) -> None:
        self.fx.manifest["t9"][0]["readers"][0]["score"] = "partial"
        self.fx.results = self.fx.results.replace("2/2", "1/2")
        self.assertTrue(any("needs a `disposition`" in e for e in self.errors()))
        self.fx.manifest["t9"][0]["disposition"] = "rename-recommended"
        self.fx.manifest["t9"][0]["disposition_note"] = "why"
        self.assertEqual(self.errors(), [])

    def test_every_new_term_is_name_tested(self) -> None:
        self.fx.manifest["terms"] = ["alpha", "gamma"]
        self.assertTrue(any("no name test for gamma" in e for e in self.errors()))

    def test_name_test_needs_two_families(self) -> None:
        self.fx.manifest["t9"][0]["readers"] = self.fx.manifest["t9"][0]["readers"][:1]
        self.fx.results = self.fx.results.replace("2/2", "1/1")
        self.assertTrue(any("needs two" in e for e in self.errors()))

    def test_results_must_name_the_model(self) -> None:
        self.fx.results = "T9 clear: 2/2\nthe CLI system prompt stays.\n"
        errs = " ".join(self.errors())
        self.assertIn("claude-model-1", errs)

    def test_subagent_with_tool_calls_is_an_error(self) -> None:
        rec = json.loads((self.fx.rd / "runs/gemini.json").read_text(encoding="utf-8"))
        rec["isolation"]["tool_calls_other_than_reply"] = 2
        rec["isolation"]["tool_names_other_than_reply"] = ["view_file"]
        (self.fx.rd / "runs/gemini.json").write_text(json.dumps(rec), encoding="utf-8")
        self.assertTrue(any("tool calls other than its reply" in e for e in self.errors()))

    def test_blind_rubric_false_needs_a_note(self) -> None:
        self.fx.manifest["t9_meta"]["rubric_fixed_before_reading_guesses"] = False
        self.assertTrue(any("rubric_note" in e for e in self.errors()))
        self.fx.manifest["t9_meta"]["rubric_note"] = "guesses were read first"
        self.assertEqual(self.errors(), [])

    def test_contrastive_with_one_family_is_a_warning_only_when_pending(self) -> None:
        entry = {"labels": ["alpha thing", "beta thing"], "key_idea": "a pair",
                 "readers": [copy.deepcopy(self.fx.manifest["t9"][0]["readers"][0])]}
        self.fx.manifest["contrastive"] = [entry]
        self.assertTrue(any("needs two" in e for e in self.errors()))
        entry["pending"] = "second family limited"
        self.assertEqual(self.errors(), [])


if __name__ == "__main__":
    unittest.main()
