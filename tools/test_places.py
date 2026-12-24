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

    def test_the_committed_tables_hold_together(self):
        folder = pathlib.Path(__file__).resolve().parent.parent / "data" / "places"
        self.assertEqual(check_places.check(folder), [])


if __name__ == "__main__":
    unittest.main()
