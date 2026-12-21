import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "skills/humanize-skill-builder/scripts"))
from build import build, render


class BuilderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.parent = Path(self.temp.name)
        self.source = REPO / "examples/fictional.json"
        self.data = json.loads(self.source.read_text(encoding="utf-8"))

    def test_independent_guides(self):
        dest = build(self.source, self.parent)
        index = (dest / "SKILL.md").read_text(encoding="utf-8")
        for profile in self.data["profiles"]:
            ref = "references/" + profile["id"] + ".md"
            self.assertIn("(" + ref + ")", index)
            guide = (dest / ref).read_text(encoding="utf-8")
            for other in self.data["profiles"]:
                self.assertEqual(other["example"] in guide, other is profile)
                self.assertNotIn(other["example"], index)
        self.assertEqual(len(list(dest.rglob("*.md"))), 4)

    def test_preserve_existing_work(self):
        dest = build(self.source, self.parent)
        index = dest / "SKILL.md"
        index.write_text("original", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            build(self.source, self.parent)
        self.assertEqual(index.read_text(encoding="utf-8"), "original")

    def test_reject_unsafe_paths(self):
        for key in ("../out", "a/b", "nul", "two--parts", "", "a"*65):
            with self.subTest(key=key), self.assertRaises(ValueError):
                render(self.data, key)
        self.data["profiles"][0]["id"] = "../outside"
        with self.assertRaises(ValueError):
            render(self.data, "demo")

    def test_no_raw_fields_or_duplicate_ids(self):
        first = self.data["profiles"][0]
        for patch in ({"raw": "private"}, {"id": "en-casual"}, {"habits": []},
                      {"example": "bad\\n# heading".replace("\\n", chr(10))}):
            item = {"profiles": [{**first, **patch}, self.data["profiles"][1]]}
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                render(item, "demo")

    def test_unicode(self):
        self.data["profiles"][0]["example"] = "三天后，土还是湿的。"
        profile = self.parent / "example.json"
        profile.write_text(json.dumps(self.data), encoding="utf-8-sig")
        result = build(profile, self.parent, "demo")
        self.assertIn("土还是湿的", (result / "references/en-research.md").read_text(encoding="utf-8"))

    def test_no_public_output(self):
        with self.assertRaises(ValueError):
            build(self.source, REPO / "output", "demo")

    def test_prompt_is_self_contained(self):
        dest = build(self.source, self.parent, output_format="prompt")
        self.assertEqual([p.name for p in dest.iterdir()], ["EDITOR.md"])
        prompt = (dest / "EDITOR.md").read_text(encoding="utf-8")
        self.assertNotIn("references/", prompt)
        self.assertNotIn("Codex", prompt)
        for p in self.data["profiles"]:
            for field in [p["scope"], p["basis"], p["example"], *p["habits"], *p["avoid"]]:
                self.assertIn(field, prompt)
        self.assertEqual(prompt, render(self.data, "demo")["EDITOR.md"])

    def test_skill_only(self):
        files = render(self.data, "demo", "skill")
        self.assertIn("SKILL.md", files)
        self.assertNotIn("EDITOR.md", files)
        self.assertEqual(len(files), 3)

    def test_unknown_format(self):
        with self.assertRaises(ValueError):
            build(self.source, self.parent, output_format="invalid")
        self.assertFalse((self.parent / "my-humanize").exists())
