"""Final curriculum QA: locale parity, anchors, locale links, link forms and structural parity of tracked Markdown.

Each check works on a {path: text} mapping, so tests can pass synthetic trees. The repository run reads
only Git-tracked regular files, like the other validators.
"""
import collections
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit

from scripts.assessment_catalog import LABELS
from scripts.validate import LINK, ROOT, tracked_regular_files

LOCALES = ("en", "pt-BR", "es")
LOCALIZED = "docs/localized/"
# GitHub reads these templates only in English; they are repository tooling, not guide content.
EXEMPT_PREFIX = ".github/"
# Fences may sit behind container prefixes: indentation (spaces or tabs), blockquote markers and list markers,
# nested in any order. Whatever the prefix, the fence holds code.
CONTAINER = r"(?:[ \t>]|[-*+][ \t]|\d{1,9}[.)][ \t])*"
FENCE = re.compile(CONTAINER + r"(`{3,}|~{3,})(.*)")
HEADING = re.compile(r"^ {0,3}(#{1,6}) +(.+?)(?: +#+)? *$")
SETEXT = re.compile(r"^ {0,3}(=+|-+) *$")
NOT_PARAGRAPH = re.compile(r"^ *(?:$|#|\||>|[-*+] |\d+\. )")
IMAGE = re.compile(r"!\[[^\]\n]*\]\(([^)\s]+)\)")
# Only plain [text](target) links and ![alt](target) images are checked. Whatever link syntax is left after
# removing them and inline code (titled links, reference links and definitions, autolinks, raw HTML links)
# would bypass the checks, so it is refused.
CODE_SPAN = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
# Indented code blocks are not compared as code, so prose indented by four spaces or a tab is refused.
QUOTE = re.compile(r"(?: {0,3}> ?)*")
LEFTOVER = re.compile(r"\]\s*[(\[:]|<(?:https?|mailto|ftp):|<a\s|<img\b|\b(?:href|src)\s*=", re.I)
# The centered README presentation blocks use plain HTML: <a href="..."> with an optional title, and <img> with
# only src, alt, width and height in double quotes. These are checked like Markdown links and images; any
# other HTML link or image form is left over and refused.
HTML_LINK = re.compile(r'<a\s+href="([^"\s<>]+)"(?:\s+title="[^"<>]*")?\s*>', re.I)
HTML_IMAGE = re.compile(r'<img((?:\s+(?:src|alt|width|height)="[^"<>]*")+)\s*/?>', re.I)
HTML_SRC = re.compile(r'\ssrc="([^"\s<>]+)"')
# Localized variants count as one target in structure parity: an asset named name-en/-pt-br/-es, and the
# README or community page of another GitHub repository in its root or docs/localized/ form.
ASSET_VARIANT = re.compile(r"-(?:en|pt-br|es)(\.(?:svg|png))$")
GITHUB_PAGE = re.compile(r"(https://github\.com/[^/]+/[^/]+/blob/[^/]+/)([^?#]+\.md)$")
LIST_ITEM = re.compile(r"[ \t]*(?:[-*+]|\d{1,9}[.)])(?:[ \t]|$)")
# The one translated line allowed inside a code block: the empty-result marker of a text result block.
NO_ROWS = {locale: LABELS[locale]["no_rows"] for locale in LOCALES}


def split(path):
    """Return (group, locale) for a Markdown path; root community files are localized under docs/localized/."""
    match = re.fullmatch(r"(.*)\.(pt-BR|es)\.md", path)
    if not match:
        return path, "en"
    stem, locale = match.groups()
    if stem.startswith(LOCALIZED) and "/" not in stem[len(LOCALIZED):]:
        stem = stem[len(LOCALIZED):]
    return stem + ".md", locale


def blocks(text):
    """Split Markdown into prose lines and fenced code blocks (opening info string plus body)."""
    prose, code, fence, body = [], [], None, []
    for line in text.split("\n"):
        if fence:
            if re.fullmatch(CONTAINER + re.escape(fence[0]) + "{" + str(len(fence)) + ",}[ \t]*", line):
                code.append((info, "\n".join(body)))
                fence = None
            else:
                body.append(line)
            continue
        match = FENCE.fullmatch(line)
        if match:
            fence, info, body = match.group(1), match.group(2).strip(), []
            prose.append("")
        else:
            prose.append(line)
    if fence:
        code.append((info, "\n".join(body) + "\0unclosed"))
    return prose, code


def heading_text(raw):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", raw)
    return re.sub(r"[`*]|<[^>]+>", "", text)


def headings(prose):
    """(level, text) for ATX headings (up to three spaces of indent) and setext headings."""
    found = []
    for n, line in enumerate(prose):
        match = HEADING.fullmatch(line)
        if match:
            found.append((len(match.group(1)), match.group(2)))
        elif n and SETEXT.fullmatch(line) and not NOT_PARAGRAPH.match(prose[n - 1]):
            found.append((1 if line.strip()[0] == "=" else 2, prose[n - 1].strip()))
    return found


def slugs(text):
    """GitHub-style heading anchors: lowercase, punctuation dropped, spaces to hyphens, -N for repeats."""
    seen, result = collections.Counter(), set()
    for _, raw in headings(blocks(text)[0]):
        slug = re.sub(r"[^\w\- ]", "", heading_text(raw).strip().lower()).replace(" ", "-")
        result.add(slug if not seen[slug] else f"{slug}-{seen[slug]}")
        seen[slug] += 1
    return result


def prose_lines(text):
    """Prose lines with inline code spans removed: GitHub renders no link inside code."""
    return [CODE_SPAN.sub("", line) for line in blocks(text)[0]]


def links(text):
    return [target for line in prose_lines(text) for target in LINK.findall(line) + HTML_LINK.findall(line)]


def html_image_sources(line):
    """The src of each supported <img> tag; a tag without exactly one src yields None."""
    found = []
    for attributes in HTML_IMAGE.findall(line):
        sources = HTML_SRC.findall(attributes)
        found.append(sources[0] if len(sources) == 1 else None)
    return found


def images(text):
    return [target for line in prose_lines(text)
            for target in IMAGE.findall(line) + html_image_sources(line) if target is not None]


def stripped(line):
    return HTML_IMAGE.sub("", HTML_LINK.sub("", IMAGE.sub("", LINK.sub("", line))))


def form_errors(texts, files):
    """Link forms the other checks cannot follow are refused; local images must be tracked files."""
    errors = []
    for path in sorted(texts):
        for line in blocks(texts[path])[0]:
            rest = line[QUOTE.match(line).end():]
            if rest.startswith(("    ", "\t")) and rest.strip():
                errors.append(f"{path}: indented code or deep indentation, use a fenced block: {rest.strip()[:40]}")
        for line in prose_lines(texts[path]):
            if LEFTOVER.search(stripped(line)) or None in html_image_sources(line):
                errors.append(f"{path}: unsupported link form: {line.strip()[:60]}")
        for target in links(texts[path]) + images(texts[path]):
            if target.startswith("<"):
                errors.append(f"{path}: unsupported link form: {target[:60]}")
        for target in images(texts[path]):
            destination, _ = resolve(path, target)
            if destination is not None and destination not in files:
                errors.append(f"{path}: missing image {target}")
    return errors


def resolve(path, target):
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return None, None
    destination = path if not parsed.path else posixpath.normpath(
        posixpath.join(posixpath.dirname(path), unquote(parsed.path)))
    return destination, unquote(parsed.fragment)


def parity_errors(texts):
    groups = collections.defaultdict(set)
    for path in texts:
        if not path.startswith(EXEMPT_PREFIX):
            group, locale = split(path)
            groups[group].add(locale)
    return [f"{group}: missing locale {locale}" for group, found in sorted(groups.items())
            for locale in LOCALES if locale not in found]


def anchor_errors(texts):
    anchors, errors = {}, []
    for path in sorted(texts):
        for target in links(texts[path]):
            destination, fragment = resolve(path, target)
            if not fragment or destination is None:
                continue
            if destination not in texts:
                if destination.endswith(".md"):
                    errors.append(f"{path}: link to untracked page {target}")
                continue
            if destination not in anchors:
                anchors[destination] = slugs(texts[destination])
            if fragment.lower() not in anchors[destination]:
                errors.append(f"{path}: missing anchor {target}")
    return errors


def locale_link_errors(texts):
    """A localized page links to another page's own locale when that locale exists; language switchers excepted."""
    groups = collections.defaultdict(set)
    for path in texts:
        groups[split(path)[0]].add(split(path)[1])
    errors = []
    for path in sorted(texts):
        own, locale = split(path)
        if path.startswith(EXEMPT_PREFIX):
            continue
        for target in links(texts[path]):
            destination, _ = resolve(path, target)
            if destination in texts and destination.endswith(".md"):
                group, other = split(destination)
                if group != own and other != locale and locale in groups[group]:
                    errors.append(f"{path}: links to the {other} page {target}")
    return errors


def variant_errors(texts, files):
    """A localized page uses its own locale variant of a localized asset when that variant exists."""
    errors = []
    for path in sorted(texts):
        locale = split(path)[1].lower()
        if path.startswith(EXEMPT_PREFIX) or locale == "en":
            continue
        for target in images(texts[path]):
            destination, _ = resolve(path, target)
            if destination is not None and ASSET_VARIANT.search(destination):
                own = ASSET_VARIANT.sub(f"-{locale}\\1", destination)
                if own != destination and own in files:
                    errors.append(f"{path}: uses another locale's image {target}")
    return errors


def canonical_external(target):
    match = GITHUB_PAGE.fullmatch(target)
    return match.group(1) + split(match.group(2))[0] if match else target


def canonical_image(path, target):
    destination = resolve(path, target)[0]
    return ASSET_VARIANT.sub(r"-en\1", destination) if destination is not None else target


def canonical_result(body, locale):
    """Map a localized empty-result marker to English; an untranslated English marker stays distinct."""
    lines = []
    for line in body.split("\n"):
        if locale != "en" and line == NO_ROWS["en"]:
            line = "\0untranslated " + line
        elif line == NO_ROWS[locale]:
            line = NO_ROWS["en"]
        lines.append(line)
    return "\n".join(lines)


def unquoted(line):
    return line[QUOTE.match(line).end():]


def shape(path, text, locale="en"):
    """Locale-independent outline of a page: what translation must not change."""
    prose, code = blocks(text)
    code = [(info, canonical_result(body, locale) if info == "text" else body) for info, body in code]
    local, external = collections.Counter(), collections.Counter()
    for target in links(text):
        destination, _ = resolve(path, target)
        if destination is None:
            external[canonical_external(target)] += 1
        else:
            local[split(destination)[0] if destination.endswith(".md") else destination] += 1
    return {
        "heading levels": [level for level, _ in headings(prose)],
        "code blocks": code,
        # Counted after any blockquote prefix. "prose lines" catches a removed line whatever its Markdown form.
        "prose lines": sum(bool(line.strip()) for line in prose),
        "table rows": sum(unquoted(line).lstrip().startswith("|") for line in prose),
        "list items": sum(bool(LIST_ITEM.match(unquoted(line))) for line in prose),
        "local link targets": local,
        "external links": external,
        "images": collections.Counter(canonical_image(path, t) for t in images(text)),
    }


def structure_errors(texts):
    groups = collections.defaultdict(dict)
    for path in texts:
        if not path.startswith(EXEMPT_PREFIX):
            group, locale = split(path)
            groups[group][locale] = path
    errors = []
    for group, paths in sorted(groups.items()):
        if set(paths) != set(LOCALES):
            continue
        english = shape(paths["en"], texts[paths["en"]])
        for locale in LOCALES[1:]:
            other = shape(paths[locale], texts[paths[locale]], locale)
            errors += [f"{paths[locale]}: {key} differ from {paths['en']}" for key in english
                       if other[key] != english[key]]
    return errors


def qa_errors(texts, files=None):
    files = set(texts) if files is None else set(files)
    return (parity_errors(texts) + anchor_errors(texts) + locale_link_errors(texts) + form_errors(texts, files)
            + variant_errors(texts, files) + structure_errors(texts))


def validate_repository(root=ROOT):
    paths, errors = tracked_regular_files(root.resolve(strict=True))
    if errors:
        return errors, 0
    try:
        texts = {p: f.read_bytes().decode("utf-8") for p, f in paths.items() if p.endswith(".md")}
    except (OSError, UnicodeError) as exc:
        return ["final QA read error: " + str(exc)], 0
    return qa_errors(texts, paths), len(texts)


if __name__ == "__main__":
    errors, count = validate_repository()
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Final QA: {count} Markdown files; locale parity, anchors, locale links, link forms, image variants "
          f"and structure; "
          f"{len(errors)} errors.")
    raise SystemExit(bool(errors))
