"""Tests for tools/links.py, the checks that use it, and tools/check_ontology.py.  Run: python3 -m unittest tools.test_links

The reasoner tests need Java and owlready2 and fail without them, so a missing reasoner cannot look like a pass.
"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_domain  # noqa: E402
import links  # noqa: E402
from check_ontology import contradictions  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def entry(tid: str, definition: str, **fields: str) -> str:
    f = {"Definition": definition, "Scope": "s", "Example": "e", "Near miss": "n", "Kind": "thing",
         "Status": "candidate", "Warrant": "w", "History": "h", **fields}
    return f"### {tid} (`{tid}`)\n\n" + "".join(f"- **{k}**: {v}\n" for k, v in f.items()) + "\n"


class DomainCase(unittest.TestCase):
    def problems(self, *entries: str, matches: str | None = None) -> str:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "glossary.md").write_text("".join(entries))
            (p / "facets.md").write_text("")
            if matches is not None:
                (p / links.MATCHES).write_text(matches)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                check_domain.main(d, ci=True)
            return out.getvalue()


class FormTests(DomainCase):
    def test_happening_under_a_thing_fails(self) -> None:
        out = self.problems(entry("exam", "An exam is a paper."),
                            entry("mock", "A mock is an exam that does not count.", Kind="happening", Broader="`exam`"))
        self.assertIn("\nT5 mock: happening under thing `exam`", "\n" + out)

    def test_role_may_sit_under_a_thing(self) -> None:
        out = self.problems(entry("agent", "An agent is a program."),
                            entry("helper", "A helper is an agent that helps.", Kind="role", Broader="`agent`"))
        self.assertNotIn("T5", out)

    def test_parent_named_but_not_recorded_is_a_warning(self) -> None:
        out = self.problems(entry("monitor", "A monitor is a program."),
                            entry("guard", "A guard is a monitor that can say no."))
        self.assertIn("WARN T4 guard: definition names `monitor`", out)

    def test_a_longer_phrase_is_not_the_parent(self) -> None:
        out = self.problems(entry("control", "A control is a program."),
                            entry("aim", "An aim is a control target that is set."))
        self.assertNotIn("T4 aim", out)

    def test_category_must_fit_the_kind(self) -> None:
        self.assertIn("T13 a: category quality is for kind property", self.problems(entry("a", "An a is a b.", Category="quality")))

    def test_unknown_words_and_double_links(self) -> None:
        out = self.problems(entry("a", "An a is a b.", Category="gadget", Relations="likes `c`", Related="`c`"), entry("c", "A c is a d."))
        for want in ("category 'gadget'", "relation 'likes'", "both Related and"):
            self.assertIn(want, out)


HEAD = "#curie_map:\n#  t: https://example.org/t/\n#  o: https://example.org/o/\n#  sssom: https://w3id.org/sssom/\n"
COLS = "\t".join(links.MATCH_COLUMNS) + "\n"


def row(predicate: str, obj: str, comment: str = "", label: str = "a") -> str:
    return "\t".join(["t:a", label, predicate, obj, "semapv:ManualMappingCuration", "o:", "1", "me", comment]) + "\n"


class MatchTests(DomainCase):
    def check(self, *rows: str) -> str:
        return self.problems(entry("a", "An a is a b."), matches=HEAD + COLS + "".join(rows))

    def test_outcomes(self) -> None:
        self.assertIn("1 adopt", self.check(row("skos:exactMatch", "o:1")))
        self.assertIn("1 narrow", self.check(row("skos:broadMatch", "o:1", "wider")))
        self.assertIn("1 invent", self.check(row("skos:exactMatch", links.NOT_FOUND), row("skos:relatedMatch", "o:1", "false friend")))

    def test_related_alone_must_say_where_we_looked(self) -> None:
        self.assertIn("no row says where we looked", self.check(row("skos:relatedMatch", "o:1", "x")))

    def test_difference_must_be_stated(self) -> None:
        self.assertIn("but not how", self.check(row("skos:closeMatch", "o:1")))

    def test_one_relation_per_pair(self) -> None:
        self.assertIn("matched in 2 ways", self.check(row("skos:exactMatch", "o:1"), row("skos:broadMatch", "o:1", "x")))

    def test_stale_label_and_prefix(self) -> None:
        out = self.check(row("skos:exactMatch", "zz:1", label="old"))
        self.assertIn("the entry says 'a'", out)
        self.assertIn("is not declared", out)


class ReasonerTests(unittest.TestCase):
    def test_clean_records(self) -> None:
        self.assertEqual(contradictions({
            "run": {"Kind": "happening", "Category": "happening"},
            "log": {"Kind": "thing", "Category": "information", "Relations": "was generated by `run`; is about `run`"},
        }), [])

    def test_happening_under_a_thing(self) -> None:
        got = contradictions({"test": {"Kind": "thing"}, "mock": {"Kind": "happening", "Broader": "`test`"}})
        self.assertEqual(len(got), 1)
        self.assertTrue(got[0].startswith("mock: cannot exist"))

    def test_relation_with_the_wrong_end(self) -> None:
        got = contradictions({"size": {"Kind": "property", "Category": "quality", "Relations": "was generated by `run`"},
                              "run": {"Kind": "happening"}})
        self.assertEqual(got, ["size: can never be one that was generated by `run`"])

    def test_found_through_a_grandparent(self) -> None:
        # nothing is wrong between any entry and its own parent's category: only the chain shows it
        got = contradictions({"a": {"Kind": "thing", "Category": "plan"}, "b": {"Kind": "role", "Broader": "`a`"},
                              "c": {"Kind": "happening", "Broader": "`b`"}})
        self.assertEqual([g.split(":")[0] for g in got], ["c"])


if __name__ == "__main__":
    unittest.main()
