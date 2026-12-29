"""Offline checks for GitHub's architecture previews and their local vector assets."""
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SVG = "{http://www.w3.org/2000/svg}"
XLINK = "{http://www.w3.org/1999/xlink}href"


class ArchitectureTests(unittest.TestCase):
    def test_bilingual_overviews(self):
        for lang, suffix in (("en", ""), ("es", ".es")):
            with self.subTest(lang=lang):
                image = f"assets/architecture-{lang}.svg"
                readme = (ROOT / f"README{suffix}.md").read_text(encoding="utf-8")
                self.assertIn(f"]({image})", readme)
                root = ET.parse(ROOT / image).getroot()
                self.assertEqual(root.get("{http://www.w3.org/XML/1998/namespace}lang"), lang)
                services = {part.get("data-service") for part in root.iter()}
                self.assertTrue({"alb", "fg", "ecs", "ecr"}.issubset(services))

    def test_standalone_diagrams(self):
        diagrams = list((ROOT / "architecture/diagrams").glob("*.svg"))
        self.assertGreaterEqual(len(diagrams), 12)
        for path in diagrams + list((ROOT / "assets").glob("architecture-*.svg")):
            with self.subTest(file=path.name):
                root = ET.parse(path).getroot()
                self.assertEqual(root.tag, SVG + "svg")
                self.assertTrue(root.findtext(SVG + "title"))
                self.assertTrue(root.findtext(SVG + "desc"))
                ids = [e.get("id") for e in root.iter() if "id" in e.attrib]
                self.assertEqual(len(set(ids)), len(ids))
                for element in root.iter():
                    self.assertNotIn(element.tag, (SVG + "script", SVG + "foreignObject"))
                    for key in ("href", XLINK):
                        if key in element.attrib:
                            ref = element.attrib[key]
                            self.assertTrue(ref.startswith("#"), ref)
                            self.assertIn(ref[1:], ids)
                    marker = element.get("marker-end")
                    if marker:
                        self.assertIn(marker, {f"url(#{name})" for name in ids})
