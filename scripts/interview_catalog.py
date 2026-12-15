"""M13 technical interview questions: stdlib-only validation and Markdown rendering.

curriculum/interview-catalog.json is the single source of the 60 open technical
questions. The three localized pages under interviews/questions/ are generated
from it and must match byte for byte. Answers are assessed by a person with the
rubric below; nothing here grades them automatically. Run
`python -m scripts.interview_catalog --write` after editing the catalog, then
`python -m scripts.interview_catalog` to validate.
"""
import sys

from scripts.assessment_catalog import DATASET_LESSON, GUIDE, PREFIX, SENIORITY, SUFFIX, link, up
from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json, schema_errors

CATALOG = "curriculum/interview-catalog.json"
SCHEMA = "schemas/interview-catalog.schema.json"
SPEC = "docs/specs/technical-interviews/README"
ENTRY = "m13.technical-questions"
PREVIOUS = "m13.exercises"
NEXT = "m13.mock-junior"
LEVELS = ("junior", "mid-level", "senior")
DIMENSIONS = ("C", "J", "V", "S")
LABELS = {
    "en": {"objective": "Objective", "prerequisites": "Prerequisites", "rubric": "Instructions and human rubric",
           "nav": "Navigation", "guide": "Guide", "next": "Next", "previous": "Previous", "difficulty": "Difficulty",
           "seniority": "Recommended seniority", "sources": "Curriculum references", "question": "Question",
           "model": "Model answer", "anchors": "Evaluation anchors (0–2 points each)", "errors": "Common errors",
           "follow": "Follow-up", "catalog": "Canonical catalog", "spec": "Technical specification",
           "levels": {"foundational": "Foundational", "intermediate": "Intermediate", "advanced": "Advanced"},
           "text": "Answer each question aloud or in writing before reading the model answer, which is one good "
                   "answer, not the only one: accept technically equivalent reasoning. Questions refer to the "
                   "fictional practice dataset; any SQL you try runs on a disposable database.\n\n"
                   "Human assessment only. Score four dimensions: C technical correctness, J justification and "
                   "trade-offs, V verification and evidence, S safety and communication. For each, give 0 "
                   "(absent or wrong), 1 (partly correct) or 2 (complete and supported), using the question's "
                   "anchor. Total 0–8 per question: 7–8 satisfactory, 5–6 revise, 0–4 insufficient. An unsafe "
                   "recommendation, such as running untested writes on production data or exposing a secret, makes "
                   "the answer insufficient whatever the score. Maximum {junior} Junior, {mid} Mid-level and "
                   "{senior} Senior points. Follow-ups probe depth and add no points. This is self-assessment "
                   "or interview practice, not an automatic grader, a certification or a hiring promise."},
    "pt-BR": {"objective": "Objetivo", "prerequisites": "Pré-requisitos", "rubric": "Instruções e rubrica humana",
              "nav": "Navegação", "guide": "Guia", "next": "Próximo", "previous": "Anterior", "difficulty": "Dificuldade",
              "seniority": "Senioridade recomendada", "sources": "Referências curriculares", "question": "Pergunta",
              "model": "Resposta modelo", "anchors": "Âncoras de avaliação (0–2 pontos cada)",
              "errors": "Erros comuns", "follow": "Aprofundamento", "catalog": "Catálogo canônico",
              "spec": "Especificação técnica",
              "levels": {"foundational": "Fundamental", "intermediate": "Intermediária", "advanced": "Avançada"},
              "text": "Responda a cada pergunta em voz alta ou por escrito antes de ler a resposta modelo, que é "
                      "uma boa resposta, não a única: aceite raciocínios tecnicamente equivalentes. As perguntas se "
                      "referem ao dataset fictício de prática; qualquer SQL que você testar roda num banco "
                      "descartável.\n\n"
                      "Avaliação apenas humana. Pontue quatro dimensões: C correção técnica, J justificativa e "
                      "trade-offs, V verificação e evidências, S segurança e comunicação. Para cada uma, dê 0 "
                      "(ausente ou errado), 1 (parcialmente correto) ou 2 (completo e fundamentado), usando a âncora "
                      "da pergunta. Total de 0 a 8 por pergunta: 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente. "
                      "Uma recomendação insegura, como rodar escritas não testadas em dados de produção ou expor um "
                      "segredo, torna a resposta insuficiente qualquer que seja a nota. Máximo de {junior} pontos "
                      "Junior, {mid} Mid-level e {senior} Senior. Os aprofundamentos exploram a profundidade e não "
                      "somam pontos. É autoavaliação ou treino de entrevista, não um corretor automático, uma "
                      "certificação nem uma promessa de contratação."},
    "es": {"objective": "Objetivo", "prerequisites": "Prerrequisitos", "rubric": "Instrucciones y rúbrica humana",
           "nav": "Navegación", "guide": "Guía", "next": "Siguiente", "previous": "Anterior", "difficulty": "Dificultad",
           "seniority": "Seniority recomendado", "sources": "Referencias curriculares", "question": "Pregunta",
           "model": "Respuesta modelo", "anchors": "Anclas de evaluación (0–2 puntos cada una)",
           "errors": "Errores comunes", "follow": "Profundización", "catalog": "Catálogo canónico",
           "spec": "Especificación técnica",
           "levels": {"foundational": "Fundamental", "intermediate": "Intermedia", "advanced": "Avanzada"},
           "text": "Responda cada pregunta en voz alta o por escrito antes de leer la respuesta modelo, que es una "
                   "buena respuesta, no la única: acepte razonamientos técnicamente equivalentes. Las preguntas se "
                   "refieren al dataset ficticio de práctica; cualquier SQL que pruebe se ejecuta en una base "
                   "desechable.\n\n"
                   "Evaluación solo humana. Puntúe cuatro dimensiones: C corrección técnica, J justificación y "
                   "compromisos, V verificación y evidencia, S seguridad y comunicación. Para cada una, dé 0 "
                   "(ausente o erróneo), 1 (parcialmente correcto) o 2 (completo y fundamentado), según el ancla de "
                   "la pregunta. Total de 0 a 8 por pregunta: 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente. "
                   "Una recomendación insegura, como ejecutar escrituras no probadas sobre datos de producción o "
                   "exponer un secreto, hace insuficiente la respuesta sea cual sea la puntuación. Máximo de "
                   "{junior} puntos Junior, {mid} Mid-level y {senior} Senior. Las profundizaciones exploran la "
                   "profundidad y no suman puntos. Es autoevaluación o práctica de entrevista, no un corrector "
                   "automático, una certificación ni una promesa de contratación."},
}


def manifest_entries(manifest):
    return {e["id"]: e for m in manifest["modules"] for e in m["entries"]}


def render_record(record, entries, locale, base):
    labels = LABELS[locale]
    parts = [f"### {record['id']} · {record['title'][locale]}",
             f"{labels['difficulty']}: {labels['levels'][record['difficulty']]} · {labels['seniority']}: "
             f"{SENIORITY[record['recommendedSeniority']]}.",
             f"{labels['sources']}: " + " · ".join(link(entries[s], locale, base) for s in record["sourceIds"]),
             f"**{labels['question']}:** {record['prompt'][locale]}",
             f"**{labels['model']}:** {record['modelAnswer'][locale]}",
             f"**{labels['anchors']}**",
             "\n".join(f"- {d}: {record['evaluationAnchors'][d][locale]}" for d in DIMENSIONS),
             f"**{labels['errors']}**",
             "\n".join(f"- {e[locale]}" for e in record["commonErrors"]),
             f"**{labels['follow']}:** {record['followUp'][locale]}"]
    return parts


def render_page(catalog, manifest, locale):
    entries = manifest_entries(manifest)
    entry = entries[ENTRY]
    labels = LABELS[locale]
    base = up(entry["localizedPaths"][locale])
    points = {level: 8 * sum(r["recommendedSeniority"] == level for r in catalog["records"]) for level in LEVELS}
    parts = [f"# {entry['titles'][locale]}",
             "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)",
             f"## {labels['objective']}", "\n".join(entry["objectives"][locale]),
             f"## {labels['prerequisites']}", link(entries[DATASET_LESSON], locale, base),
             f"## {labels['rubric']}",
             labels["text"].format(junior=points["junior"], mid=points["mid-level"], senior=points["senior"]),
             f"[{labels['catalog']}]({base}{CATALOG}) · [{labels['spec']}]({base}{SPEC}{SUFFIX[locale]}.md)"]
    for level in LEVELS:
        parts.append(f"## {SENIORITY[level]}")
        for record in catalog["records"]:
            if record["recommendedSeniority"] == level:
                parts.extend(render_record(record, entries, locale, base))
    prev = entries[PREVIOUS]
    nav = [f"[{labels['guide']}]({base}{GUIDE[locale]})",
           f"[{labels['previous']}: {prev['titles'][locale]}]({base}{prev['localizedPaths'][locale]})"]
    if entries[NEXT]["status"] == "published":
        nxt = entries[NEXT]
        nav.append(f"[{labels['next']}: {nxt['titles'][locale]}]({base}{nxt['localizedPaths'][locale]})")
    parts.extend([f"## {labels['nav']}", " · ".join(nav)])
    return "\n\n".join(parts) + "\n"


def render_all(catalog, manifest):
    entry = manifest_entries(manifest)[ENTRY]
    return {entry["localizedPaths"][locale]: render_page(catalog, manifest, locale) for locale in LOCALES}


def catalog_errors(catalog, schema, manifest):
    errors = schema_errors(catalog, schema)
    if errors:
        return errors
    entries = manifest_entries(manifest)
    sources = {eid for eid, e in entries.items()
               if e["type"] in ("lesson", "project") and e["status"] == "published"}
    expected, order = [], 0
    for level, count in zip(LEVELS, manifest["inventory"]["technicalQuestions"]):
        for n in range(1, count + 1):
            order += 1
            expected.append((f"T{PREFIX[level]}{n:02d}", level, order))
    records = catalog["records"]
    if [(r["id"], r["recommendedSeniority"], r["order"]) for r in records] != expected:
        return ["record IDs, order or seniority budget mismatch"]
    titles = [r["title"]["en"] for r in records]
    if len(set(titles)) != len(titles):
        errors.append("duplicate question title")
    for record in records:
        if not set(record["sourceIds"]) <= sources:
            errors.append(record["id"] + ": source is not a published lesson or project")
        if record["modelAnswer"]["en"] == record["prompt"]["en"]:
            errors.append(record["id"] + ": model answer repeats the prompt")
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
        return ["missing tracked interview catalog, schema or manifest"]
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
        return ["interview catalog error: " + str(exc)]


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
    print(f"Interviews: {0 if errors else 60} technical questions; {0 if errors else 3} pages; "
          f"{len(errors)} errors.")
    raise SystemExit(bool(errors))
