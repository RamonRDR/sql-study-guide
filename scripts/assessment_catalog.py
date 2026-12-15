"""M13 quizzes and SQL exercises: stdlib-only validation and Markdown rendering.

curriculum/assessment-catalog.json is the single source of the 160 quizzes and
30 SQL exercises. The 12 localized pages under quizzes/ and exercises/ are
generated from it and must match byte for byte. Run
`python -m scripts.assessment_catalog --write` after editing the catalog, then
`python -m scripts.assessment_catalog` to validate.
"""
import sys

from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json, schema_errors

CATALOG = "curriculum/assessment-catalog.json"
SCHEMA = "schemas/assessment-catalog.schema.json"
SPEC = "docs/specs/quizzes-exercises/README"
DATASET_LESSON = "m00.inventory-dataset"
SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
GUIDE = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md", "es": "docs/localized/README.es.md"}
LEVELS = ("junior", "mid-level", "senior")
QUIZ_ENTRIES = {"junior": "m13.quiz-junior", "mid-level": "m13.quiz-mid", "senior": "m13.quiz-senior"}
EXERCISE_ENTRY = "m13.exercises"
PAGE_ENTRIES = (*QUIZ_ENTRIES.values(), EXERCISE_ENTRY)
NEXT_SECTION = "m13.technical-questions"
PREFIX = {"junior": "J", "mid-level": "M", "senior": "S"}
SENIORITY = {"junior": "Junior", "mid-level": "Mid-level", "senior": "Senior"}
LABELS = {
    "en": {"objective": "Objective", "prerequisites": "Prerequisites", "instructions": "Instructions",
           "questions": "Questions", "exercises": "Exercises", "answers": "Answer key", "nav": "Navigation",
           "guide": "Guide", "previous": "Previous", "next": "Next", "difficulty": "Difficulty",
           "seniority": "Recommended seniority", "format": "Format", "sources": "Curriculum references",
           "answer": "Answer", "casefold": "letter case ignored", "true": "true", "false": "false",
           "columns": "Expected columns", "ordered": "Row order matters", "unordered": "Row order does not matter",
           "setup": "Setup", "solution": "Reference solution", "expected": "Expected result",
           "no_rows": "(no rows)", "shared": "SQLite and PostgreSQL", "catalog": "Canonical catalog",
           "spec": "Technical specification",
           "levels": {"foundational": "Foundational", "intermediate": "Intermediate", "advanced": "Advanced"},
           "formats": {"choice": "Single choice", "boolean": "True or false", "text": "Short text",
                       "query": "SQL query"},
           "quiz_rules": "Answer each question before you open the answer key. A correct answer earns one point, "
                         "anything else earns zero; report your score as x/{total}. Single-choice answers are option "
                         "letters, true-or-false answers are true or false, and short-text answers must match an "
                         "accepted value exactly, or ignoring letter case where the key says so. Queries refer to "
                         "the fictional practice dataset on a disposable database. The score is self-assessment, "
                         "not a certification.",
           "exercise_rules": "Write one query per exercise and run it on a fresh copy of the practice dataset in a "
                             "disposable database. It is correct when the result has the expected columns in "
                             "order and the same values, compared as text, with the same row order when the "
                             "exercise says order matters. Any query that produces that result is correct; the "
                             "reference solution is one option. Report your score as x/30."},
    "pt-BR": {"objective": "Objetivo", "prerequisites": "Pré-requisitos", "instructions": "Instruções",
              "questions": "Questões", "exercises": "Exercícios", "answers": "Gabarito", "nav": "Navegação",
              "guide": "Guia", "previous": "Anterior", "next": "Próximo", "difficulty": "Dificuldade",
              "seniority": "Senioridade recomendada", "format": "Formato", "sources": "Referências curriculares",
              "answer": "Resposta", "casefold": "sem diferenciar maiúsculas e minúsculas", "true": "verdadeiro",
              "false": "falso", "columns": "Colunas esperadas", "ordered": "A ordem das linhas importa",
              "unordered": "A ordem das linhas não importa", "setup": "Preparação",
              "solution": "Solução de referência", "expected": "Resultado esperado", "no_rows": "(nenhuma linha)",
              "shared": "SQLite e PostgreSQL", "catalog": "Catálogo canônico", "spec": "Especificação técnica",
              "levels": {"foundational": "Fundamental", "intermediate": "Intermediária", "advanced": "Avançada"},
              "formats": {"choice": "Escolha única", "boolean": "Verdadeiro ou falso", "text": "Texto curto",
                          "query": "Consulta SQL"},
              "quiz_rules": "Responda a cada questão antes de abrir o gabarito. Uma resposta correta vale um ponto, "
                            "qualquer outra vale zero; registre sua nota como x/{total}. Respostas de escolha única "
                            "são letras de opção, respostas de verdadeiro ou falso são verdadeiro ou falso, e "
                            "respostas de texto curto precisam coincidir exatamente com um valor aceito, ou sem "
                            "diferenciar maiúsculas e minúsculas quando o gabarito indicar. As consultas se referem "
                            "ao dataset fictício de prática num banco descartável. A nota é uma autoavaliação, não "
                            "uma certificação.",
              "exercise_rules": "Escreva uma consulta por exercício e rode-a numa cópia nova do dataset de prática "
                                "num banco descartável. Ela está correta quando o resultado tem as colunas "
                                "esperadas na ordem e os mesmos valores, comparados como texto, com a mesma ordem "
                                "de linhas quando o exercício diz que a ordem importa. Qualquer consulta que produza "
                                "esse resultado está correta; a solução de referência é uma opção. Registre sua "
                                "nota como x/30."},
    "es": {"objective": "Objetivo", "prerequisites": "Prerrequisitos", "instructions": "Instrucciones",
           "questions": "Preguntas", "exercises": "Ejercicios", "answers": "Respuestas", "nav": "Navegación",
           "guide": "Guía", "previous": "Anterior", "next": "Siguiente", "difficulty": "Dificultad",
           "seniority": "Seniority recomendado", "format": "Formato", "sources": "Referencias curriculares",
           "answer": "Respuesta", "casefold": "sin distinguir mayúsculas y minúsculas", "true": "verdadero",
           "false": "falso", "columns": "Columnas esperadas", "ordered": "El orden de las filas importa",
           "unordered": "El orden de las filas no importa", "setup": "Preparación",
           "solution": "Solución de referencia", "expected": "Resultado esperado", "no_rows": "(ninguna fila)",
           "shared": "SQLite y PostgreSQL", "catalog": "Catálogo canónico", "spec": "Especificación técnica",
           "levels": {"foundational": "Fundamental", "intermediate": "Intermedia", "advanced": "Avanzada"},
           "formats": {"choice": "Opción única", "boolean": "Verdadero o falso", "text": "Texto corto",
                       "query": "Consulta SQL"},
           "quiz_rules": "Responda cada pregunta antes de abrir las respuestas. Una respuesta correcta vale un punto, "
                         "cualquier otra vale cero; anote su puntuación como x/{total}. Las respuestas de opción "
                         "única son letras de opción, las de verdadero o falso son verdadero o falso, y las de texto "
                         "corto deben coincidir exactamente con un valor aceptado, o sin distinguir mayúsculas y "
                         "minúsculas cuando las respuestas lo indiquen. Las consultas se refieren al dataset "
                         "ficticio de práctica en una base desechable. La puntuación es una autoevaluación, no una "
                         "certificación.",
           "exercise_rules": "Escriba una consulta por ejercicio y ejecútela sobre una copia nueva del dataset de "
                             "práctica en una base desechable. Es correcta cuando el resultado tiene las columnas "
                             "esperadas en orden y los mismos valores, comparados como texto, con el mismo orden de "
                             "filas cuando el ejercicio dice que el orden importa. Cualquier consulta que produzca "
                             "ese resultado es correcta; la solución de referencia es una opción. Anote su "
                             "puntuación como x/30."},
}


def manifest_entries(manifest):
    return {e["id"]: e for m in manifest["modules"] for e in m["entries"]}


def up(path):
    return "../" * path.count("/")


def link(entry, locale, base):
    return f"[{entry['titles'][locale]}]({base}{entry['localizedPaths'][locale]})"


def sql_block(statements):
    return "```sql\n" + "\n".join(s + ";" for s in statements) + "\n```"


def rows_block(columns, rows, labels):
    body = [" | ".join(columns)] + [" | ".join(row) for row in rows]
    if not rows:
        body.append(labels["no_rows"])
    return "```text\n" + "\n".join(body) + "\n```"


def meta(record, labels):
    return (f"{labels['difficulty']}: {labels['levels'][record['difficulty']]} · {labels['seniority']}: "
            f"{SENIORITY[record['recommendedSeniority']]} · {labels['format']}: "
            f"{labels['formats'][record['format']]}.")


def sources(record, entries, locale, base, labels):
    return f"{labels['sources']}: " + " · ".join(link(entries[s], locale, base) for s in record["sourceIds"])


def option_text(option, locale):
    return f"`{option['code']}`" if "code" in option else option["text"][locale]


def quiz_question(record, entries, locale, base):
    labels = LABELS[locale]
    parts = [f"### {record['id']} · {record['title'][locale]}", meta(record, labels),
             sources(record, entries, locale, base, labels), record["prompt"][locale]]
    if "sql" in record:
        parts.append(sql_block([record["sql"]]))
    if record["format"] == "choice":
        parts.append("\n".join(f"- {o['id']}. {option_text(o, locale)}" for o in record["options"]))
    return parts


def quiz_answer(record, locale):
    labels = LABELS[locale]
    answer = record["answer"]
    if answer["kind"] == "choice":
        value = answer["value"] + "."
    elif answer["kind"] == "boolean":
        value = labels["true" if answer["value"] else "false"] + "."
    else:
        value = " · ".join(f"`{text}`" for text in answer["accepted"])
        value += f" ({labels['casefold']})." if answer["normalization"] == "casefold" else "."
    return [f"**{record['id']} · {labels['answer']}:** {value}", record["explanation"][locale]]


def exercise_question(record, entries, locale, base):
    labels = LABELS[locale]
    parts = [f"### {record['id']} · {record['title'][locale]}", meta(record, labels),
             sources(record, entries, locale, base, labels), record["task"][locale],
             f"{labels['columns']}: " + ", ".join(f"`{c}`" for c in record["columns"]) + ". "
             + labels["ordered" if record["ordered"] else "unordered"] + "."]
    if "setup" in record:
        parts.extend([f"{labels['setup']}:", sql_block(record["setup"])])
    return parts


def exercise_answer(record, locale):
    labels = LABELS[locale]
    solutions = record["solutions"]
    parts = [f"**{record['id']} · {labels['solution']}**"]
    if solutions["sqlite"] == solutions["postgresql"]:
        parts.extend([f"{labels['shared']}:", sql_block([solutions["sqlite"]])])
    else:
        parts.extend(["SQLite:", sql_block([solutions["sqlite"]]),
                      "PostgreSQL:", sql_block([solutions["postgresql"]])])
    parts.extend([f"{labels['expected']}:", rows_block(record["columns"], record["expected"]["rows"], labels),
                  record["explanation"][locale]])
    return parts


def render_page(index, catalog, manifest, locale):
    entries = manifest_entries(manifest)
    entry = entries[PAGE_ENTRIES[index]]
    labels = LABELS[locale]
    path = entry["localizedPaths"][locale]
    base = up(path)
    records = [r for r in catalog["records"] if r["entryId"] == entry["id"]]
    exercise = entry["id"] == EXERCISE_ENTRY
    rules = labels["exercise_rules"] if exercise else labels["quiz_rules"].format(total=len(records))
    parts = [f"# {entry['titles'][locale]}",
             "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)",
             f"## {labels['objective']}", "\n".join(entry["objectives"][locale]),
             f"## {labels['prerequisites']}", link(entries[DATASET_LESSON], locale, base),
             f"## {labels['instructions']}", rules,
             f"[{labels['catalog']}]({base}{CATALOG}) · [{labels['spec']}]({base}{SPEC}{SUFFIX[locale]}.md)",
             f"## {labels['exercises' if exercise else 'questions']}"]
    for record in records:
        parts.extend(exercise_question(record, entries, locale, base) if exercise
                     else quiz_question(record, entries, locale, base))
    parts.append(f"## {labels['answers']}")
    for record in records:
        parts.extend(exercise_answer(record, locale) if exercise else quiz_answer(record, locale))
    nav = [f"[{labels['guide']}]({base}{GUIDE[locale]})"]
    if index > 0:
        prev = entries[PAGE_ENTRIES[index - 1]]
        nav.append(f"[{labels['previous']}: {prev['titles'][locale]}]({base}{prev['localizedPaths'][locale]})")
    if index < len(PAGE_ENTRIES) - 1:
        nxt = entries[PAGE_ENTRIES[index + 1]]
        nav.append(f"[{labels['next']}: {nxt['titles'][locale]}]({base}{nxt['localizedPaths'][locale]})")
    elif entries[NEXT_SECTION]["status"] == "published":
        nxt = entries[NEXT_SECTION]
        nav.append(f"[{labels['next']}: {nxt['titles'][locale]}]({base}{nxt['localizedPaths'][locale]})")
    parts.extend([f"## {labels['nav']}", " · ".join(nav)])
    return "\n\n".join(parts) + "\n"


def render_all(catalog, manifest):
    entries = manifest_entries(manifest)
    return {entries[eid]["localizedPaths"][locale]: render_page(i, catalog, manifest, locale)
            for i, eid in enumerate(PAGE_ENTRIES) for locale in LOCALES}


def statement_errors(rid, statements):
    return [f"{rid}: statements must not contain semicolons" for s in statements if ";" in s][:1]


def record_errors(record, sources):
    rid = record["id"]
    errors = []
    if not set(record["sourceIds"]) <= sources:
        errors.append(rid + ": source is not a published lesson or project")
    if record["kind"] == "quiz":
        extra = set(record) & {"task", "columns", "ordered", "solutions", "expected", "setup"}
        if extra or not {"prompt", "answer"} <= set(record) or record["format"] == "query":
            return errors + [rid + ": quiz needs prompt and answer and no exercise fields"]
        answer = record["answer"]
        if answer["kind"] != record["format"]:
            errors.append(rid + ": answer kind must match the format")
        elif answer["kind"] == "choice":
            if set(answer) != {"kind", "value"} or answer["value"] not in ("A", "B", "C", "D"):
                errors.append(rid + ": choice answer must be an option letter")
            ids = [o.get("id") for o in record.get("options", [])]
            if ids != ["A", "B", "C", "D"] or any(len(set(o) - {"id"}) != 1 for o in record["options"]):
                errors.append(rid + ": choice needs options A-D with code or text")
        else:
            if "options" in record:
                errors.append(rid + ": only choice questions take options")
            if answer["kind"] == "boolean" and (set(answer) != {"kind", "value"}
                                                or not isinstance(answer["value"], bool)):
                errors.append(rid + ": boolean answer must be true or false")
            if answer["kind"] == "text" and set(answer) != {"kind", "accepted", "normalization"}:
                errors.append(rid + ": text answer needs accepted values and normalization")
        if "check" in record:
            check = record["check"]
            errors += statement_errors(rid, check.get("setup", []) + [check["sql"]])
            if answer["kind"] == "text":
                fold = (lambda s: s.casefold()) if answer["normalization"] == "casefold" else (lambda s: s)
                if [[fold(v) for v in row] for row in check["rows"]] != [[fold(answer["accepted"][0])]]:
                    errors.append(rid + ": check result must equal the first accepted answer")
    else:
        needed = {"task", "columns", "ordered", "solutions", "expected"}
        extra = set(record) & {"prompt", "answer", "sql", "options", "check"}
        if extra or not needed <= set(record) or record["format"] != "query":
            return errors + [rid + ": exercise needs task, columns, ordered, solutions and expected"]
        for engine in ("sqlite", "postgresql"):
            errors += statement_errors(rid, record.get("setup", []) + [record["solutions"][engine]])
        if not isinstance(record["ordered"], bool):
            errors.append(rid + ": ordered must be true or false")
        if any(len(row) != len(record["columns"]) for row in record["expected"]["rows"]):
            errors.append(rid + ": expected rows must match the columns")
    return errors


def catalog_errors(catalog, schema, manifest):
    errors = schema_errors(catalog, schema)
    if errors:
        return errors
    entries = manifest_entries(manifest)
    inventory = manifest["inventory"]
    sources = {eid for eid, e in entries.items()
               if e["type"] in ("lesson", "project") and e["status"] == "published"}
    records = catalog["records"]
    expected = []
    for level, count in zip(LEVELS, inventory["quizzes"]):
        expected += [("quiz", QUIZ_ENTRIES[level], level, f"Q{PREFIX[level]}{n:02d}", n) for n in range(1, count + 1)]
    order = 0
    for level, count in zip(LEVELS, inventory["exercises"]):
        for n in range(1, count + 1):
            order += 1
            expected.append(("exercise", EXERCISE_ENTRY, level, f"E{PREFIX[level]}{n:02d}", order))
    actual = [(r["kind"], r["entryId"], r["recommendedSeniority"], r["id"], r["order"]) for r in records]
    if actual != expected:
        return ["record IDs, order, entries or seniority budget mismatch"]
    for record in records:
        errors += record_errors(record, sources)
    for level in LEVELS:
        formats = {r["format"] for r in records if r["kind"] == "quiz" and r["recommendedSeniority"] == level}
        if formats != {"choice", "boolean", "text"}:
            errors.append(level + ": quizzes must use every format")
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
        return ["missing tracked assessment catalog, schema or manifest"]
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
        return ["assessment catalog error: " + str(exc)]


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
    ok = not errors
    print(f"Assessments: {160 if ok else 0} quizzes; {30 if ok else 0} exercises; "
          f"{12 if ok else 0} pages; {len(errors)} errors.")
    raise SystemExit(bool(errors))
