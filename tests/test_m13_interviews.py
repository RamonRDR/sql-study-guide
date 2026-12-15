import copy
import unittest

from scripts.interview_catalog import (CATALOG, DIMENSIONS, MANIFEST, SCHEMA, catalog_errors, render_all,
                                       validate_repository)
from scripts.validate import ROOT
from scripts.validate_curriculum import parse_json


def read(path):
    return parse_json((ROOT / path).read_text(encoding="utf-8"))


class M13InterviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read(CATALOG)
        cls.schema = read(SCHEMA)
        cls.manifest = read(MANIFEST)

    def test_repository_catalog_and_pages_are_valid(self):
        self.assertEqual(validate_repository(), [])

    def test_inventory_budget_and_rubric(self):
        records = self.catalog["records"]
        counts = [sum(r["recommendedSeniority"] == level for r in records)
                  for level in ("junior", "mid-level", "senior")]
        self.assertEqual(counts, self.manifest["inventory"]["technicalQuestions"])
        self.assertTrue(all(r["assessment"] == "human-rubric" and r["format"] == "open" for r in records))
        self.assertTrue(all(tuple(r["evaluationAnchors"]) == DIMENSIONS for r in records))
        self.assertEqual(self.catalog["rubric"]["dimensions"], list(DIMENSIONS))

    def test_rendering_is_deterministic_and_trilingual(self):
        pages = render_all(self.catalog, self.manifest)
        self.assertEqual(len(pages), 3)
        self.assertEqual(pages, render_all(copy.deepcopy(self.catalog), self.manifest))
        for path, text in pages.items():
            self.assertEqual((ROOT / path).read_text(encoding="utf-8"), text)
            for record in self.catalog["records"]:
                self.assertEqual(text.count(f"### {record['id']} · "), 1)
            for heading in ("## Junior", "## Mid-level", "## Senior"):
                self.assertEqual(text.count("\n" + heading + "\n"), 1)
        self.assertIn("192", pages["interviews/questions/README.md"])
        self.assertIn("96 Senior", pages["interviews/questions/README.md"])

    def mutated(self, change):
        data = copy.deepcopy(self.catalog)
        change(data)
        return catalog_errors(data, self.schema, self.manifest)

    def test_invalid_catalogs_are_rejected(self):
        mutations = {
            "budget": lambda d: d["records"].pop(),
            "duplicate ID": lambda d: d["records"][1].update(id=d["records"][0]["id"]),
            "order": lambda d: d["records"][0].update(order=2),
            "seniority": lambda d: d["records"][0].update(recommendedSeniority="senior"),
            "unpublished source": lambda d: d["records"][0].update(sourceIds=["m13.mock-junior"]),
            "missing anchor": lambda d: d["records"][0]["evaluationAnchors"].pop("V"),
            "extra anchor": lambda d: d["records"][0]["evaluationAnchors"].update(X=d["records"][0]["title"]),
            "missing locale": lambda d: d["records"][0]["modelAnswer"].pop("pt-BR"),
            "no common errors": lambda d: d["records"][0].update(commonErrors=[]),
            "automatic assessment": lambda d: d["records"][0].update(assessment="automatic"),
            "rubric changed": lambda d: d["rubric"].update(satisfactory=6),
            "duplicate title": lambda d: d["records"][1].update(title=d["records"][0]["title"]),
            "answer repeats prompt": lambda d: d["records"][0].update(modelAnswer=d["records"][0]["prompt"]),
            "unexpected field": lambda d: d["records"][0].update(score=8),
        }
        for name, change in mutations.items():
            with self.subTest(name=name):
                self.assertNotEqual(self.mutated(change), [])

    def test_stale_page_is_reported(self):
        pages = render_all(self.catalog, self.manifest)
        path = next(iter(pages))
        data = copy.deepcopy(self.catalog)
        data["records"][0]["followUp"]["en"] += " Changed."
        self.assertNotEqual(render_all(data, self.manifest)[path], pages[path])


if __name__ == "__main__":
    unittest.main()
