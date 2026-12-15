"""Offline, read-only reference consumer for a pinned SQL Study Guide revision.

A future Learning Hub consumer adopts this guide by an external revision lock
(schemas/revision-lock.schema.json): an exact commit, its tree, the contract
versions and the Git blob IDs of the canonical machine-readable files. This
module checks such a lock against a local Git object database without checking
out, fetching, materializing or executing anything from the snapshot:

1. the lock is strict JSON that matches the trusted schema shipped with this
   tooling (not a schema taken from the snapshot);
2. the commit and tree exist locally, the commit names the locked tree, and the
   recursive tree has only regular 100644 files with safe, collision-free paths
   inside fixed size limits;
3. every blob is read by its full ID, its Git hash is recomputed, and the locked
   paths carry exactly the locked blob IDs;
4. the snapshot's schemas are byte-identical to the trusted schemas, its
   catalogs declare the locked versions, and the trusted validators and
   renderers accept the snapshot in memory: the manifest with its published
   pages, the four catalogs with their byte-exact generated pages, and every
   local Markdown link.

Usage: python -m scripts.learning_hub_consumer --repository PATH --lock PATH
Exit 0 on PASS, 1 on HOLD (one fixed category, no raw details), 2 on usage
errors. A self-consistent lock is not an approval: the caller must compare it
with the separately approved pin. Git object identity is not signature
verification.
"""
import argparse
import hashlib
import os
import posixpath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from scripts import assessment_catalog, interview_catalog, mock_catalog, reference_catalog
from scripts.validate import LINK, ROOT
from scripts.validate_curriculum import MANIFEST, SCHEMA, parse_json, schema_errors, validate_manifest, \
    windows_reserved_component

LOCK_SCHEMA = "schemas/revision-lock.schema.json"
REFERENCE_LOCK = "tests/fixtures/learning-hub/reference-lock.json"
CATALOGS = {"references": reference_catalog, "assessments": assessment_catalog,
            "interviews": interview_catalog, "mocks": mock_catalog}
LOCKED_PATHS = (MANIFEST, *(m.CATALOG for m in CATALOGS.values()), SCHEMA, *(m.SCHEMA for m in CATALOGS.values()),
                "dataset/inventory/schema.sql", "dataset/inventory/seed.sql")
TRUSTED_SCHEMAS = (SCHEMA, *(m.SCHEMA for m in CATALOGS.values()))
MAX_LOCK_BYTES = 32 * 1024
MAX_ENTRIES = 2048  # files and directories of the pinned tree
MAX_BLOB_BYTES = 4 * 1024 * 1024
MAX_TOTAL_BYTES = 32 * 1024 * 1024
MAX_PATH = 240
MAX_DEPTH = 16
GIT_TIMEOUT = 60
FULL_ID = re.compile(r"[0-9a-f]{40}")
SAFE_COMPONENT = re.compile(r"[A-Za-z0-9._-]+")
CATEGORIES = ("lock", "objects", "tree", "content")


class Hold(Exception):
    """A fail-closed result with one of the fixed CATEGORIES."""

    def __init__(self, category):
        super().__init__(category)
        self.category = category


def git_env():
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0", LC_ALL="C")
    return env


def git(repository, *args, data=None):
    command = ["git", "-c", "protocol.allow=never", "-c", "core.fsmonitor=false", "-C", repository, *args]
    try:
        result = subprocess.run(command, input=data, capture_output=True, timeout=GIT_TIMEOUT, env=git_env(),
                                shell=False, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise Hold("objects") from None
    if result.returncode != 0:
        raise Hold("objects")
    return result.stdout


def read_lock(path):
    try:
        with open(path, "rb") as handle:
            raw = handle.read(MAX_LOCK_BYTES + 1)
        if len(raw) > MAX_LOCK_BYTES:
            raise Hold("lock")
        lock = parse_json(raw.decode("utf-8"))
        schema = parse_json((ROOT / LOCK_SCHEMA).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError, RecursionError):  # deep nesting is a rejected lock
        raise Hold("lock") from None
    if schema_errors(lock, schema) or set(lock["blobs"]) != set(LOCKED_PATHS):
        raise Hold("lock")
    return lock


def check_repository(repository):
    if git(repository, "rev-parse", "--is-bare-repository").strip() not in (b"true", b"false"):
        raise Hold("objects")
    partial = subprocess.run(["git", "-C", repository, "config", "--get", "extensions.partialClone"],
                             capture_output=True, timeout=GIT_TIMEOUT, env=git_env(), check=False)
    if partial.returncode == 0:
        raise Hold("objects")


def object_type(repository, oid):
    try:
        return git(repository, "cat-file", "-t", oid).strip().decode("ascii")
    except UnicodeError:
        raise Hold("objects") from None


def commit_tree(repository, revision):
    if object_type(repository, revision) != "commit":
        raise Hold("objects")
    header = git(repository, "cat-file", "commit", revision).split(b"\n\n", 1)[0]
    try:
        trees = [line[5:].decode("ascii") for line in header.split(b"\n") if line.startswith(b"tree ")]
    except UnicodeError:  # a malformed commit header is an object failure, not a crash
        raise Hold("objects") from None
    if len(trees) != 1 or not FULL_ID.fullmatch(trees[0]):
        raise Hold("objects")
    return trees[0]


def safe_path(path):
    parts = path.split("/")
    return (len(path) <= MAX_PATH and len(parts) <= MAX_DEPTH and windows_reserved_component(path) is None
            and all(SAFE_COMPONENT.fullmatch(p) and p not in (".", "..") and not p.endswith(".")
                    for p in parts))


def list_tree(repository, tree):
    if object_type(repository, tree) != "tree":
        raise Hold("objects")
    # -t lists every subtree too, so a directory is checked even when no file descends from it.
    entries, folded, spelled, count, total = {}, set(), {}, 0, 0
    for record in filter(None, git(repository, "ls-tree", "-r", "-t", "-z", "-l", "--full-tree", tree).split(b"\0")):
        try:
            header, raw_path = record.split(b"\t", 1)
            mode, kind, oid, size = header.decode("ascii").split()
            path = raw_path.decode("ascii")
        except (UnicodeError, ValueError):
            raise Hold("tree") from None
        count += 1
        if count > MAX_ENTRIES or not FULL_ID.fullmatch(oid) or not safe_path(path):
            raise Hold("tree")
        key = path.casefold()
        if kind == "tree" and mode == "040000" and size == "-":
            # One spelling per directory, and no file of the same folded name.
            if spelled.setdefault(key, path) != path or key in folded:
                raise Hold("tree")
            continue
        if mode != "100644" or kind != "blob" or not size.isdigit():
            raise Hold("tree")
        size = int(size)
        if key in folded or key in spelled or size > MAX_BLOB_BYTES:
            raise Hold("tree")
        # Every directory prefix must keep one spelling, or Docs/ and docs/ merge on case-insensitive disks.
        for directory in prefixes(path):
            if spelled.setdefault(directory.casefold(), directory) != directory:
                raise Hold("tree")
        folded.add(key)
        total += size
        entries[path] = (oid, size)
        if total > MAX_TOTAL_BYTES:
            raise Hold("tree")
    if any(p in folded for key in folded for p in prefixes(key)):
        raise Hold("tree")
    return entries


def prefixes(path):
    parts = path.split("/")
    return ["/".join(parts[:n]) for n in range(1, len(parts))]


def read_blobs(repository, entries):
    order = sorted(entries)
    request = "".join(entries[path][0] + "\n" for path in order).encode("ascii")
    output = git(repository, "cat-file", "--batch", data=request)
    blobs, offset = {}, 0
    for path in order:
        oid, size = entries[path]
        end = output.find(b"\n", offset)
        if end < 0 or output[offset:end] != f"{oid} blob {size}".encode("ascii"):
            raise Hold("objects")
        data = output[end + 1:end + 1 + size]
        offset = end + 2 + size
        if len(data) != size or output[offset - 1:offset] != b"\n":
            raise Hold("objects")
        if hashlib.sha1(b"blob %d\0" % size + data).hexdigest() != oid:
            raise Hold("objects")
        blobs[path] = data
    if offset != len(output):
        raise Hold("objects")
    return blobs


def text(blobs, path):
    return blobs[path].decode("utf-8")


def link_errors(blobs):
    files = set(blobs)
    directories = {"."} | {p for path in files for p in prefixes(path)}  # "." is the snapshot root
    errors = []
    for path in sorted(p for p in files if p.endswith(".md")):
        for target in LINK.findall(text(blobs, path)):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parsed.path)))
            if resolved.startswith("../") or resolved == ".." or (resolved not in files
                                                                   and resolved not in directories):
                errors.append(path)
    return errors


def validate_snapshot(lock, blobs):
    for path in TRUSTED_SCHEMAS:
        if blobs.get(path) != (ROOT / path).read_bytes():
            raise Hold("content")
    manifest = parse_json(text(blobs, MANIFEST))
    if manifest["schemaVersion"] != lock["versions"]["manifest"] or manifest["guideId"] != lock["guideId"]:
        raise Hold("content")
    contents = {path: text(blobs, path) for path in blobs if path.endswith(".md")}
    if validate_manifest(manifest, parse_json(text(blobs, SCHEMA)), list(blobs), contents):
        raise Hold("content")
    for key, module in CATALOGS.items():
        catalog = parse_json(text(blobs, module.CATALOG))
        if catalog["schemaVersion"] != lock["versions"][key]:
            raise Hold("content")
        if module.catalog_errors(catalog, parse_json(text(blobs, module.SCHEMA)), manifest):
            raise Hold("content")
        for path, page in module.render_all(catalog, manifest).items():
            if contents.get(path) != page:
                raise Hold("content")
    if link_errors(blobs):
        raise Hold("content")


def consume(repository, lock_path):
    """Return PASS or the HOLD category for a repository and a lock file; never writes."""
    try:
        lock = read_lock(lock_path)
        check_repository(repository)
        if commit_tree(repository, lock["revision"]) != lock["tree"]:
            raise Hold("objects")
        entries = list_tree(repository, lock["tree"])
        for path, oid in lock["blobs"].items():
            if path not in entries or entries[path][0] != oid:
                raise Hold("tree")
        blobs = read_blobs(repository, entries)
        try:
            validate_snapshot(lock, blobs)
        except (ValueError, KeyError, TypeError, IndexError, StopIteration, UnicodeError, OSError, re.error,
                RecursionError):
            raise Hold("content") from None
        return "PASS"
    except Hold as hold:
        return hold.category


def main(argv=None):
    parser = argparse.ArgumentParser(prog="learning_hub_consumer", add_help=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--lock", required=True)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return exc.code
    result = consume(args.repository, args.lock)
    print("Learning Hub consumer: PASS" if result == "PASS" else f"Learning Hub consumer: HOLD ({result})")
    return 0 if result == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
