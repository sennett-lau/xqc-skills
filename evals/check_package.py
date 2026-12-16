"""Check the portable skill, host discovery paths and package metadata."""

import json
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())


def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PackageTests(unittest.TestCase):
    def test_skills(self):
        for required in ("zerg", "hallucinate"):
            self.assertIn(ROOT / "skills" / required, SKILLS)
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                entry = (skill / "SKILL.md").read_text(encoding="utf-8")
                prefix, header, body = entry.split("---", 2)
                self.assertEqual(prefix, "")
                meta = yaml.safe_load(header)
                self.assertEqual(meta["name"], skill.name)
                self.assertTrue(0 < len(meta["description"].strip()) <= 1024)
                self.assertTrue(body.strip())
                ui = yaml.safe_load((skill / "agents/openai.yaml").read_text())["interface"]
                self.assertIn("$" + meta["name"], ui["default_prompt"])
                self.assertTrue(25 <= len(ui["short_description"]) <= 64)

    def test_discovery(self):
        for host in (".agents", ".claude"):
            for skill in SKILLS:
                with self.subTest(host=host, skill=skill.name):
                    self.assertTrue((ROOT / host / "skills" / skill.name).samefile(skill))

    def test_catalogs(self):
        portable = load_json("plugin.json")
        claude = load_json(".claude-plugin/plugin.json")
        self.assertEqual(portable["name"], "xqc")
        for key in ("name", "version", "author", "description"):
            self.assertEqual(portable[key], claude[key])
        for directory in (".agents/plugins", ".claude-plugin"):
            with self.subTest(directory=directory):
                catalog = load_json(directory + "/marketplace.json")
                self.assertEqual(catalog["name"], "xqc-skills")
                plugin, = catalog["plugins"]
                self.assertEqual(plugin["name"], portable["name"])
                source = plugin["source"]
                if directory == ".agents/plugins":
                    self.assertEqual(source["source"], "local")
                    source = source["path"]
                else:
                    self.assertEqual(plugin["description"], portable["description"])
                self.assertEqual((ROOT / source).resolve(), ROOT)

    def test_plugin_keywords(self):
        manifest = load_json(".claude-plugin/plugin.json")
        keywords = manifest["keywords"]
        self.assertIsInstance(keywords, list)
        self.assertEqual(len(keywords), len(set(keywords)))
        self.assertIn(manifest["name"], keywords)
        for skill in SKILLS:
            self.assertIn(skill.name, keywords)

    def test_issue_templates(self):
        templates = list((ROOT / ".github/ISSUE_TEMPLATE").glob("*.md"))
        self.assertTrue(templates)
        for template in templates:
            with self.subTest(template=template.name):
                prefix, header, body = template.read_text().split("---", 2)
                self.assertEqual(prefix, "")
                meta = yaml.safe_load(header)
                for key in ("name", "about"):
                    self.assertTrue(meta[key].strip())
                self.assertTrue(body.strip())

    def test_local_links(self):
        docs = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "evals/README.md"]
        docs.extend(skill / "SKILL.md" for skill in SKILLS)
        for doc in docs:
            for link in re.findall(r'(?:\]\(|(?:href|src)=")([^")]+)', doc.read_text()):
                if link.startswith(("https://", "#")):
                    continue
                with self.subTest(document=doc.name, link=link):
                    self.assertTrue((doc.parent / link.split("#")[0]).exists())


if __name__ == "__main__":
    unittest.main()
