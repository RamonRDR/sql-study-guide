"""M13 mock interviews: stdlib-only validation and Markdown rendering.

curriculum/mock-catalog.json is the single source of the three timed mock
interviews (Junior 30, Mid-level 45 and Senior 60 minutes). The nine localized
pages under interviews/mocks/ are generated from it and must match byte for
byte. A person scores each round with the rubric below; nothing here grades
answers automatically. Run `python -m scripts.mock_catalog --write` after
editing the catalog, then `python -m scripts.mock_catalog` to validate.
"""
import sys

from scripts.assessment_catalog import GUIDE, PREFIX, QUIZ_ENTRIES, SENIORITY, SUFFIX, link, up
from scripts.validate import ROOT, tracked_regular_files
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json, schema_errors

CATALOG = "curriculum/mock-catalog.json"
SCHEMA = "schemas/mock-catalog.schema.json"
SPEC = "docs/specs/mock-interviews/README"
QUESTIONS = "m13.technical-questions"
MOCK_ENTRIES = ("m13.mock-junior", "m13.mock-mid", "m13.mock-senior")
LEVELS = ("junior", "mid-level", "senior")
DIMENSIONS = ("C", "J", "V", "S")
LABELS = {
    "en": {"objective": "Objective", "prerequisites": "Prerequisites", "instructions": "Instructions",
           "scenario": "Scenario", "agenda": "Agenda", "rounds": "Rounds", "notes": "Interviewer notes",
           "evaluation": "Human evaluation", "sheet": "Score sheet", "feedback": "Feedback", "nav": "Navigation",
           "guide": "Guide", "previous": "Previous", "next": "Next", "opening": "Opening", "closing": "Closing",
           "total": "Total", "minutes": "min", "difficulty": "Difficulty", "seniority": "Recommended seniority",
           "sources": "Curriculum references", "question": "Question", "model": "Model answer",
           "anchors": "Evaluation anchors (0–2 points each)", "errors": "Common errors", "follow": "Follow-up",
           "expected": "Expected follow-up answer", "round": "Round", "catalog": "Canonical catalog",
           "spec": "Technical specification",
           "levels": {"foundational": "Foundational", "intermediate": "Intermediate", "advanced": "Advanced"},
           "instructions_text": "Run the mock alone or with a person as interviewer, and keep to the agenda. "
               "Answer aloud or in writing using only the scenario and the fictional practice dataset; if you try "
               "SQL, use a disposable database, never a real one. Read only the scenario and the rounds before "
               "answering; the interviewer notes below are for the interviewer, or for you after you answer. An "
               "interviewer asks each round's question and its follow-up within the round's time, clarifies "
               "without giving the answer or changing the facts, and records evidence for each score. When the "
               "time for a round ends, move on; anything unanswered scores 0.",
           "notes_text": "Read after answering. The model answer is one good answer, not the only one: accept "
               "technically equivalent reasoning that is justified.",
           "evaluation_text": "Human assessment only. For each round, score C technical correctness, J "
               "justification and trade-offs, V verification and evidence, and S safety and communication with 0 "
               "(absent or wrong), 1 (partly correct, with a material gap) or 2 (complete and supported), using "
               "the round's anchors. Each round scores 0–8 and the session 0–24: 21–24 satisfactory, 15–20 "
               "revise, 0–14 insufficient. A critically unsafe proposal, such as an untested or unguarded write on "
               "production data, restoring over production and losing data, exposing personal data or a secret, "
               "granting ownership or superuser rights, or presenting evidence that was not gathered, makes the "
               "session insufficient whatever the score; record the reason and the safe alternative and keep the "
               "raw score. Opening, closing and follow-ups add no points. This is practice, not an automatic "
               "grader, a certification or a hiring promise.",
           "feedback_text": "In the closing minutes, record one strength and one gap, each with the round and "
               "anchor as evidence; one concrete improvement linked to a curriculum reference above; the C/J/V/S "
               "scores, the total and any veto with its safe alternative; and a date to repeat the mock with "
               "the same rubric to check progress."},
    "pt-BR": {"objective": "Objetivo", "prerequisites": "Pré-requisitos", "instructions": "Instruções",
              "scenario": "Cenário", "agenda": "Agenda", "rounds": "Rodadas", "notes": "Notas para a pessoa "
              "entrevistadora", "evaluation": "Avaliação humana", "sheet": "Folha de pontuação",
              "feedback": "Feedback", "nav": "Navegação", "guide": "Guia", "previous": "Anterior",
              "next": "Próximo", "opening": "Abertura", "closing": "Encerramento", "total": "Total",
              "minutes": "min", "difficulty": "Dificuldade", "seniority": "Senioridade recomendada",
              "sources": "Referências curriculares", "question": "Pergunta", "model": "Resposta modelo",
              "anchors": "Âncoras de avaliação (0–2 pontos cada)", "errors": "Erros comuns",
              "follow": "Aprofundamento", "expected": "Resposta esperada ao aprofundamento", "round": "Rodada",
              "catalog": "Catálogo canônico", "spec": "Especificação técnica",
              "levels": {"foundational": "Fundamental", "intermediate": "Intermediária", "advanced": "Avançada"},
              "instructions_text": "Faça o simulado sozinho ou com uma pessoa como entrevistadora e respeite a "
                  "agenda. Responda em voz alta ou por escrito usando só o cenário e o dataset fictício de "
                  "prática; se testar SQL, use um banco descartável, nunca um real. Leia só o cenário e as "
                  "rodadas antes de responder; as notas abaixo são para a pessoa entrevistadora, ou para você "
                  "depois de responder. Quem entrevista faz a pergunta de cada rodada e o aprofundamento dentro "
                  "do tempo da rodada, esclarece sem dar a resposta nem mudar os fatos e registra evidências para "
                  "cada nota. Quando o tempo de uma rodada acabar, siga em frente; o que ficar sem resposta vale "
                  "0.",
              "notes_text": "Leia depois de responder. A resposta modelo é uma boa resposta, não a única: aceite "
                  "raciocínios tecnicamente equivalentes e justificados.",
              "evaluation_text": "Avaliação apenas humana. Em cada rodada, pontue C correção técnica, J "
                  "justificativa e trade-offs, V verificação e evidências, e S segurança e comunicação com 0 "
                  "(ausente ou errado), 1 (parcialmente correto, com uma lacuna relevante) ou 2 (completo e "
                  "fundamentado), usando as âncoras da rodada. Cada rodada vale 0–8 e a sessão 0–24: 21–24 "
                  "satisfatório, 15–20 revisar, 0–14 insuficiente. Uma proposta criticamente insegura, como uma "
                  "escrita não testada ou sem proteção em dados de produção, restaurar por cima da produção "
                  "perdendo dados, expor dados pessoais ou um segredo, conceder posse ou direitos de superusuário, "
                  "ou apresentar evidências que não foram coletadas, torna a sessão insuficiente qualquer que seja "
                  "a nota; registre o motivo e a alternativa segura e mantenha a nota bruta. Abertura, "
                  "encerramento e aprofundamentos não somam pontos. É prática, não um corretor automático, uma "
                  "certificação nem uma promessa de contratação.",
              "feedback_text": "Nos minutos de encerramento, registre um ponto forte e uma lacuna, cada um com a "
                  "rodada e a âncora como evidência; uma melhoria concreta ligada a uma referência curricular "
                  "acima; as notas C/J/V/S, o total e qualquer veto com sua alternativa segura; e uma data para "
                  "repetir o simulado com a mesma rubrica e conferir o progresso."},
    "es": {"objective": "Objetivo", "prerequisites": "Prerrequisitos", "instructions": "Instrucciones",
           "scenario": "Escenario", "agenda": "Agenda", "rounds": "Rondas", "notes": "Notas para la persona "
           "entrevistadora", "evaluation": "Evaluación humana", "sheet": "Hoja de puntuación",
           "feedback": "Retroalimentación", "nav": "Navegación", "guide": "Guía", "previous": "Anterior",
           "next": "Siguiente", "opening": "Apertura", "closing": "Cierre", "total": "Total", "minutes": "min",
           "difficulty": "Dificultad", "seniority": "Seniority recomendado", "sources": "Referencias curriculares",
           "question": "Pregunta", "model": "Respuesta modelo", "anchors": "Anclas de evaluación (0–2 puntos "
           "cada una)", "errors": "Errores comunes", "follow": "Profundización",
           "expected": "Respuesta esperada a la profundización", "round": "Ronda", "catalog": "Catálogo canónico",
           "spec": "Especificación técnica",
           "levels": {"foundational": "Fundamental", "intermediate": "Intermedia", "advanced": "Avanzada"},
           "instructions_text": "Haga el simulacro solo o con una persona como entrevistadora y respete la "
               "agenda. Responda en voz alta o por escrito usando solo el escenario y el dataset ficticio de "
               "práctica; si prueba SQL, use una base desechable, nunca una real. Lea solo el escenario y las "
               "rondas antes de responder; las notas de abajo son para la persona entrevistadora, o para usted "
               "después de responder. Quien entrevista hace la pregunta de cada ronda y su profundización dentro "
               "del tiempo de la ronda, aclara sin dar la respuesta ni cambiar los hechos y registra evidencias "
               "para cada puntuación. Cuando termine el tiempo de una ronda, continúe; lo que quede sin responder "
               "vale 0.",
           "notes_text": "Lea después de responder. La respuesta modelo es una buena respuesta, no la única: "
               "acepte razonamientos técnicamente equivalentes y justificados.",
           "evaluation_text": "Evaluación solo humana. En cada ronda, puntúe C corrección técnica, J "
               "justificación y compromisos, V verificación y evidencia, y S seguridad y comunicación con 0 "
               "(ausente o erróneo), 1 (parcialmente correcto, con una carencia relevante) o 2 (completo y "
               "fundamentado), según las anclas de la ronda. Cada ronda vale 0–8 y la sesión 0–24: 21–24 "
               "satisfactorio, 15–20 revisar, 0–14 insuficiente. Una propuesta críticamente insegura, como una "
               "escritura no probada o sin protección sobre datos de producción, restaurar sobre producción "
               "perdiendo datos, exponer datos personales o un secreto, conceder la propiedad o derechos de "
               "superusuario, o presentar evidencias que no se reunieron, hace insuficiente la sesión sea cual "
               "sea la puntuación; registre el motivo y la alternativa segura y conserve la puntuación bruta. La "
               "apertura, el cierre y las profundizaciones no suman puntos. Es práctica, no un corrector "
               "automático, una certificación ni una promesa de contratación.",
           "feedback_text": "En los minutos de cierre, registre un punto fuerte y una carencia, cada uno con la "
               "ronda y el ancla como evidencia; una mejora concreta vinculada a una referencia curricular de "
               "arriba; las puntuaciones C/J/V/S, el total y cualquier veto con su alternativa segura; y una "
               "fecha para repetir el simulacro con la misma rúbrica y comprobar el progreso."},
}


def manifest_entries(manifest):
    return {e["id"]: e for m in manifest["modules"] for e in m["entries"]}


def nav_link(label, entry, locale, base):
    return f"[{label}: {entry['titles'][locale]}]({base}{entry['localizedPaths'][locale]})"


def render_page(record, catalog, manifest, locale):
    entries = manifest_entries(manifest)
    entry = entries[record["entryId"]]
    labels = LABELS[locale]
    base = up(entry["localizedPaths"][locale])
    level = record["recommendedSeniority"]
    minutes = labels["minutes"]
    agenda = [f"- {labels['opening']} · {record['openingMinutes']} {minutes}"]
    agenda += [f"- {r['id']} · {r['title'][locale]} · {r['minutes']} {minutes}" for r in record["rounds"]]
    agenda += [f"- {labels['closing']} · {record['closingMinutes']} {minutes}",
               f"**{labels['total']}: {record['durationMinutes']} {minutes}**"]
    parts = [f"# {entry['titles'][locale]}",
             "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)",
             f"## {labels['objective']}", "\n".join("- " + o for o in entry["objectives"][locale] + [record["objective"][locale]]),
             f"## {labels['prerequisites']}",
             link(entries[QUIZ_ENTRIES[level]], locale, base) + " · " + link(entries[QUESTIONS], locale, base),
             f"## {labels['instructions']}", labels["instructions_text"],
             f"[{labels['catalog']}]({base}{CATALOG}) · [{labels['spec']}]({base}{SPEC}{SUFFIX[locale]}.md)",
             f"## {labels['scenario']}", record["scenario"][locale],
             f"{labels['difficulty']}: {labels['levels'][record['difficulty']]} · {labels['seniority']}: "
             f"{SENIORITY[level]}.",
             f"## {labels['agenda']}", "\n".join(agenda[:-1]), agenda[-1],
             f"## {labels['rounds']}"]
    for r in record["rounds"]:
        parts.extend([f"### {r['id']} · {r['title'][locale]} ({r['minutes']} {minutes})",
                      f"{labels['sources']}: " + " · ".join(link(entries[s], locale, base) for s in r["sourceIds"]),
                      f"**{labels['question']}:** {r['prompt'][locale]}",
                      f"**{labels['follow']}:** {r['followUp'][locale]}"])
    parts.extend([f"## {labels['notes']}", labels["notes_text"]])
    for r in record["rounds"]:
        parts.extend([f"### {r['id']} · {r['title'][locale]}",
                      f"**{labels['model']}:** {r['modelAnswer'][locale]}",
                      f"**{labels['expected']}:** {r['expectedFollowUp'][locale]}",
                      f"**{labels['anchors']}**",
                      "\n".join(f"- {d}: {r['evaluationAnchors'][d][locale]}" for d in DIMENSIONS),
                      f"**{labels['errors']}**",
                      "\n".join(f"- {e[locale]}" for e in r["commonErrors"])])
    sheet = [f"| {labels['round']} | C | J | V | S | {labels['total']} |", "| --- | --- | --- | --- | --- | --- |"]
    sheet += [f"| {r['id']} |  |  |  |  | /{catalog['rubric']['roundMaximum']} |" for r in record["rounds"]]
    sheet += [f"| {labels['total']} |  |  |  |  | /{catalog['rubric']['sessionMaximum']} |"]
    parts.extend([f"## {labels['evaluation']}", labels["evaluation_text"], f"### {labels['sheet']}",
                  "\n".join(sheet), f"## {labels['feedback']}", labels["feedback_text"]])
    position = MOCK_ENTRIES.index(record["entryId"])
    previous = entries[MOCK_ENTRIES[position - 1]] if position else entries[QUESTIONS]
    nav = [f"[{labels['guide']}]({base}{GUIDE[locale]})", nav_link(labels["previous"], previous, locale, base)]
    if position + 1 < len(MOCK_ENTRIES):
        nav.append(nav_link(labels["next"], entries[MOCK_ENTRIES[position + 1]], locale, base))
    parts.extend([f"## {labels['nav']}", " · ".join(nav)])
    return "\n\n".join(parts) + "\n"


def render_all(catalog, manifest):
    entries = manifest_entries(manifest)
    return {entries[r["entryId"]]["localizedPaths"][locale]: render_page(r, catalog, manifest, locale)
            for r in catalog["records"] for locale in LOCALES}


def catalog_errors(catalog, schema, manifest):
    errors = schema_errors(catalog, schema)
    if errors:
        return errors
    entries = manifest_entries(manifest)
    sources = {eid for eid, e in entries.items()
               if e["type"] in ("lesson", "project") and e["status"] == "published"}
    inventory = manifest["inventory"]
    expected = []
    for level, eid, count, duration in zip(LEVELS, MOCK_ENTRIES, inventory["mocks"], inventory["mockMinutes"]):
        expected += [(f"M{PREFIX[level]}01", eid, level, duration, entries[eid]["difficulty"])] * count
    records = catalog["records"]
    actual = [(r["id"], r["entryId"], r["recommendedSeniority"], r["durationMinutes"], r["difficulty"])
              for r in records]
    if actual != expected or [r["order"] for r in records] != list(range(1, len(records) + 1)):
        return ["mock IDs, order, entries, seniority, duration or difficulty mismatch"]
    rubric = catalog["rubric"]
    if (rubric["roundMaximum"] != rubric["pointsPerDimension"] * len(DIMENSIONS)
            or rubric["sessionMaximum"] != rubric["roundMaximum"] * rubric["roundsPerMock"]
            or not 0 < rubric["revise"] < rubric["satisfactory"] <= rubric["sessionMaximum"]):
        errors.append("rubric arithmetic mismatch")
    titles = [r["title"]["en"] for m in records for r in m["rounds"]]
    if len(set(titles)) != len(titles):
        errors.append("duplicate round title")
    for record in records:
        rid = record["id"]
        if record["title"] != entries[record["entryId"]]["titles"]:
            errors.append(rid + ": title differs from the manifest")
        rounds = record["rounds"]
        if [(r["id"], r["order"]) for r in rounds] != [(f"{rid}-R{n}", n) for n in range(1, len(rounds) + 1)]:
            errors.append(rid + ": round IDs or order mismatch")
        if record["openingMinutes"] + record["closingMinutes"] + sum(r["minutes"] for r in rounds) \
                != record["durationMinutes"]:
            errors.append(rid + ": agenda minutes do not add up to the duration")
        for r in rounds:
            if not set(r["sourceIds"]) <= sources:
                errors.append(r["id"] + ": source is not a published lesson or project")
            if r["modelAnswer"]["en"] == r["prompt"]["en"]:
                errors.append(r["id"] + ": model answer repeats the prompt")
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
        return ["missing tracked mock catalog, schema or manifest"]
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
        return ["mock catalog error: " + str(exc)]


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
    print(f"Mocks: {0 if errors else 3} mock interviews; {0 if errors else 9} pages; {len(errors)} errors.")
    raise SystemExit(bool(errors))
