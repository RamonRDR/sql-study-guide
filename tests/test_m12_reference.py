import copy
import unittest
from unittest.mock import patch

from scripts import m12_smoke, sql_cases
from scripts.reference_catalog import (CATALOG, MANIFEST, SCHEMA, catalog_errors, render_all,
                                       validate_repository)
from scripts.validate import ROOT
from scripts.validate_curriculum import parse_json


def read(path):
    return parse_json((ROOT / path).read_text(encoding="utf-8"))


class M12ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read(CATALOG)
        cls.schema = read(SCHEMA)
        cls.manifest = read(MANIFEST)

    def test_repository_catalog_and_pages_are_valid(self):
        self.assertEqual(validate_repository(), [])

    def test_budget_and_statuses(self):
        records = self.catalog["records"]
        self.assertEqual(len(records), 100)
        categories = self.manifest["modules"][12]["entries"]
        self.assertEqual([sum(r["categoryId"] == c["id"] for r in records) for c in categories],
                         [c["targetOperations"] for c in categories])
        verified = {engine: sum(r["variants"][i]["status"] == "verified" for r in records)
                    for i, engine in ((1, "sqlite"), (2, "postgresql"))}
        self.assertEqual(verified, {"sqlite": 89, "postgresql": 91})

    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m12_smoke.build_cases(self.catalog), "M12")

    def test_shared_and_split_cases(self):
        cases = {(c["name"], c["sqlite"] is None, c["postgresql"] is None)
                 for c in m12_smoke.build_cases(self.catalog)}
        self.assertIn(("m12.querying.select-columns", False, False), cases)
        self.assertIn(("m12.querying.fetch-first", True, False), cases)
        self.assertIn(("m12.text-date-functions.format-date", False, True), cases)
        self.assertIn(("m12.text-date-functions.format-date", True, False), cases)

    def test_older_sqlite_expects_documented_error(self):
        old = {c["name"]: c["sqlite"] for c in m12_smoke.build_cases(self.catalog, (3, 35, 5))}
        new = {c["name"]: c["sqlite"] for c in m12_smoke.build_cases(self.catalog, (3, 39, 0))}
        gated = {r["intentId"] for r in self.catalog["records"] if "minimumVersion" in r["variants"][1]}
        self.assertEqual(gated, {"m12.joins-set-operations.right-join", "m12.joins-set-operations.full-join"})
        for name in gated:
            self.assertIsInstance(old[name], sql_cases.Error)
            self.assertIsInstance(new[name], list)
        self.assertEqual({n for n, v in old.items() if isinstance(v, sql_cases.Error)} - gated,
                         {n for n, v in new.items() if isinstance(v, sql_cases.Error)})

    def test_rendering_is_deterministic_and_trilingual(self):
        pages = render_all(self.catalog, self.manifest)
        self.assertEqual(len(pages), 36)
        self.assertEqual(pages, render_all(copy.deepcopy(self.catalog), self.manifest))
        for path, text in pages.items():
            self.assertEqual((ROOT / path).read_text(encoding="utf-8"), text)
            for record in self.catalog["records"]:
                if path.startswith("reference/" + record["categoryId"].split(".")[1] + "/"):
                    self.assertIn("`" + record["intentId"] + "`", text)

    def mutated(self, change):
        data = copy.deepcopy(self.catalog)
        change(data)
        return catalog_errors(data, self.schema, self.manifest)

    def test_invalid_catalogs_are_rejected(self):
        def variant(index, engine):
            return lambda d: d["records"][index]["variants"][engine]

        mutations = {
            "duplicate ID": lambda d: d["records"][1].update(intentId=d["records"][0]["intentId"]),
            "budget": lambda d: d["records"].pop(),
            "order": lambda d: d["records"][0].update(order=2),
            "category": lambda d: d["records"][0].update(categoryId="m12.aggregation"),
            "unpublished source": lambda d: d["records"][0].update(sourceIds=["m13.exercises"]),
            "variant order": lambda d: d["records"][0]["variants"].reverse(),
            "standard without syntax": lambda d: variant(0, 0)(d).pop("syntax"),
            "status for engine": lambda d: variant(0, 0)(d).update(status="verified"),
            "verified without result": lambda d: variant(0, 1)(d).pop("expected"),
            "two statements": lambda d: variant(0, 1)(d).update(example="SELECT 1; SELECT 2"),
            "unknown evidence": lambda d: next(r for r in d["records"] if r["variants"][1]["status"] == "documentary")
                                          ["variants"][1].update(evidence="m10.unknown-lesson"),
            "unsupported without note": lambda d: next(r for r in d["records"] if r["variants"][1]["status"] == "unsupported").pop("note"),
            "missing locale": lambda d: d["records"][0]["title"].pop("es"),
            "unexpected field": lambda d: d["records"][0].update(extra=True),
            "minimum version on PostgreSQL": lambda d: variant(0, 2)(d).update(minimumVersion="3.39.0"),
            "minimum version below floor": lambda d: variant(0, 1)(d).update(minimumVersion="3.30.0"),
        }
        for name, change in mutations.items():
            with self.subTest(name=name):
                self.assertNotEqual(self.mutated(change), [])

    def test_stale_page_is_reported(self):
        pages = render_all(self.catalog, self.manifest)
        path = next(iter(pages))
        data = copy.deepcopy(self.catalog)
        data["records"][0]["intent"]["en"] += " Changed."
        self.assertNotEqual(render_all(data, self.manifest)[path], pages[path])

    def test_duplicate_json_key_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_json('{"records": [], "records": []}')


if __name__ == "__main__":
    unittest.main()
