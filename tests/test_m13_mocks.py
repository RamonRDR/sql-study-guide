import copy
import unittest

from scripts.mock_catalog import (CATALOG, DIMENSIONS, MANIFEST, MOCK_ENTRIES, SCHEMA, catalog_errors, render_all,
                                  validate_repository)
from scripts.validate import ROOT
from scripts.validate_curriculum import parse_json


def read(path):
    return parse_json((ROOT / path).read_text(encoding="utf-8"))


class M13MockTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read(CATALOG)
        cls.schema = read(SCHEMA)
        cls.manifest = read(MANIFEST)

    def test_repository_catalog_and_pages_are_valid(self):
        self.assertEqual(validate_repository(), [])

    def test_inventory_durations_and_rubric(self):
        records = self.catalog["records"]
        self.assertEqual([r["entryId"] for r in records], list(MOCK_ENTRIES))
        self.assertEqual([r["durationMinutes"] for r in records], self.manifest["inventory"]["mockMinutes"])
        for record in records:
            self.assertEqual(len(record["rounds"]), 3)
            self.assertEqual(record["openingMinutes"] + record["closingMinutes"]
                             + sum(r["minutes"] for r in record["rounds"]), record["durationMinutes"])
            self.assertTrue(all(tuple(r["evaluationAnchors"]) == DIMENSIONS for r in record["rounds"]))
        rubric = self.catalog["rubric"]
        self.assertEqual((rubric["roundMaximum"], rubric["sessionMaximum"]), (8, 24))
        self.assertEqual((rubric["satisfactory"], rubric["revise"]), (21, 15))

    def test_rendering_is_deterministic_and_trilingual(self):
        pages = render_all(self.catalog, self.manifest)
        self.assertEqual(len(pages), 9)
        self.assertEqual(pages, render_all(copy.deepcopy(self.catalog), self.manifest))
        for path, text in pages.items():
            self.assertEqual((ROOT / path).read_text(encoding="utf-8"), text)
        junior = pages["interviews/mocks/junior/README.md"]
        senior = pages["interviews/mocks/senior/README.md"]
        self.assertIn("**Total: 30 min**", junior)
        self.assertIn("| Total |  |  |  |  | /24 |", junior)
        self.assertIn("Previous: Technical interview questions", junior)
        self.assertIn("Next: Mid-level mock interview", junior)
        self.assertNotIn("Next:", senior)
        self.assertLess(junior.index("## Rounds"), junior.index("## Interviewer notes"))
        for record in self.catalog["records"]:
            for r in record["rounds"]:
                self.assertEqual(sum(text.count(f"### {r['id']} · ") for text in pages.values()), 6)

    def mutated(self, change):
        data = copy.deepcopy(self.catalog)
        change(data)
        return catalog_errors(data, self.schema, self.manifest)

    def test_invalid_catalogs_are_rejected(self):
        first = lambda d: d["records"][0]
        mutations = {
            "missing mock": lambda d: d["records"].pop(),
            "swapped entries": lambda d: d["records"].reverse(),
            "duration": lambda d: first(d).update(durationMinutes=35),
            "agenda sum": lambda d: first(d).update(openingMinutes=4),
            "difficulty": lambda d: first(d).update(difficulty="advanced"),
            "round count": lambda d: first(d)["rounds"].pop(),
            "round ID": lambda d: first(d)["rounds"][0].update(id="MJ01-R3"),
            "title differs from manifest": lambda d: first(d)["title"].update(en="Mock"),
            "unpublished source": lambda d: first(d)["rounds"][0].update(sourceIds=["m13.quiz-junior"]),
            "missing anchor": lambda d: first(d)["rounds"][0]["evaluationAnchors"].pop("S"),
            "missing locale": lambda d: first(d)["rounds"][0]["expectedFollowUp"].pop("es"),
            "no common errors": lambda d: first(d)["rounds"][0].update(commonErrors=[]),
            "duplicate round title": lambda d: first(d)["rounds"][1].update(title=first(d)["rounds"][0]["title"]),
            "answer repeats prompt": lambda d: first(d)["rounds"][0].update(modelAnswer=first(d)["rounds"][0]["prompt"]),
            "automatic assessment": lambda d: first(d).update(assessment="automatic"),
            "rubric changed": lambda d: d["rubric"].update(satisfactory=20),
            "unexpected field": lambda d: first(d).update(score=24),
        }
        for name, change in mutations.items():
            with self.subTest(name=name):
                self.assertNotEqual(self.mutated(change), [])

    def test_stale_page_is_reported(self):
        pages = render_all(self.catalog, self.manifest)
        path = next(iter(pages))
        data = copy.deepcopy(self.catalog)
        data["records"][0]["scenario"]["en"] += " Changed."
        self.assertNotEqual(render_all(data, self.manifest)[path], pages[path])


if __name__ == "__main__":
    unittest.main()
