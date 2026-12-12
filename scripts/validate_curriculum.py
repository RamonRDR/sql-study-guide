"""Stdlib-only validation of the planned curriculum contract (not a runtime consumer)."""
import json
import re
import sys

from scripts.validate import ROOT, tracked_regular_files

MANIFEST = "curriculum/manifest.json"
SCHEMA = "schemas/curriculum-manifest.schema.json"
COUNTS = (8, 8, 10, 7, 9, 10, 9, 9, 8, 8, 8, 8, 12, 8)
LESSON_MODULES = 11
PROJECT_INDEX, REFERENCE_INDEX, ASSESSMENT_INDEX = 11, 12, 13
TOTAL_ENTRIES = 122
LOCALES = ("en", "pt-BR", "es")
LEVELS = ("junior", "mid-level", "senior")
INVENTORY = {
    "quizzes": [64, 64, 32], "exercises": [12, 12, 6],
    "technicalQuestions": [24, 24, 12], "projects": [3, 3, 2],
    "mocks": [1, 1, 1], "mockMinutes": [30, 45, 60],
    "seniorityOrder": list(LEVELS), "assessmentRecords": 253,
    "referenceOperations": 100, "referenceCategories": 12,
}
PROJECTS = ("inventory-catalog-database", "sales-stock-reports", "data-cleanup-validation",
            "order-processing-transactions", "window-analytics", "schema-migration-refactoring",
            "query-performance-tuning", "secure-data-access-layer")
ASSESSMENTS = ("quiz-junior", "quiz-mid", "quiz-senior", "exercises",
               "technical-questions", "mock-junior", "mock-mid", "mock-senior")
# This is a deliberately restricted JSON Schema evaluator, not a general
# implementation of the 2020-12 standard. Unknown keywords fail closed.
KEYWORDS = {"$schema", "$id", "title", "type", "properties", "required",
            "additionalProperties", "items", "minItems", "maxItems",
            "uniqueItems", "const", "enum", "minimum", "minLength", "pattern"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("invalid JSON constant: " + value)


def parse_json(text):
    return json.loads(text, object_pairs_hook=unique_object,
                      parse_constant=reject_constant)


def same_json(a, b):
    # Python bool == int; JSON types must not be conflated.
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def schema_errors(value, schema, path="$"):
    if not isinstance(schema, dict) or set(schema) - KEYWORDS:
        return [path + ": unsupported schema keyword or node"]
    errors = []
    kind = schema.get("type")
    types = {"object": dict, "array": list, "string": str, "integer": int}
    if kind is not None:
        if kind not in types or type(value) is not types[kind]:
            return [path + ": invalid type"]
    if "const" in schema and not same_json(value, schema["const"]):
        errors.append(path + ": const mismatch")
    if "enum" in schema and not any(same_json(value, v) for v in schema["enum"]):
        errors.append(path + ": enum mismatch")
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(path + ": missing " + key)
        if schema.get("additionalProperties") is False:
            for key in sorted(value.keys() - properties.keys()):
                errors.append(path + ": unexpected " + key)
        for key in sorted(value.keys() & properties.keys()):
            errors.extend(schema_errors(value[key], properties[key], path + "." + key))
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0) or len(value) > schema.get("maxItems", len(value)):
            errors.append(path + ": invalid array length")
        if schema.get("uniqueItems") and len({json.dumps(v, sort_keys=True) for v in value}) != len(value):
            errors.append(path + ": duplicate array item")
        if "items" in schema:
            for index, item in enumerate(value):
                errors.extend(schema_errors(item, schema["items"], f"{path}[{index}]"))
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(path + ": string too short")
        if "pattern" in schema and not re.fullmatch(schema["pattern"], value):
            errors.append(path + ": invalid pattern")
    if type(value) is int and value < schema.get("minimum", value):
        errors.append(path + ": below minimum")
    return errors


def expected_folder(module, slug):
    if module == "M11":
        return "projects/" + slug
    if module == "M12":
        return "reference/" + slug
    if module == "M13":
        if slug.startswith("quiz-"):
            return "quizzes/" + slug[5:]
        if slug.startswith("mock-"):
            return "interviews/mocks/" + slug[5:]
        return {"exercises": "exercises", "technical-questions": "interviews/questions"}.get(slug)
    return "modules/" + module.lower() + "/" + slug


WINDOWS_DEVICE_NAMES = frozenset(
    {"con", "prn", "aux", "nul", "conin$", "conout$"} |
    {prefix + digit for prefix in ("com", "lpt") for digit in "123456789¹²³"}
)


def windows_reserved_component(path):
    # The stem before the first dot is reserved even with an extension.
    # The manifest's ASCII path pattern already excludes trailing spaces,
    # trailing dots and other forbidden Windows characters.
    return next((part for part in path.split("/")
                 if part.split(".", 1)[0].rstrip(" ").casefold() in WINDOWS_DEVICE_NAMES), None)


def ancestors(path):
    parts = path.split("/")
    return {"/".join(parts[:i]) for i in range(1, len(parts))}


def path_prefixes(paths):
    return {parent for path in paths for parent in ancestors(path)}


def validate_manifest(manifest, schema, tracked_paths=()):
    errors = schema_errors(manifest, schema)
    if errors:
        return errors
    # The schema is an additional structural contract; invariants below
    # independently enforce the approved inventory and graph.
    if not same_json(manifest["inventory"], INVENTORY):
        errors.append("Extended inventory mismatch")
    modules = manifest["modules"]
    if [m["id"] for m in modules] != [f"M{i:02}" for i in range(len(COUNTS))]:
        errors.append("module IDs or order mismatch")
    if [len(m["entries"]) for m in modules] != list(COUNTS):
        errors.append("module entry counts mismatch")
    if [m["order"] for m in modules] != list(range(1, len(COUNTS) + 1)):
        errors.append("module order mismatch")
    entries = [e for m in modules for e in m["entries"]]
    ids = [e["id"] for e in entries]
    if len(entries) != TOTAL_ENTRIES or len(set(ids)) != len(ids):
        errors.append("entry count or duplicate ID")
    seen_modules = set()
    seen_entries = set()
    paths = set()
    tracked = {path.casefold() for path in tracked_paths}
    tracked_directories = path_prefixes(tracked)
    planned_directories = set()
    reference_total = 0
    for i, module in enumerate(modules):
        mid = module["id"]
        if any(not module["titles"][locale].strip() for locale in LOCALES):
            errors.append(mid + ": empty localized module title")
        if not set(module["prerequisites"]) <= seen_modules:
            errors.append(mid + ": unknown, self or forward module dependency")
        seen_modules.add(mid)
        expected_type = "lesson" if i < LESSON_MODULES else ("project", "reference-category", "assessment")[i - LESSON_MODULES]
        if [e["order"] for e in module["entries"]] != list(range(1, len(module["entries"]) + 1)):
            errors.append(mid + ": entry order mismatch")
        if i == PROJECT_INDEX and tuple(e["id"].split(".", 1)[-1] for e in module["entries"]) != PROJECTS:
            errors.append("project inventory mismatch")
        if i == ASSESSMENT_INDEX and tuple(e["id"].split(".", 1)[-1] for e in module["entries"]) != ASSESSMENTS:
            errors.append("assessment navigation mismatch")
        for j, entry in enumerate(module["entries"]):
            eid = entry["id"]
            slug = eid.split(".", 1)[-1]
            if entry["moduleId"] != mid or not eid.startswith(mid.lower() + ".") or entry["type"] != expected_type:
                errors.append(eid + ": module or type mismatch")
            if not set(entry["prerequisites"]) <= seen_entries:
                errors.append(eid + ": unknown, self or forward entry dependency (cycle forbidden)")
            seen_entries.add(eid)
            if any(not entry["titles"][loc].strip() or
                   any(not objective.strip() for objective in entry["objectives"][loc])
                   for loc in LOCALES):
                errors.append(eid + ": empty localized text")
            if len({len(entry["objectives"][locale]) for locale in LOCALES}) != 1:
                errors.append(eid + ": localized objective count mismatch")
            if i == PROJECT_INDEX:
                expected_level = LEVELS[0 if j < 3 else 1 if j < 6 else 2]
                if entry["recommendedSeniority"] != expected_level:
                    errors.append(eid + ": project seniority mismatch")
            if i == ASSESSMENT_INDEX:
                expected_level = ("junior", "mid-level", "senior", "all", "all",
                                  "junior", "mid-level", "senior")[j] if j < 8 else None
                if entry["recommendedSeniority"] != expected_level:
                    errors.append(eid + ": assessment seniority mismatch")
            if i == REFERENCE_INDEX:
                if "targetOperations" not in entry:
                    errors.append(eid + ": missing operation target")
                else:
                    reference_total += entry["targetOperations"]
            elif "targetOperations" in entry:
                errors.append(eid + ": operation target on non-reference entry")
            folder = expected_folder(mid, slug)
            for locale, suffix in zip(LOCALES, ("", ".pt-BR", ".es")):
                path = entry["localizedPaths"][locale]
                if not folder or path != folder + "/README" + suffix + ".md":
                    errors.append(eid + ": noncanonical localized path")
                if windows_reserved_component(path) is not None:
                    errors.append(eid + ": Windows reserved path component: " + path)
                folded = path.casefold()
                parents = ancestors(folded)
                if folded in paths:
                    errors.append(eid + ": duplicate localized path")
                if parents & paths or folded in planned_directories:
                    errors.append(eid + ": planned file/directory conflict: " + path)
                if folded in tracked:
                    errors.append(eid + ": planned path already tracked (case-insensitive): " + path)
                if parents & tracked or folded in tracked_directories:
                    errors.append(eid + ": tracked file/directory conflict: " + path)
                paths.add(folded)
                planned_directories.update(parents)
    if reference_total != INVENTORY["referenceOperations"]:
        errors.append("reference operation target mismatch")
    return errors


def validate_repository(root=ROOT):
    paths, errors = tracked_regular_files(root.resolve(strict=True))
    if errors:
        return errors
    if MANIFEST not in paths or SCHEMA not in paths:
        return ["missing tracked curriculum manifest or schema"]
    try:
        manifest = parse_json(paths[MANIFEST].read_text(encoding="utf-8"))
        schema = parse_json(paths[SCHEMA].read_text(encoding="utf-8"))
        return validate_manifest(manifest, schema, paths)
    except (ValueError, OSError, KeyError, TypeError, IndexError, re.error) as exc:
        return ["curriculum contract error: " + str(exc)]


if __name__ == "__main__":
    errors = validate_repository()
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Curriculum: {0 if errors else len(COUNTS)} modules; {0 if errors else TOTAL_ENTRIES} planned entries; {len(errors)} errors.")
    raise SystemExit(bool(errors))
