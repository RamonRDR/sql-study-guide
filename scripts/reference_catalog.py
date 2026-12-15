"""SQL reference catalog (M12): stdlib-only validation and Markdown rendering.

curriculum/reference-catalog.json is the single source of the reference.
The 36 localized pages under reference/ are generated from it and must match
byte for byte. Run `python -m scripts.reference_catalog --write` after editing
the catalog, then `python -m scripts.reference_catalog` to validate.
"""
import sys

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json, schema_errors

CATALOG = "curriculum/reference-catalog.json"
SCHEMA = "schemas/reference-catalog.schema.json"
SPEC = "docs/specs/sql-reference/README"
ENGINES = ("standard", "sqlite", "postgresql")
ENGINE_STATUSES = {"standard": ("standard", "extension"),
                   "sqlite": ("verified", "documentary", "unsupported"),
                   "postgresql": ("verified", "documentary", "unsupported")}
SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
GUIDE = {"en": "../../README.md", "pt-BR": "../../docs/localized/README.pt-BR.md",
         "es": "../../docs/localized/README.es.md"}
STANDARD_NAME = {"en": "Standard SQL", "pt-BR": "SQL padrão", "es": "SQL estándar"}
ENGINE_NAMES = {"sqlite": "SQLite", "postgresql": "PostgreSQL"}
LABELS = {
    "en": {"objective": "Objective", "scope": "Scope", "operations": "Operations", "nav": "Navigation",
           "guide": "Guide", "previous": "Previous", "next": "Next", "lessons": "Related lessons",
           "catalog": "Canonical catalog", "spec": "Technical specification", "effect": "Effect",
           "note": "Note", "result": "Result", "error": "Expected error containing", "evidence": "Evidence",
           "none": "none", "statuses": "Statuses",
           "intro": "One entry per logical operation, with a Standard SQL form and SQLite and PostgreSQL variants. "
                    "Examples run on the fictional practice dataset; similar syntax is never taken as proof of "
                    "equivalent behaviour, and each difference is stated in a note."},
    "pt-BR": {"objective": "Objetivo", "scope": "Escopo", "operations": "Operações", "nav": "Navegação",
              "guide": "Guia", "previous": "Anterior", "next": "Próximo", "lessons": "Aulas relacionadas",
              "catalog": "Catálogo canônico", "spec": "Especificação técnica", "effect": "Efeito",
              "note": "Nota", "result": "Resultado", "error": "Erro esperado contendo", "evidence": "Evidência",
              "none": "nenhuma", "statuses": "Status",
              "intro": "Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e "
                       "PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é "
                       "tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota."},
    "es": {"objective": "Objetivo", "scope": "Alcance", "operations": "Operaciones", "nav": "Navegación",
           "guide": "Guía", "previous": "Anterior", "next": "Siguiente", "lessons": "Lecciones relacionadas",
           "catalog": "Catálogo canónico", "spec": "Especificación técnica", "effect": "Efecto",
           "note": "Nota", "result": "Resultado", "error": "Error esperado que contiene", "evidence": "Evidencia",
           "none": "ninguna", "statuses": "Estados",
           "intro": "Una entrada por operación lógica, con una forma en SQL estándar y variantes para SQLite y "
                    "PostgreSQL. Los ejemplos se ejecutan sobre el dataset ficticio de práctica; una sintaxis "
                    "parecida nunca se toma como prueba de un comportamiento equivalente, y cada diferencia se "
                    "indica en una nota."},
}


def manifest_index(manifest):
    entries = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    categories = next(m for m in manifest["modules"] if m["id"] == "M12")["entries"]
    return entries, categories


def lesson_link(entry, locale):
    return f"[{entry['titles'][locale]}](../../{entry['localizedPaths'][locale]})"


def example_block(variant):
    statements = variant.get("setup", []) + [variant["example"]]
    lines = [s if s.rstrip().endswith(";") else s + ";" for s in statements]
    return "```sql\n" + "\n".join(lines) + "\n```"


def expected_block(variant, labels):
    expected = variant["expected"]
    if "error" in expected:
        return f"{labels['error']}: `{expected['error']}`"
    body = "\n".join(" | ".join(row) for row in expected["rows"])
    return f"{labels['result']}:\n\n```text\n{body}\n```"


def same_engine_variants(a, b):
    keys = ("status", "setup", "example", "expected", "evidence")
    return a["status"] in ("verified", "documentary") and all(a.get(k) == b.get(k) for k in keys)


def engine_section(names, variant, catalog, entries, locale, labels):
    status = variant["status"]
    head = f"**{' · '.join(ENGINE_NAMES[n] for n in names)}** · `{status}`"
    if "minimumVersion" in variant:
        head += f" · SQLite {variant['minimumVersion']}+"
    if status == "unsupported":
        return [head + ". " + catalog["statuses"]["unsupported"][locale]]
    parts = [head, example_block(variant)]
    if status == "verified":
        parts.append(expected_block(variant, labels))
    else:
        evidence = variant["evidence"]
        target = labels["none"] if evidence == "none" else lesson_link(entries[evidence], locale)
        parts.append(f"{labels['evidence']}: {target}")
    return parts


def render_record(record, catalog, entries, locale):
    labels = LABELS[locale]
    standard, sqlite, postgresql = record["variants"]
    parts = [f"### {record['title'][locale]} · `{record['intentId']}`", record["intent"][locale],
             f"{labels['effect']}: {catalog['effects'][record['effect']][locale]} · {labels['lessons']}: "
             + " · ".join(lesson_link(entries[s], locale) for s in record["sourceIds"])]
    if standard["status"] == "standard":
        parts.append(f"**{STANDARD_NAME[locale]}** · `standard`: `{standard['syntax']}`")
    else:
        parts.append(f"**{STANDARD_NAME[locale]}** · `extension`. {catalog['statuses']['extension'][locale]}")
    if same_engine_variants(sqlite, postgresql):
        parts.extend(engine_section(("sqlite", "postgresql"), sqlite, catalog, entries, locale, labels))
    else:
        parts.extend(engine_section(("sqlite",), sqlite, catalog, entries, locale, labels))
        parts.extend(engine_section(("postgresql",), postgresql, catalog, entries, locale, labels))
    if "note" in record:
        parts.append(f"{labels['note']}: {record['note'][locale]}")
    return parts


def render_category(index, catalog, manifest, locale):
    entries, categories = manifest_index(manifest)
    category = categories[index]
    labels = LABELS[locale]
    suffix = SUFFIX[locale]
    records = [r for r in catalog["records"] if r["categoryId"] == category["id"]]
    sources = []
    for record in records:
        sources.extend(s for s in record["sourceIds"] if s not in sources)
    statuses = "\n".join(f"- `{name}`: {text[locale]}" for name, text in catalog["statuses"].items())
    parts = [f"# {category['titles'][locale]}",
             "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)",
             f"## {labels['objective']}", "\n".join(category["objectives"][locale]),
             f"## {labels['scope']}", labels["intro"],
             f"{labels['statuses']}:\n\n{statuses}",
             f"{labels['lessons']}: " + " · ".join(lesson_link(entries[s], locale) for s in sources),
             f"[{labels['catalog']}](../../{CATALOG}) · [{labels['spec']}](../../{SPEC}{suffix}.md)",
             f"## {labels['operations']}"]
    for record in records:
        parts.extend(render_record(record, catalog, entries, locale))
    nav = [f"[{labels['guide']}]({GUIDE[locale]})"]
    slug = lambda entry: entry["id"].split(".", 1)[1]
    if index > 0:
        prev = categories[index - 1]
        nav.append(f"[{labels['previous']}: {prev['titles'][locale]}](../{slug(prev)}/README{suffix}.md)")
    if index < len(categories) - 1:
        nxt = categories[index + 1]
        nav.append(f"[{labels['next']}: {nxt['titles'][locale]}](../{slug(nxt)}/README{suffix}.md)")
    parts.extend([f"## {labels['nav']}", " · ".join(nav)])
    return "\n\n".join(parts) + "\n"


def render_all(catalog, manifest):
    _, categories = manifest_index(manifest)
    return {category["localizedPaths"][locale]: render_category(i, catalog, manifest, locale)
            for i, category in enumerate(categories) for locale in LOCALES}


def catalog_errors(catalog, schema, manifest):
    errors = schema_errors(catalog, schema)
    if errors:
        return errors
    entries, categories = manifest_index(manifest)
    lessons = {eid for eid, e in entries.items() if e["type"] == "lesson" and e["status"] == "published"}
    records = catalog["records"]
    ids = [r["intentId"] for r in records]
    if len(set(ids)) != len(ids):
        errors.append("duplicate intent ID")
    expected_order = [c["id"] for c in categories for _ in range(c["targetOperations"])]
    if [r["categoryId"] for r in records] != expected_order:
        errors.append("category order or operation budget mismatch")
    position = {}
    for record in records:
        rid, cid = record["intentId"], record["categoryId"]
        position[cid] = position.get(cid, 0) + 1
        if record["order"] != position[cid]:
            errors.append(rid + ": order mismatch")
        if not rid.startswith(cid + "."):
            errors.append(rid + ": intent ID outside its category")
        if not set(record["sourceIds"]) <= lessons:
            errors.append(rid + ": source is not a published lesson")
        if [v["engine"] for v in record["variants"]] != list(ENGINES):
            errors.append(rid + ": variants must be standard, sqlite, postgresql")
            continue
        unsupported = False
        for variant in record["variants"]:
            engine, status = variant["engine"], variant["status"]
            keys = set(variant) - {"engine", "status"}
            if status not in ENGINE_STATUSES[engine]:
                errors.append(f"{rid}: status {status} not allowed for {engine}")
            elif status == "standard" and keys != {"syntax"}:
                errors.append(rid + ": standard form needs syntax only")
            elif status in ("extension", "unsupported") and keys:
                errors.append(f"{rid}: {status} variant takes no fields")
            elif status == "verified":
                allowed = {"setup", "example", "expected"} | ({"minimumVersion"} if engine == "sqlite" else set())
                if not {"example", "expected"} <= keys <= allowed:
                    errors.append(f"{rid}: verified {engine} variant needs example and expected only")
                elif len(variant["expected"]) != 1:
                    errors.append(f"{rid}: {engine} expects rows or error")
                elif ";" in variant["example"] or any(";" in s for s in variant.get("setup", [])):
                    errors.append(f"{rid}: verified {engine} statements must not contain semicolons")
            elif status == "documentary":
                if keys != {"example", "evidence"}:
                    errors.append(f"{rid}: documentary {engine} variant needs example and evidence only")
                elif variant["evidence"] != "none" and variant["evidence"] not in lessons:
                    errors.append(f"{rid}: evidence is not a published lesson")
            unsupported = unsupported or status == "unsupported"
        if unsupported and "note" not in record:
            errors.append(rid + ": unsupported variant needs a note")
        if all(v["status"] != "verified" for v in record["variants"][1:]) and "note" not in record \
                and all(v.get("evidence") == "none" for v in record["variants"][1:]):
            errors.append(rid + ": no verified example and no evidence")
    return errors


def load(paths):
    return (parse_json(paths[CATALOG].read_text(encoding="utf-8")),
            parse_json(paths[SCHEMA].read_text(encoding="utf-8")),
            parse_json(paths[MANIFEST].read_text(encoding="utf-8")))


def validate_repository(root=ROOT):
    paths, errors = tracked_regular_files(root.resolve(strict=True))
    if errors:
        return errors
    if not {CATALOG, SCHEMA, MANIFEST} <= set(paths):
        return ["missing tracked reference catalog, schema or manifest"]
    try:
        catalog, schema, manifest = load(paths)
        errors = catalog_errors(catalog, schema, manifest)
        if errors:
            return errors
        for path, text in render_all(catalog, manifest).items():
            if path not in paths:
                errors.append("generated page not tracked: " + path)
            elif paths[path].read_bytes().decode("utf-8") != text:
                errors.append("generated page out of date: " + path)
        return errors
    except (ValueError, OSError, KeyError, TypeError, IndexError, StopIteration) as exc:
        return ["reference catalog error: " + str(exc)]


def write_pages(root=ROOT):
    catalog = parse_json((root / CATALOG).read_text(encoding="utf-8"))
    manifest = parse_json((root / MANIFEST).read_text(encoding="utf-8"))
    for path, text in render_all(catalog, manifest).items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        write_pages()
    errors = validate_repository()
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Reference: {0 if errors else 100} operations; {0 if errors else 36} pages; {len(errors)} errors.")
    raise SystemExit(bool(errors))
