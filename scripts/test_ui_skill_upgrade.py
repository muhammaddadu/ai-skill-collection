"""Exercise the previous installer's links and a rerun in an isolated home."""
from pathlib import Path
import os
import re
import subprocess
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]


class UIUpgradeTest(unittest.TestCase):
    def test_only_owned_retired_links_are_removed(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            migrations = dict(line.split() for line in (REPO / "retired/ui-skills.tsv")
                              .read_text().splitlines() if line and not line.startswith("#"))
            roots = [home / client / "skills" for client in (".claude", ".codex")]
            for root in roots:
                root.mkdir(parents=True)
                for name in migrations:
                    (root / name).symlink_to(REPO / "3-delivery" / name)

            # A user may now own a directory or a link under the same old name.
            external = home / "other-checkout"
            external.mkdir()
            custom_link = roots[0] / "minimalist-ui"
            custom_link.unlink()
            custom_link.symlink_to(external)
            custom_dir = roots[1] / "gpt-taste"
            custom_dir.unlink()
            custom_dir.mkdir()
            (custom_dir / "personal.md").write_text("keep")

            for _ in range(2):
                subprocess.run([REPO / "install.sh", "--skip-global-instructions"],
                               env={**os.environ, "HOME": str(home)}, check=True,
                               stdout=subprocess.DEVNULL)
                for root in roots:
                    for name, replacement in migrations.items():
                        old = root / name
                        if old not in (custom_link, custom_dir):
                            self.assertFalse(os.path.lexists(old), old)
                        current = root / replacement
                        self.assertTrue(current.is_symlink())
                        self.assertTrue((current / "SKILL.md").samefile(
                            REPO / "3-delivery" / replacement / "SKILL.md"))
                    # Both hosts must reach the same five specialist procedures
                    # through the flat installation, including cross-skill links.
                    product_refs = root / "cleanui" / "references"
                    for name in ("cleanui", "design-taste-frontend"):
                        host = root / name
                        entry = (host / "SKILL.md").read_text()
                        targets = re.findall(r"\]\(([^)]+)\)", entry)
                        for procedure in ("mockups", "reference-to-code", "catalog",
                                          "document-system", "accessibility-audit"):
                            found = [host / t for t in targets if t.endswith("/" + procedure + ".md")]
                            self.assertEqual(len(found), 1, (name, procedure))
                            self.assertTrue(found[0].samefile(product_refs / (procedure + ".md")))
                self.assertEqual(custom_link.readlink(), external)
                self.assertEqual((custom_dir / "personal.md").read_text(), "keep")


if __name__ == "__main__":
    unittest.main()
