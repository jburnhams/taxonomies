import unittest

from tools import build_meanings as b
from tools import check_meanings as c


class Settle(unittest.TestCase):
    def test_american_words_are_used_and_have_a_british_one(self):
        good = {"word": "truck", "british": "lorry"}
        self.assertEqual(c.check_american_words([good], {"truck"}), [])
        bad = c.check_american_words([good, good, {"word": "faucet", "british": "faucet"}], {"truck"})
        self.assertEqual(len(bad), 3)

    def test_a_picture_word_names_a_concept(self):
        rows = [{"id": "a", "picture_ref": "cow"}, {"id": "b", "picture_ref": "nothing"}]
        self.assertEqual(c.check_picture_refs(rows, {"cow"}), ["picture word b: there is no concept 'nothing'"])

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

    def test_a_key_concept_needs_a_level_a_group_and_a_meaning_of_its_own(self):
        links = [{"list": "word", "id": w, "use": "main", "meaning": m} for w, m in (("cup", "a"), ("mug", "b"), ("beaker", "a"))]
        row = {"group": "home", "level": "1"}
        good = [{"word": "cup", **row}, {"word": "mug", **row}]
        self.assertEqual(c.check_key_concepts(good, links), [])
        bad = c.check_key_concepts([*good, {"word": "beaker", **row}, {"word": "jug", "group": "", "level": "4"}], links)
        self.assertEqual(bad, ["key concept jug: level '4' is not 1, 2 or 3", "key concept jug: has no group",
                               "key concept beaker: means the same as cup", "key concept jug: has no main meaning in links.csv"])

    def test_the_committed_tables_hold_together(self):
        self.assertEqual(c.main(), [])


if __name__ == "__main__":
    unittest.main()
