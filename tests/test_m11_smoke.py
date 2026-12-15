import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m09_smoke, m11_smoke, sql_cases

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = {
    "en": ("Objective", "Prerequisites", "Scenario", "Tasks", "Expected results", "Validation",
           "Reference solution", "Rubric", "Safety", "Navigation"),
    "pt-BR": ("Objetivo", "Pré-requisitos", "Cenário", "Tarefas", "Resultados esperados", "Validação",
              "Solução de referência", "Rubrica", "Segurança", "Navegação"),
    "es": ("Objetivo", "Prerrequisitos", "Escenario", "Tareas", "Resultados esperados", "Validación",
           "Solución de referencia", "Rúbrica", "Seguridad", "Navegación"),
}


def squeeze(text):
    return re.sub(r"\s+", "", text)


def projects():
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return manifest["modules"][11]["entries"]


class M11SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m11_smoke.CASES, "M11")

    def test_cases_continue_in_one_sqlite_connection(self):
        sql_cases.sqlite_sequence(m11_smoke.CASES)

    def test_sqlite_plans_pass(self):
        with patch("builtins.print"):
            m09_smoke.run_sqlite_plans("M11", m11_smoke.PLANS)

    def test_sqlite_order_session_passes(self):
        with patch("builtins.print"):
            m11_smoke.run_order_sessions("M11")

    def test_sqlite_resets_pass(self):
        with patch("builtins.print"):
            m11_smoke.run_sqlite_resets("M11")

    def test_python_access_layer_passes(self):
        with patch("builtins.print"):
            m11_smoke.run_access_layer("M11")

    def test_names_are_unique_and_cover_an_engine(self):
        for checks in (m11_smoke.CASES, m11_smoke.PLANS):
            names = [check["name"] for check in checks]
            self.assertEqual(len(names), len(set(names)))
            for check in checks:
                self.assertFalse(check["sqlite"] is None and check["postgresql"] is None, check["name"])

    def test_order_session_maps_transaction_control(self):
        mapped = m11_smoke.order_session_statements()
        self.assertIn("SAVEPOINT order_start;", mapped)
        self.assertIn("RELEASE SAVEPOINT order_start;", mapped)
        self.assertIn("ROLLBACK TO SAVEPOINT order_start;", mapped)
        self.assertNotIn("BEGIN;", mapped)

    def test_projects_follow_the_template(self):
        for entry in projects():
            for locale, sections in SECTIONS.items():
                with self.subTest(project=entry["id"], locale=locale):
                    text = (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                    headings = tuple(re.findall(r"^## (.+)$", text, re.M))
                    self.assertEqual(headings, sections)
                    self.assertTrue(text.startswith("# " + entry["titles"][locale] + "\n"))
                    self.assertIn(entry["objectives"][locale][0], text)
                    self.assertNotIn("<", re.sub(r"```.*?```", "", text, flags=re.S))

    def test_examples_appear_verbatim_in_every_locale(self):
        examples = []
        for case in m11_smoke.CASES:
            examples.extend(statement + ";" for statement in (*case["setup"], case["sql"]))
        for check in m11_smoke.PLANS:
            examples.extend(statement + ";" for statement in check["setup"])
            examples.append(check["sqlite_statement"] + ";")
            examples.append(check["postgresql_statement"] + ";")
        examples.extend(statement + ";" for statement, _ in m11_smoke.ORDER_SESSION)
        examples.extend(statement + ";" for statement in m11_smoke.APP_ROLES)
        examples.extend(statement + ";" for _, _, cleanup in m11_smoke.RESETS for statement in cleanup)
        examples.extend(content for _, content in m11_smoke.ACCESS_FILES)
        examples.append(m11_smoke.ACCESS_OUTPUT)
        for locale in SECTIONS:
            text = squeeze("".join((ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                                   for entry in projects()))
            for example in examples:
                with self.subTest(locale=locale, example=example[:60]):
                    self.assertIn(squeeze(example), text)

    def test_plan_checks_assert_no_costs_or_timings(self):
        for check in m11_smoke.PLANS:
            self.assertIn("COSTS OFF", check["postgresql_statement"], check["name"])
            for fragment in (*(check["sqlite"] or ()), *(check["postgresql"] or ())):
                self.assertNotIn("cost=", fragment)
                self.assertNotIn("time=", fragment)


if __name__ == "__main__":
    unittest.main()
