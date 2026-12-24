import pathlib
import unittest

from tools import build_places as b
from tools import check_places

SQUARE = lambda x: {"type": "Polygon", "coordinates": [[[x, 0], [x + 1, 0], [x + 1, 1], [x, 1], [x, 0]]]}


class Places(unittest.TestCase):
    def test_neighbours_share_an_edge_and_corners_do_not_count(self):
        corner = {"type": "Polygon", "coordinates": [[[2, 1], [3, 1], [3, 2], [2, 1]]]}
        self.assertEqual(b.land_borders([("a", SQUARE(0)), ("b", SQUARE(1)), ("c", corner)]), {("a", "b")})

    def test_menu_labels_are_spelled_out(self):
        self.assertEqual(b.plain("St. Kitts & Nevis"), "Saint Kitts and Nevis")

    def test_only_money_and_languages_in_use_today_count(self):
        money = {"FR": [{"FRF": {"_from": "1960-01-01", "_to": "2002-02-17"}}, {"EUR": {"_from": "1999-01-01"}}],
                 "CH": [{"CHE": {"_tender": "false"}}]}
        spoken = {"FR": {"languagePopulation": {"fr": {"_officialStatus": "official"}, "en": {}}}}
        found = b.facts({"FR": "Q142", "CH": "Q39"}, money, {"EUR": {"displayName": "Euro"}}, spoken, {"fr": "French"})
        self.assertEqual([(f["id"], f["code"], f["status"]) for f in found], [("Q142", "EUR", ""), ("Q142", "fr", "official")])

    def test_the_committed_tables_hold_together(self):
        folder = pathlib.Path(__file__).resolve().parent.parent / "data" / "places"
        self.assertEqual(check_places.check(folder), [])


if __name__ == "__main__":
    unittest.main()
