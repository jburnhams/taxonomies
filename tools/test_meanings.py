import unittest

from tools import build_meanings as b
from tools import check_meanings as c


class Settle(unittest.TestCase):
    def test_two_readers_who_agree_need_no_third(self):
        self.assertEqual(b.settle(["exact a b", "exact a b c", ""]), ("exact", "a", ["b"], "all"))

    def test_two_votes_beat_the_third_reader(self):
        self.assertEqual(b.settle(["exact a", "exact a", "exact z"])[:2], ("exact", "a"))
        self.assertEqual(b.settle(["exact a", "none", "none"]), ("none", "", [], "majority"))

    def test_with_three_answers_the_third_stands_and_is_marked(self):
        self.assertEqual(b.settle(["exact a", "exact y", "exact z a"]), ("exact", "z", ["a"], "third reader"))

    def test_the_same_meaning_with_two_relations_goes_to_the_majority(self):
        self.assertEqual(b.settle(["broad a", "exact a", "broad a"]), ("broad", "a", [], "majority"))


class Wikidata(unittest.TestCase):
    def test_a_link_needs_a_shared_name_and_nothing_else_that_fits(self):
        found = [{"synset": "1", "item": "Q1", "names": "mahi-mahi"}, {"synset": "2", "item": "Q2", "names": "Ice cream"},
                 {"synset": "3", "item": "Q3", "names": "cat"}, {"synset": "3", "item": "Q4", "names": "cat"}]
        self.assertEqual(b.wikidata_ids(found, {"1": ["dolphin"], "2": ["ice-cream"], "3": ["cat"]}), {"2": "Q2"})


class Tables(unittest.TestCase):
    def test_what_the_check_catches(self):
        meaning = {"id": "a", "kind_of": "gone", "wikidata": ""}
        link = {"list": "word", "id": "cat", "relation": "exact", "meaning": "b", "use": "main"}
        found = "\n".join(c.check([meaning], [link], {"word": ["cat", "dog"]}))
        for problem in ("parent gone", "unknown meaning b", "word dog: not linked"):
            self.assertIn(problem, found)

    def test_another_name_must_lead_to_a_picture_and_not_be_one(self):
        pictures = [{"name": "sled", "heading": "sled", "plural": "sleds"}]
        good = {"word": "sledge", "picture_ref": "sled"}
        self.assertEqual(c.check_other_names([good], pictures), [])
        bad = c.check_other_names([good, good, {"word": "Sleds", "picture_ref": "sleigh"}], pictures)
        self.assertEqual(bad, ["other name Sleds: there is no picture 'sleigh'",
                               "other name Sleds: is a picture's own name", "other name sledge: listed 2 times"])

    def test_the_committed_tables_hold_together(self):
        self.assertEqual(c.main(), [])


if __name__ == "__main__":
    unittest.main()
