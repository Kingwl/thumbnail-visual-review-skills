#!/usr/bin/env python3
"""Repository-level checks for the installable skill shape."""

from __future__ import annotations

import re
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "thumbnail-visual-review"


class SkillStructureTests(unittest.TestCase):
    def test_installable_skill_contains_expected_files(self) -> None:
        self.assertTrue((SKILL_DIR / "SKILL.md").is_file())
        self.assertTrue((SKILL_DIR / "agents" / "openai.yaml").is_file())
        self.assertTrue((SKILL_DIR / "scripts" / "thumbnail_contact_sheet.py").is_file())
        self.assertTrue((SKILL_DIR / "requirements.txt").is_file())

    def test_skill_frontmatter_is_minimal(self) -> None:
        skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"^---\n(?P<body>.*?)\n---\n", skill_md, flags=re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md must start with YAML frontmatter.")

        fields = [
            line.split(":", 1)[0]
            for line in match.group("body").splitlines()
            if line and not line.startswith(" ")
        ]
        self.assertEqual(fields, ["name", "description"])
        self.assertIn("thumbnail-visual-review", match.group("body"))
        self.assertIn("4x4/2x2", match.group("body"))

    def test_skill_folder_does_not_bundle_repo_only_files(self) -> None:
        blocked_names = {"README.md", "INSTALLATION_GUIDE.md", "QUICK_REFERENCE.md", "CHANGELOG.md"}
        files = {path.name for path in SKILL_DIR.rglob("*") if path.is_file()}
        self.assertFalse(blocked_names & files)
        self.assertFalse(list(SKILL_DIR.rglob("test_*.py")))

    def test_agent_metadata_matches_skill_name(self) -> None:
        openai_yaml = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn('display_name: "Thumbnail Visual Review"', openai_yaml)
        self.assertIn("thumbnail", openai_yaml.lower())
        self.assertIn("$thumbnail-visual-review", openai_yaml)


if __name__ == "__main__":
    unittest.main(verbosity=2)
