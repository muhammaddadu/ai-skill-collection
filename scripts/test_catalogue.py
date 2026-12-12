"""Discovery metadata, migration safety and representative local tool checks."""
from pathlib import Path
import json
import os
import subprocess
import re
import sys
import tempfile
import unittest

import yaml

from verify_install import REPO, entries, verify


class CatalogueTest(unittest.TestCase):
    def test_discovery(self):
        exceptions = {"ads": {"argument-hint"}, "humanizer": {"compatibility", "version"},
                      "gpt-image": {"compatibility"}}
        allowed = {"name", "description", "license", "metadata", "allowed-tools"}
        descriptions = {}
        for name in entries(REPO / "manifests/codex.txt"):
            with self.subTest(name=name):
                path, = REPO.glob(f"*/{name}/SKILL.md")
                header, body = path.read_text()[4:].split("\n---\n", 1)
                fields = yaml.safe_load(header)
                self.assertEqual(fields["name"], name)
                self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertFalse(set(fields) - allowed - exceptions.get(name, set()))
                desc = fields["description"]
                self.assertIsInstance(desc, str)
                self.assertTrue(desc.strip() and body.strip())
                self.assertNotRegex(desc, r"[<>\n]")
                self.assertLessEqual(len(desc), 350)
                self.assertNotIn(desc, descriptions)
                descriptions[desc] = name

    def test_upgrade_and_rerun(self):
        moves = [line.split() for line in entries(REPO / "retired/merged.tsv")]
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            roots = [home / client / "skills" for client in (".claude", ".codex")]
            for root in roots:
                root.mkdir(parents=True)
                for domain, old, _, _ in moves:
                    (root / old).symlink_to(REPO / domain / old)
            custom = roots[0] / "ads-meta"
            custom.unlink()
            custom.symlink_to(home / "different-checkout")
            real = roots[1] / "positioning-workshop"
            real.unlink()
            real.mkdir()
            (real / "keep").write_text("personal")
            for _ in range(2):
                subprocess.run([REPO / "install.sh", "--skip-global-instructions"],
                               env={**os.environ, "HOME": tmp}, check=True, capture_output=True)
                self.assertEqual(verify(home), [])
                self.assertEqual(custom.readlink(), home / "different-checkout")
                self.assertEqual((real / "keep").read_text(), "personal")
                for root in roots:
                    for domain, old, owner, ref in moves:
                        if (root / old) not in (custom, real):
                            self.assertFalse(os.path.lexists(root / old))
                        target = root / owner / "references" / ref
                        self.assertTrue(target.samefile(REPO / domain / owner / "references" / ref))
                        self.assertIn(f"](references/{ref})", (root / owner / "SKILL.md").read_text())
                    ads = (root / "ads/SKILL.md").read_text()
                    for command in ("audit google meta youtube linkedin tiktok microsoft apple "
                                    "amazon attribution tracking creative landing budget plan "
                                    "competitor math test report dna create generate photoshoot").split():
                        self.assertIn(f"`/ads {command}`", ads)

    def test_writing_and_ux_routes(self):
        humanizer = REPO / "utilities/humanizer"
        skill = (humanizer / "SKILL.md").read_text()
        readme = (humanizer / "README.md").read_text()
        rows = re.findall(r"^\| \d+ \|.*$", skill, re.M)
        self.assertEqual(len(rows), 30)
        self.assertEqual(rows, re.findall(r"^\| \d+ \|.*$", readme, re.M))
        self.assertIn("Default to British English", skill)
        self.assertIn("US English", skill)
        for name in ("cleanui", "design-taste-frontend"):
            entry = (REPO / "3-delivery" / name / "SKILL.md").read_text()
            self.assertIn("attention-and-specificity.md", entry)
            self.assertIn("British English", entry)
            self.assertIn("ADHD-friendly", entry)

    def test_catalogue_search_modes(self):
        command = [sys.executable, REPO / "3-delivery/cleanui/scripts/search.py", "navigation"]
        def run_search(*args):
            return subprocess.run([*command, *args], capture_output=True, text=True, check=True)
        for option in (("--domain", "native"), ("--stack", "swiftui")):
            data = json.loads(run_search(*option, "--json", "-n", "1").stdout)
            self.assertEqual(len(data["results"]), 1)
            self.assertTrue(run_search(*option, "--full").stdout)
        self.assertNotIn("ignored", run_search("--design-system").stderr)
        warnings = run_search("--design-system", "-n", "2", "--full").stderr
        self.assertIn("--max-results is ignored", warnings)
        self.assertIn("--full is ignored", warnings)
