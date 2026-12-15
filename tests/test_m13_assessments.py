import copy
import unittest
from unittest.mock import patch

from scripts import m13_smoke, sql_cases
from scripts.assessment_catalog import (CATALOG, MANIFEST, SCHEMA, catalog_errors, render_all,
                                        validate_repository)
from scripts.validate import ROOT
from scripts.validate_curriculum import parse_json


def read(path):
    return parse_json((ROOT / path).read_text(encoding="utf-8"))


class M13AssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read(CATALOG)
        cls.schema = read(SCHEMA)
        cls.manifest = read(MANIFEST)

    def quiz(self, data, fmt):
        return next(r for r in data["records"] if r["kind"] == "quiz" and r["format"] == fmt)

    def exercise(self, data):
        return next(r for r in data["records"] if r["kind"] == "exercise")

    def test_repository_catalog_and_pages_are_valid(self):
        self.assertEqual(validate_repository(), [])

    def test_inventory_budget(self):
        records = self.catalog["records"]
        levels = ("junior", "mid-level", "senior")
        quizzes = [sum(r["kind"] == "quiz" and r["recommendedSeniority"] == level for r in records)
                   for level in levels]
        exercises = [sum(r["kind"] == "exercise" and r["recommendedSeniority"] == level for r in records)
                     for level in levels]
        self.assertEqual(quizzes, self.manifest["inventory"]["quizzes"])
        self.assertEqual(exercises, self.manifest["inventory"]["exercises"])
        self.assertEqual({r["format"] for r in records if r["kind"] == "quiz"}, {"choice", "boolean", "text"})
        self.assertTrue(all(r["format"] == "query" for r in records if r["kind"] == "exercise"))

    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m13_smoke.build_cases(self.catalog), "M13")

    def test_every_exercise_and_check_has_a_case(self):
        cases = m13_smoke.build_cases(self.catalog)
        names = {c["name"] for c in cases}
        expected = {r["id"] for r in self.catalog["records"] if r["kind"] == "exercise" or "check" in r}
        self.assertEqual(names, expected)
        for engine in ("sqlite", "postgresql"):
            covered = {c["name"] for c in cases if c[engine] is not None}
            self.assertEqual(covered, expected, engine)

    def test_unordered_exercise_is_wrapped(self):
        record = next(r for r in self.catalog["records"] if r["kind"] == "exercise" and not r["ordered"])
        case = next(c for c in m13_smoke.build_cases(self.catalog) if c["name"] == record["id"])
        self.assertTrue(case["sql"].startswith("SELECT * FROM ("))
        self.assertTrue(case["sql"].endswith("ORDER BY " + ", ".join(
            str(i + 1) for i in range(len(record["columns"])))))

    def test_wrong_expectation_fails(self):
        data = copy.deepcopy(self.catalog)
        self.exercise(data)["expected"]["rows"][0][0] = "changed"
        case = next(c for c in m13_smoke.build_cases(data) if c["name"] == self.exercise(data)["id"])
        with self.assertRaises(RuntimeError):
            sql_cases.sqlite_case(case)

    def test_rendering_is_deterministic_and_trilingual(self):
        pages = render_all(self.catalog, self.manifest)
        self.assertEqual(len(pages), 12)
        self.assertEqual(pages, render_all(copy.deepcopy(self.catalog), self.manifest))
        for path, text in pages.items():
            self.assertEqual((ROOT / path).read_text(encoding="utf-8"), text)
        for record in self.catalog["records"]:
            entry = next(e for m in self.manifest["modules"] for e in m["entries"] if e["id"] == record["entryId"])
            for path in entry["localizedPaths"].values():
                self.assertEqual(pages[path].count(f"### {record['id']} · "), 1)
                self.assertEqual(pages[path].count(f"**{record['id']} · "), 1)

    def test_psql_meta_commands_keep_one_backslash(self):
        records = {r["id"]: r for r in self.catalog["records"]}
        self.assertEqual(records["QJ05"]["options"][3]["code"], "\\q")
        self.assertEqual(records["QM57"]["options"][0]["code"], "\\set ON_ERROR_STOP on")
        pages = render_all(self.catalog, self.manifest)
        self.assertIn("- D. `\\q`\n", pages["quizzes/junior/README.md"])
        self.assertIn("- A. `\\set ON_ERROR_STOP on`\n", pages["quizzes/mid/README.md"])
        self.assertNotIn("\\\\", "".join(pages.values()))

    def mutated(self, change):
        data = copy.deepcopy(self.catalog)
        change(data)
        return catalog_errors(data, self.schema, self.manifest)

    def test_invalid_catalogs_are_rejected(self):
        text_with_check = lambda d: next(r for r in d["records"] if r["format"] == "text" and "check" in r)
        mutations = {
            "budget": lambda d: d["records"].pop(),
            "duplicate ID": lambda d: d["records"][1].update(id=d["records"][0]["id"]),
            "order": lambda d: d["records"][0].update(order=2),
            "seniority": lambda d: d["records"][0].update(recommendedSeniority="senior"),
            "entry": lambda d: d["records"][0].update(entryId="m13.exercises"),
            "unpublished source": lambda d: d["records"][0].update(sourceIds=["m13.technical-questions"]),
            "missing locale": lambda d: d["records"][0]["title"].pop("es"),
            "unexpected field": lambda d: d["records"][0].update(extra="x"),
            "choice answer": lambda d: self.quiz(d, "choice")["answer"].update(value="E"),
            "choice options": lambda d: self.quiz(d, "choice")["options"].pop(),
            "option letters": lambda d: self.quiz(d, "choice")["options"].reverse(),
            "boolean answer": lambda d: self.quiz(d, "boolean")["answer"].update(value="false"),
            "answer kind": lambda d: self.quiz(d, "boolean")["answer"].update(kind="choice"),
            "options on text": lambda d: self.quiz(d, "text").update(options=self.quiz(d, "choice")["options"]),
            "text normalization": lambda d: self.quiz(d, "text")["answer"].pop("normalization"),
            "check disagrees": lambda d: text_with_check(d)["answer"].update(accepted=["999"]),
            "two statements": lambda d: self.exercise(d)["solutions"].update(sqlite="SELECT 1; SELECT 2"),
            "missing solution": lambda d: self.exercise(d)["solutions"].pop("postgresql"),
            "row width": lambda d: self.exercise(d)["expected"]["rows"][0].append("x"),
            "ordered type": lambda d: self.exercise(d).update(ordered=1),
            "exercise with options": lambda d: self.exercise(d).update(options=[]),
            "quiz without answer": lambda d: d["records"][0].pop("answer"),
            "missing format": lambda d: [r.update(format="choice") for r in d["records"]
                                         if r["kind"] == "quiz" and r["recommendedSeniority"] == "senior"
                                         and r["format"] == "boolean"],
        }
        for name, change in mutations.items():
            with self.subTest(name=name):
                self.assertNotEqual(self.mutated(change), [])

    def test_stale_page_is_reported(self):
        pages = render_all(self.catalog, self.manifest)
        path = next(iter(pages))
        data = copy.deepcopy(self.catalog)
        data["records"][0]["prompt"]["en"] += " Changed."
        self.assertNotEqual(render_all(data, self.manifest)[path], pages[path])


if __name__ == "__main__":
    unittest.main()
