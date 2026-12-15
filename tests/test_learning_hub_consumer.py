import contextlib
import io
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.learning_hub_consumer import (LOCKED_PATHS, MAX_BLOB_BYTES, MAX_LOCK_BYTES, REFERENCE_LOCK, consume,
                                           main)
from scripts.validate import ROOT

IDENTITY = {"GIT_AUTHOR_NAME": "Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.com",
            "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z", "GIT_COMMITTER_NAME": "Fixture",
            "GIT_COMMITTER_EMAIL": "fixture@example.com", "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z"}


def run(repository, *args, data=None, env=None):
    return subprocess.run(["git", "-C", str(repository), *args], input=data, capture_output=True, check=True,
                          env={**os.environ, **(env or {})}).stdout


class LearningHubConsumerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.base = Path(cls.tmp.name)
        cls.reference = json.loads((ROOT / REFERENCE_LOCK).read_text(encoding="utf-8"))
        cls.repo = cls.base / "repo"
        subprocess.run(["git", "clone", "-q", "--no-checkout", "--no-hardlinks", str(ROOT), str(cls.repo)],
                       check=True, capture_output=True)
        cls.counter = 0

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def write_lock(self, lock):
        self.counter += 1
        path = self.base / f"lock-{self.counter}.json"
        path.write_text(json.dumps(lock), encoding="utf-8")
        return str(path)

    def synthetic(self, *changes):
        """Commit the reference tree with (path, mode, bytes or None) changes; return a matching lock."""
        index = str(self.base / f"index-{self.counter}")
        env = {"GIT_INDEX_FILE": index}
        run(self.repo, "read-tree", self.reference["tree"], env=env)
        for path, mode, data in changes:
            if data is None:
                run(self.repo, "update-index", "--force-remove", "--", path, env=env)
            else:
                oid = run(self.repo, "hash-object", "-w", "--stdin", data=data).decode().strip()
                # Fixtures are hostile on purpose: let Git for Windows index names it would refuse.
                run(self.repo, "-c", "core.protectNTFS=false", "update-index", "--add", "--cacheinfo",
                    f"{mode},{oid},{path}", env=env)
        tree = run(self.repo, "write-tree", env=env).decode().strip()
        commit = run(self.repo, "commit-tree", tree, "-m", "fixture", env=IDENTITY).decode().strip()
        blobs = {}
        for path in LOCKED_PATHS:
            listing = run(self.repo, "ls-tree", tree, "--", path).decode().split()
            blobs[path] = listing[2] if listing else "0" * 40
        lock = dict(self.reference, revision=commit, tree=tree, blobs=blobs)
        return self.write_lock(lock), lock

    def with_root_trees(self, *names, depth=1):
        """Add empty subtrees (nested depth levels) to the reference root; return a matching lock."""
        empty = run(self.repo, "mktree", data=b"").decode().strip()
        for _ in range(depth - 1):
            empty = run(self.repo, "mktree", data=f"040000 tree {empty}\tlevel\n".encode()).decode().strip()
        listing = run(self.repo, "ls-tree", "-z", self.reference["tree"])
        listing += b"".join(f"040000 tree {empty}\t{name}".encode() + b"\0" for name in names)
        tree = run(self.repo, "mktree", "-z", data=listing).decode().strip()
        commit = run(self.repo, "commit-tree", tree, "-m", "fixture", env=IDENTITY).decode().strip()
        lock = dict(self.reference, revision=commit, tree=tree)
        return self.write_lock(lock)

    def test_directory_entries_are_checked_without_files(self):
        self.assertEqual(consume(str(self.repo), self.with_root_trees("drafts")), "PASS")
        cases = {
            "empty reserved Windows directory": (("CON",), 1),
            "empty directory case collision": (("DOCS",), 1),
            "empty unsafe directory name": (("my drafts",), 1),
            "empty directory beyond depth": (("deep",), 17),
        }
        for name, (names, depth) in cases.items():
            with self.subTest(name=name):
                self.assertEqual(consume(str(self.repo), self.with_root_trees(*names, depth=depth)), "tree")

    def blob(self, path):
        return run(self.repo, "cat-file", "blob", f"{self.reference['revision']}:{path}")

    def test_reference_lock_passes_on_this_repository_and_clone(self):
        self.assertEqual(consume(str(ROOT), str(ROOT / REFERENCE_LOCK)), "PASS")
        self.assertEqual(consume(str(self.repo), str(ROOT / REFERENCE_LOCK)), "PASS")
        self.assertEqual(set(self.reference["blobs"]), set(LOCKED_PATHS))

    def test_lock_schema_patterns_are_anchored(self):
        # Standard JSON Schema validators search patterns; only anchors make them match whole IDs.
        schema = json.loads((ROOT / "schemas/revision-lock.schema.json").read_text(encoding="utf-8"))
        patterns = []

        def walk(node):
            if isinstance(node, dict):
                if "pattern" in node:
                    patterns.append(node["pattern"])
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for value in node:
                    walk(value)

        walk(schema)
        self.assertEqual(len(patterns), 2 + len(LOCKED_PATHS))
        full = self.reference["revision"]
        for pattern in patterns:
            self.assertTrue(re.search(pattern, full))
            for value in ("x" + full, full + "0", full[:39], full.upper()):
                self.assertIsNone(re.search(pattern, value), (pattern, value))

    def test_invalid_locks_are_rejected(self):
        ref = self.reference
        cases = {
            "missing field": {k: v for k, v in ref.items() if k != "tree"},
            "extra field": dict(ref, release="v1.0.0"),
            "abbreviated revision": dict(ref, revision=ref["revision"][:12]),
            "uppercase tree": dict(ref, tree=ref["tree"].upper()),
            "unsupported version": dict(ref, versions=dict(ref["versions"], mocks="2.0.0")),
            "unsupported lock version": dict(ref, lockVersion="1.1.0"),
            "missing blob path": dict(ref, blobs={k: v for k, v in ref["blobs"].items() if k != LOCKED_PATHS[0]}),
            "extra blob path": dict(ref, blobs=dict(ref["blobs"], **{"README.md": "0" * 40})),
            "wrong guide": dict(ref, guideId="git-study-guide"),
        }
        for name, lock in cases.items():
            with self.subTest(name=name):
                self.assertEqual(consume(str(self.repo), self.write_lock(lock)), "lock")
        raw = json.dumps(ref)
        for name, text in {"duplicate key": raw[:-1] + ', "tree": "' + ref["tree"] + '"}',
                           "not JSON": raw[:-1], "constant": raw.replace('"1.0.0"', "NaN", 1),
                           "oversized": raw + " " * MAX_LOCK_BYTES,
                           "deeply nested": "[" * 16000 + "]" * 16000}.items():
            with self.subTest(name=name):
                path = self.base / f"raw-{name.replace(' ', '-')}.json"
                path.write_text(text, encoding="utf-8")
                self.assertEqual(consume(str(self.repo), str(path)), "lock")
        self.assertEqual(consume(str(self.repo), str(self.base / "absent.json")), "lock")

    def test_object_identity_failures(self):
        ref = self.reference
        tree_as_commit = dict(ref, revision=ref["tree"])
        wrong_tree = dict(ref, tree=run(self.repo, "rev-parse", f"{ref['revision']}^^{{tree}}").decode().strip())
        missing = dict(ref, revision="f" * 40)
        for name, lock in {"tree as commit": tree_as_commit, "mixed tree": wrong_tree,
                           "missing commit": missing}.items():
            with self.subTest(name=name):
                self.assertEqual(consume(str(self.repo), self.write_lock(lock)), "objects")
        self.assertEqual(consume(str(self.base / "not-a-repository"), str(ROOT / REFERENCE_LOCK)), "objects")
        # Malformed commit headers written with --literally must give HOLD, not a traceback.
        for name, header in {"non-ASCII tree header": b"tree \xff" + b"0" * 39,
                             "short tree header": b"tree abc"}.items():
            with self.subTest(name=name):
                body = header + b"\nauthor F <f@example.com> 0 +0000\ncommitter F <f@example.com> 0 +0000\n\nbad\n"
                bad = run(self.repo, "hash-object", "-t", "commit", "-w", "--literally", "--stdin",
                          data=body).decode().strip()
                self.assertEqual(consume(str(self.repo), self.write_lock(dict(ref, revision=bad))), "objects")
        wrong_blob = dict(ref, blobs=dict(ref["blobs"], **{LOCKED_PATHS[0]: ref["blobs"][LOCKED_PATHS[1]]}))
        self.assertEqual(consume(str(self.repo), self.write_lock(wrong_blob)), "tree")

    def test_unsafe_trees_are_rejected(self):
        cases = {
            "symlink": [("docs/link.md", "120000", b"../README.md")],
            "executable": [("scripts/run.sh", "100755", b"echo\n")],
            "case collision": [("readme.md", "100644", b"# Copy\n")],
            "directory case collision": [("Docs/extra.md", "100644", b"# Extra\n")],
            "space in name": [("docs/notes draft.md", "100644", b"# Notes\n")],
            "non-ASCII name": [("docs/notas-ç.md".encode("utf-8").decode("latin-1"), "100644", b"# N\n")],
            "reserved Windows name": [("docs/CON.md", "100644", b"# N\n")],
            "oversized blob": [("docs/large.txt", "100644", b"x" * (MAX_BLOB_BYTES + 1))],
            "missing locked file": [("dataset/inventory/seed.sql", "100644", None)],
        }
        for name, changes in cases.items():
            with self.subTest(name=name):
                lock_path, _ = self.synthetic(*changes)
                self.assertEqual(consume(str(self.repo), lock_path), "tree")

    def test_content_failures_are_rejected(self):
        page = "interviews/mocks/junior/README.md"
        catalog = json.loads(self.blob("curriculum/mock-catalog.json"))
        catalog["records"][0]["scenario"]["en"] += " Changed."
        schema = json.loads(self.blob("schemas/mock-catalog.schema.json"))
        schema["title"] += " changed"
        manifest = json.loads(self.blob("curriculum/manifest.json"))
        manifest["schemaVersion"] = "0.3.0"
        cases = {
            "stale generated page": [(page, "100644", self.blob(page) + b"\nEdited.\n")],
            "catalog without regenerated pages": [("curriculum/mock-catalog.json", "100644",
                                                   json.dumps(catalog).encode("utf-8"))],
            "untrusted schema": [("schemas/mock-catalog.schema.json", "100644", json.dumps(schema).encode())],
            "version drift": [("curriculum/manifest.json", "100644", json.dumps(manifest).encode("utf-8"))],
            "broken local link": [("docs/extra.md", "100644", b"# Extra\n\n[Missing](missing.md)\n")],
            "invalid UTF-8": [("docs/extra.md", "100644", b"# Extra \xff\n")],
            "published page removed": [(page, "100644", None)],
            "deeply nested manifest": [("curriculum/manifest.json", "100644", b"[" * 100000 + b"]" * 100000)],
        }
        for name, changes in cases.items():
            with self.subTest(name=name):
                lock_path, _ = self.synthetic(*changes)
                self.assertEqual(consume(str(self.repo), lock_path), "content")

    def test_root_directory_links_are_valid(self):
        for target in (".", "./"):
            with self.subTest(target=target):
                lock_path, _ = self.synthetic(("extra.md", "100644", f"# Extra\n\n[Home]({target})\n".encode()))
                self.assertEqual(consume(str(self.repo), lock_path), "PASS")

    def test_rollback_keeps_the_approved_revision_until_a_candidate_passes(self):
        def select(current, candidate):
            return candidate if consume(str(self.repo), candidate) == "PASS" else current

        approved = str(ROOT / REFERENCE_LOCK)
        bad_path, _ = self.synthetic(("interviews/mocks/junior/README.md", "100644", b"# Replaced\n"))
        self.assertEqual(select(approved, bad_path), approved)
        good_path, good = self.synthetic(("docs/extra.txt", "100644", b"Additional fixture data.\n"))
        self.assertEqual(select(approved, good_path), good_path)
        self.assertNotEqual(good["revision"], self.reference["revision"])
        restored = select(good_path, approved)
        self.assertEqual(restored, approved)
        self.assertEqual(json.loads(Path(restored).read_text(encoding="utf-8")), self.reference)

    def test_consumer_does_not_write_to_the_repository(self):
        def state():
            return (run(self.repo, "count-objects", "-v"), run(self.repo, "for-each-ref"),
                    sorted(p.relative_to(self.repo).as_posix() for p in self.repo.rglob("*")
                           if ".git" not in p.relative_to(self.repo).parts))
        before = state()
        self.assertEqual(consume(str(self.repo), str(ROOT / REFERENCE_LOCK)), "PASS")
        self.assertEqual(state(), before)
        self.assertEqual(before[2], [])

    def test_command_line_contract(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(["--repository", str(self.repo), "--lock", str(ROOT / REFERENCE_LOCK)]), 0)
        self.assertEqual(out.getvalue(), "Learning Hub consumer: PASS\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(["--repository", str(self.repo), "--lock", str(self.base / "none.json")]), 1)
        self.assertEqual(out.getvalue(), "Learning Hub consumer: HOLD (lock)\n")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(["--lock"]), 2)


if __name__ == "__main__":
    unittest.main()
