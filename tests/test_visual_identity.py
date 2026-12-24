"""Checks for the visual identity V1 assets in docs/assets/learning-hub."""
import hashlib
import json
import re
import struct
import unittest
import xml.etree.ElementTree as ET

from scripts.validate import ROOT

ASSETS = ROOT / "docs" / "assets" / "learning-hub"
SVG_NS = "{http://www.w3.org/2000/svg}"
ORIGINAL = {
    "logo": (1000, 300),
    "logo-mark": (384, 384),
    "logo-mark-light": (384, 384),
    "logo-mark-mono-dark": (384, 384),
    "logo-mark-mono-light": (384, 384),
    "banner": (1280, 400),
    "repository-preview": (1280, 640),
    "study-guide-card": (640, 400),
    "study-sql-en": (207, 34),
    "study-sql-pt-br": (207, 34),
    "study-sql-es": (207, 34),
}
# Copied byte for byte: study badges from the v1.0.0 releases of the Git, Terminal & CLI,
# HTTP & API, FastAPI and Software Testing guides, hub badges from Learning Hub v1.0.0.
SHARED = {
    "badge-en.svg": "599a193d306bafd974449ab7caff0dd4f80db8783d689a7c43d565229aa8370e",
    "badge-pt-br.svg": "18b701fc98c5590e22c219d9c2bd903b33efe40fe4aa79ee7391c6702d48f94a",
    "badge-es.svg": "9ee66b7848848e207f36589a0e0e72a18693d4e1244c6ce57dc470777cec019a",
    "study-git-en.svg": "400f0e5be8d80f890811edd5805cc352461e5b1f4150b684d3866fc67dc1f414",
    "study-git-pt-br.svg": "790bdfec450f31c7ace8e091758d6811be5e8e26095a65ee988f8b1c16082541",
    "study-git-es.svg": "59482a5e493044537b1a6523b1965bff748d8da2f834cdaa65d53299c5f72f66",
    "study-python-en.svg": "665258f974609fd88abb0000119ab29eb747fc2174a9b01013c73c6fc5589653",
    "study-python-pt-br.svg": "137aeeedaea83de038f4ba4c304bd9035edee9aa37410c4b4de828d4e3d74c6a",
    "study-python-es.svg": "262931c97954a0b5a98e22a2125b967bcca5e62630e9c087526bfae96a59e133",
    "study-terminal-en.svg": "28c198e7ce2c283f40f2ef87b7677b682eec1784c24b4d4f47f96ac7e45f398f",
    "study-terminal-pt-br.svg": "0aa194d25c8c4dcced08ac7e83bd3c28f05d3487d8fb2a8416360fa34943f99e",
    "study-terminal-es.svg": "ccc8eaa50c8f9e3a732401ce7f3c6bccd02e55d8e830eb45cbcc7360e719f7f0",
    "study-http-api-en.svg": "977ead265e5f53e797a7daa3013430f2454448a17b91cf9ddc563e65bd355108",
    "study-http-api-pt-br.svg": "e4ec028386fec2b959008e8295cb09415e9129236bc57fb28501e74c8551ab15",
    "study-http-api-es.svg": "4260430d40b3747b1af0888fb0a01fc18f1be4436322ec7dcfe8cad86baf8399",
    "study-fastapi-en.svg": "383afbf246e31bc8cef6d8862382e4de898a76a6e1433d9093b666ebff287291",
    "study-fastapi-pt-br.svg": "a531fa9693aa26d42df56f090896e3a947a8ad9fa15e3d3671327dc0179bbd81",
    "study-fastapi-es.svg": "2d5b9d0ea9d3b6b3cb48471d246819e5697d6657061270cd5fb5a83837f65b01",
    "study-software-testing-en.svg": "f116f10372c7e69712f3b23e3f3809a648d6dc6b35e91621c30f0338208a8553",
    "study-software-testing-pt-br.svg": "6e17dc5699ed04cf1aa48581a21770ee69fe8b435f54897bac2263fa9b8031d3",
    "study-software-testing-es.svg": "56f8d7b6ee04a68811f83ec6354f7057207d5824e7ccf3bc7b6fa5a88ecc0e36",
}
README = {"README.md", "README.pt-BR.md", "README.es.md"}
AMBER, CYAN = "#F5B416", "#00D0C9"


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("not a PNG")
    return struct.unpack(">II", data[16:24])


def svg_errors(name, text, outlined=True):
    """Return problems that make an SVG unsafe, or font-dependent when outlined is required."""
    errors = []
    root = ET.fromstring(text)
    if root.tag != SVG_NS + "svg":
        return [name + ": root is not svg"]
    width, height = root.get("width"), root.get("height")
    if root.get("viewBox") != "0 0 %s %s" % (width, height):
        errors.append(name + ": viewBox does not match size")
    title = root.find(SVG_NS + "title")
    if title is None or not (title.text or "").strip() or root.get("aria-labelledby") != title.get("id"):
        errors.append(name + ": missing accessible title")
    for element in root.iter():
        tag = element.tag.replace(SVG_NS, "")
        if tag in {"image", "script", "foreignObject", "style", "use", "a"}:
            errors.append(name + ": forbidden element " + tag)
        if outlined and tag in {"text", "tspan"}:
            errors.append(name + ": text is not outlined")
        for key, value in element.attrib.items():
            if "href" in key or key.startswith("on") or "url(" in value:
                errors.append(name + ": external or active attribute " + key)
    if re.search(r"https?://(?!www\.w3\.org/2000/svg)", text):
        errors.append(name + ": external URL")
    return errors


class VisualIdentityTests(unittest.TestCase):
    def test_inventory_is_exact(self):
        expected = README | set(SHARED)
        for stem in ORIGINAL:
            expected |= {stem + ".svg", stem + ".png"}
        self.assertEqual(expected, {path.name for path in ASSETS.iterdir()})

    def test_original_svgs_are_outlined_and_sized(self):
        for stem, (width, height) in ORIGINAL.items():
            text = (ASSETS / (stem + ".svg")).read_text(encoding="utf-8")
            self.assertEqual([], svg_errors(stem, text))
            root = ET.fromstring(text)
            self.assertEqual((str(width), str(height)), (root.get("width"), root.get("height")), stem)

    def test_png_exports_match_svg_size(self):
        for stem, size in ORIGINAL.items():
            self.assertEqual(size, png_size((ASSETS / (stem + ".png")).read_bytes()), stem)

    def test_shared_badges_are_unchanged_copies(self):
        for name, digest in SHARED.items():
            data = (ASSETS / name).read_bytes()
            self.assertEqual(digest, hashlib.sha256(data).hexdigest(), name)
            self.assertEqual([], svg_errors(name, data.decode("utf-8"), outlined=False))

    def test_symbol_uses_approved_colors(self):
        mark = (ASSETS / "logo-mark.svg").read_text(encoding="utf-8")
        self.assertIn(AMBER, mark)
        self.assertIn(CYAN, mark)
        for stem in ("logo", "banner", "repository-preview", "study-guide-card", "study-sql-en"):
            self.assertIn(AMBER, (ASSETS / (stem + ".svg")).read_text(encoding="utf-8"), stem)

    def test_badge_labels_are_localized(self):
        labels = {"en": "Study SQL", "pt-br": "Estude SQL", "es": "Estudia SQL"}
        for locale, label in labels.items():
            root = ET.fromstring((ASSETS / ("study-sql-%s.svg" % locale)).read_text(encoding="utf-8"))
            self.assertEqual(label, root.find(SVG_NS + "title").text)
            self.assertIn(label, [g.get("aria-label") for g in root.iter(SVG_NS + "g")])

    def test_card_counts_match_catalogs(self):
        manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
        reference = json.loads((ROOT / "curriculum" / "reference-catalog.json").read_text(encoding="utf-8"))
        assessment = json.loads((ROOT / "curriculum" / "assessment-catalog.json").read_text(encoding="utf-8"))
        expected = {
            "Modules": len(manifest["modules"]),
            "Operations*": len(reference["records"]),
            "Projects": sum(manifest["inventory"]["projects"]),
            "Quizzes": sum(1 for record in assessment["records"] if record["kind"] == "quiz"),
        }
        root = ET.fromstring((ASSETS / "study-guide-card.svg").read_text(encoding="utf-8"))
        labels = [g.get("aria-label") for g in root.iter(SVG_NS + "g") if g.get("aria-label")]
        found = {labels[i + 1]: int(labels[i]) for i in range(len(labels) - 1) if labels[i].isdigit()}
        self.assertEqual(expected, found)
        title = root.find(SVG_NS + "title").text
        for label, count in expected.items():
            self.assertIn("%d %s" % (count, label.rstrip("*").lower()), title.replace("cataloged reference ", ""))

    def test_svg_checks_reject_unsafe_content(self):
        base = ('<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10" viewBox="0 0 10 10" '
                'role="img" aria-labelledby="title"><title id="title">t</title>%s</svg>')
        self.assertEqual([], svg_errors("ok", base % '<path d="M0 0H1"/>'))
        self.assertEqual([], svg_errors("shared", base % "<text>SQL</text>", outlined=False))
        for body in ('<text>SQL</text>', '<image href="x.png"/>', '<script>1</script>',
                     '<path d="M0 0" onclick="x"/>', '<path d="M0 0" fill="url(#g)"/>',
                     '<path d="M0 0"/><!-- https://example.com -->'):
            self.assertNotEqual([], svg_errors("bad", base % body), body)
        self.assertNotEqual([], svg_errors("bad", base.replace('viewBox="0 0 10 10"', 'viewBox="0 0 9 10"') % ""))
        self.assertNotEqual([], svg_errors("bad", base.replace('<title id="title">t</title>', "") % ""))


if __name__ == "__main__":
    unittest.main()
