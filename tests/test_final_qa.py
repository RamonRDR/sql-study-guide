import unittest

from scripts.final_qa import (NO_ROWS, anchor_errors, blocks, form_errors, locale_link_errors, parity_errors,
                              qa_errors, slugs, split, structure_errors, validate_repository)
from scripts.validate import ROOT

EN = """# Guide

[Setup](#setup-and-checks) · [Again](#notes-1) · [Other](other.md#first-step)

## Setup and checks

- one
- two

| a | b |
| --- | --- |

## Notes

## Notes

```sql
SELECT 1;
```

```text
id
(no rows)
```

[Site](https://example.com/)
"""


def localized(text, locale):
    """Translate prose only, the way a real locale page would."""
    marker = NO_ROWS[locale]
    return (text.replace("# Guide", "# Guia").replace("Setup and checks", "Preparo")
            .replace("#setup-and-checks", "#preparo")
            .replace("(no rows)", marker).replace("other.md#first-step", f"other.{locale}.md#passo"))


def tree():
    texts = {"guide.md": EN, "other.md": "# First step\n"}
    for locale in ("pt-BR", "es"):
        texts[f"guide.{locale}.md"] = localized(EN, locale)
        texts[f"other.{locale}.md"] = "# Passo\n"
    return texts


class FinalQaTests(unittest.TestCase):
    def test_repository_passes(self):
        errors, count = validate_repository(ROOT)
        self.assertEqual(errors, [])
        self.assertGreater(count, 500)

    def test_synthetic_tree_passes(self):
        self.assertEqual(qa_errors(tree()), [])

    def test_locale_mapping(self):
        self.assertEqual(split("README.md"), ("README.md", "en"))
        self.assertEqual(split("docs/localized/README.pt-BR.md"), ("README.md", "pt-BR"))
        self.assertEqual(split("docs/localized/sub/page.es.md"), ("docs/localized/sub/page.md", "es"))
        self.assertEqual(split("modules/m00/x/README.es.md"), ("modules/m00/x/README.md", "es"))

    def test_missing_locale_is_reported_and_templates_are_exempt(self):
        texts = tree()
        del texts["guide.es.md"]
        texts[".github/pull_request_template.md"] = "# Template\n"
        texts["extra.pt-BR.md"] = "# Extra\n"
        self.assertEqual(parity_errors(texts), ["extra.md: missing locale en", "extra.md: missing locale es",
                                                "guide.md: missing locale es"])

    def test_anchors(self):
        self.assertEqual(slugs("# `SELECT` *with* [links](x.md)?\n## A\n## A\n```\n# not a heading\n```\n"),
                         {"select-with-links", "a", "a-1"})
        for name, link in {"missing anchor": "#nowhere", "wrong case of repeat": "#notes-2",
                           "cross-page": "other.md#second-step"}.items():
            with self.subTest(name=name):
                texts = tree()
                texts["guide.md"] = texts["guide.md"].replace("[Site](https://example.com/)", f"[Bad]({link})")
                self.assertEqual(len(anchor_errors(texts)), 1, anchor_errors(texts))
        texts = tree()
        texts["guide.md"] += "\n```\n[Ignored](#inside-code)\n```\n"
        texts["guide.md"] = texts["guide.md"].replace("[Site](https://example.com/)", "[Up](#SETUP-AND-CHECKS)")
        self.assertEqual(anchor_errors(texts), [])

    def test_localized_page_links_to_its_own_locale(self):
        texts = tree()
        texts["guide.es.md"] = texts["guide.es.md"].replace("other.es.md#passo", "other.md#first-step")
        self.assertEqual(locale_link_errors(texts), ["guide.es.md: links to the en page other.md#first-step"])
        texts = tree()
        switcher = "[English](guide.md) · [Português](guide.pt-BR.md) · [Español](guide.es.md)\n"
        texts["guide.md"] = switcher + EN
        for locale in ("pt-BR", "es"):
            texts[f"guide.{locale}.md"] = switcher + localized(EN, locale)
        self.assertEqual(qa_errors(texts), [])

    def test_structure_mutations_are_reported(self):
        mutations = {
            "heading levels": ("## Notes\n\n## Notes", "### Notes\n\n## Notes"),
            "code blocks": ("SELECT 1;", "SELECT 2;"),
            "table rows": ("| --- | --- |\n", "--- ---\n"),
            "list items": ("- two\n", "two\n"),
            "local link targets": ("[Again](#notes-1)", "[Again](other.pt-BR.md)"),
            "external links": ("https://example.com/", "https://example.org/"),
        }
        for key, (old, new) in mutations.items():
            with self.subTest(key=key):
                texts = tree()
                self.assertIn(old, texts["guide.pt-BR.md"])
                texts["guide.pt-BR.md"] = texts["guide.pt-BR.md"].replace(old, new, 1)
                self.assertEqual(structure_errors(texts), [f"guide.pt-BR.md: {key} differ from guide.md"])

    def test_removed_line_in_any_list_form_is_reported(self):
        for items in ("1) First step\n2) Second step\n", "> - First step\n> - Second step\n",
                      "-\tFirst step\n-\tSecond step\n", "First step\n\nSecond step\n"):
            with self.subTest(items=items):
                texts = tree()
                for path in [p for p in texts if p.startswith("guide")]:
                    texts[path] += "\n" + items
                self.assertEqual(qa_errors(texts), [])
                texts["guide.es.md"] = texts["guide.es.md"].replace(items.split("\n")[-2] + "\n", "")
                self.assertIn("guide.es.md: prose lines differ from guide.md", structure_errors(texts))

    def test_empty_result_marker_is_the_only_translated_code_line(self):
        texts = tree()
        texts["guide.es.md"] = texts["guide.es.md"].replace(NO_ROWS["es"], NO_ROWS["pt-BR"])
        self.assertEqual(structure_errors(texts), ["guide.es.md: code blocks differ from guide.md"])
        texts = tree()
        texts["guide.pt-BR.md"] = texts["guide.pt-BR.md"].replace(NO_ROWS["pt-BR"], NO_ROWS["en"])
        self.assertEqual(structure_errors(texts), ["guide.pt-BR.md: code blocks differ from guide.md"])
        texts = tree()
        texts["guide.pt-BR.md"] = texts["guide.pt-BR.md"].replace("SELECT 1;", NO_ROWS["pt-BR"])
        self.assertEqual(structure_errors(texts), ["guide.pt-BR.md: code blocks differ from guide.md"])

    def test_indented_and_setext_headings(self):
        self.assertEqual(slugs("   ## Indented ##\nTitle\n=====\nSub title\n---\n\n---\n- item\n---\n"),
                         {"indented", "title", "sub-title"})
        texts = tree()
        texts["guide.pt-BR.md"] = texts["guide.pt-BR.md"].replace("## Notes\n\n## Notes", "## Notes\nNotes\n=====")
        self.assertEqual(structure_errors(texts), ["guide.pt-BR.md: heading levels differ from guide.md",
                                                   "guide.pt-BR.md: prose lines differ from guide.md"])

    def test_unsupported_link_forms_and_images(self):
        forms = {"reference definition": "[site]: https://example.com/", "definition without space": "[o]:other.md#x",
                 "definition with tab": "[o]:\tother.md", "reference link": "[Wrong][o]",
                 "collapsed reference": "[o][]",
                 "titled link": '[Wrong](other.md#missing "See more")', "spaced title": "[Wrong] (other.md)",
                 "angle destination": "[Wrong](<other.md>)", "link across lines": "[Wrong\nlocale](other.md)",
                 "autolink": "See <https://example.com/>.", "html link": '<a href="x.md">x</a>'}
        for name, line in forms.items():
            with self.subTest(name=name):
                texts = tree()
                texts["guide.md"] += "\n" + line + "\n"
                self.assertEqual(len(form_errors(texts, set(texts))), 1, form_errors(texts, set(texts)))
        texts = tree()
        texts["guide.md"] += "\nUse `[a](b)` and ``x](y`` in code spans.\n"
        self.assertEqual(form_errors(texts, set(texts)), [])
        texts = tree()
        for path in [p for p in texts if p.startswith("guide")]:
            texts[path] += "\n![Logo](logo.png)\n\n```text\n<a href=\"code-is-fine\">\n```\n"
        self.assertEqual(qa_errors(texts, set(texts) | {"logo.png"}), [])
        self.assertEqual(qa_errors(texts), [f"guide{s}.md: missing image logo.png" for s in (".es", "", ".pt-BR")])
        texts["guide.es.md"] = texts["guide.es.md"].replace("logo.png", "logo-es.png")
        self.assertEqual(structure_errors(texts), ["guide.es.md: images differ from guide.md"])

    def test_indented_fences_are_code(self):
        self.assertEqual(blocks("  ```sql\n  SELECT 1;\n  ```\n# After\n")[1], [("sql", "  SELECT 1;")])
        texts = tree()
        for path in [p for p in texts if p.startswith("guide")]:
            texts[path] += "\n- Step\n\n    ```sql\n    SELECT 1;\n    ```\n"
        self.assertEqual(qa_errors(texts), [])
        texts["guide.es.md"] = texts["guide.es.md"].replace("    SELECT 1;\n    ```",
                                                            "    DELETE FROM products;\n    ```")
        self.assertEqual(structure_errors(texts), ["guide.es.md: code blocks differ from guide.md"])

    def test_blockquoted_and_tab_indented_fences_are_code(self):
        for opening, closing in (("> ```sql", "> ```"), ("> > ~~~sql", "> > ~~~"), ("\t```sql", "\t```"),
                                 ("- > ```sql", "  > ```")):
            with self.subTest(opening=opening):
                texts = tree()
                for path in [p for p in texts if p.startswith("guide")]:
                    texts[path] += f"\n{opening}\n> SELECT 1;\n{closing}\n"
                self.assertEqual(qa_errors(texts), [])
                texts["guide.es.md"] = texts["guide.es.md"].replace("> SELECT 1;", "> DELETE FROM products;")
                self.assertEqual(structure_errors(texts), ["guide.es.md: code blocks differ from guide.md"])

    def test_indented_code_blocks_are_refused(self):
        for block in ("\n    SELECT 1;\n", "\n\tSELECT 1;\n", "\n>     SELECT 1;\n"):
            with self.subTest(block=block):
                texts = tree()
                texts["guide.md"] += block
                self.assertEqual(len(form_errors(texts, set(texts))), 1, form_errors(texts, set(texts)))
        texts = tree()
        texts["guide.md"] += "\n- Step\n\n    ```sql\n    SELECT 1;\n    ```\n\n> Quoted note\n"
        self.assertEqual(form_errors(texts, set(texts)), [])

    def test_unclosed_fence_is_not_equal_to_a_closed_one(self):
        self.assertNotEqual(blocks("```sql\nSELECT 1;\n")[1], blocks("```sql\nSELECT 1;\n```\n")[1])


if __name__ == "__main__":
    unittest.main()
