"""Check the portable skill, host discovery paths and package metadata."""

import json
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/zerg"


def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PackageTests(unittest.TestCase):
    def test_skill(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        prefix, header, body = entry.split("---", 2)
        self.assertEqual(prefix, "")
        meta = yaml.safe_load(header)
        self.assertEqual(meta["name"], SKILL.name)
        self.assertTrue(0 < len(meta["description"].strip()) <= 1024)
        self.assertTrue(body.strip())
        ui = yaml.safe_load((SKILL / "agents/openai.yaml").read_text())["interface"]
        self.assertIn("$" + meta["name"], ui["default_prompt"])
        self.assertTrue(25 <= len(ui["short_description"]) <= 64)

    def test_discovery(self):
        for host in (".agents", ".claude"):
            with self.subTest(host=host):
                self.assertTrue((ROOT / host / "skills/zerg").samefile(SKILL))

    def test_catalogs(self):
        portable = load_json("plugin.json")
        claude = load_json(".claude-plugin/plugin.json")
        for key in ("name", "version", "author"):
            self.assertEqual(portable[key], claude[key])
        for directory in (".agents/plugins", ".claude-plugin"):
            with self.subTest(directory=directory):
                catalog = load_json(directory + "/marketplace.json")
                self.assertEqual(catalog["name"], "xqc-zerg-skill")
                plugin, = catalog["plugins"]
                self.assertEqual(plugin["name"], portable["name"])
                source = plugin["source"]
                if directory == ".agents/plugins":
                    self.assertEqual(source["source"], "local")
                    source = source["path"]
                self.assertEqual((ROOT / source).resolve(), ROOT)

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
        for doc in (ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "evals/README.md"):
            for link in re.findall(r'(?:\]\(|(?:href|src)=")([^")]+)', doc.read_text()):
                if link.startswith(("https://", "#")):
                    continue
                with self.subTest(document=doc.name, link=link):
                    self.assertTrue((doc.parent / link.split("#")[0]).exists())


if __name__ == "__main__":
    unittest.main()
