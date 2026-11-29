"""Validate the new UI/UX skill's portable references and visual acceptance contract."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/oak-ui-ux"


class UiUxSkillTests(unittest.TestCase):
    def test_references_are_bundled_and_reachable(self):
        content = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        refs = set(re.findall(r"`(references/[^\s`]+\.md)`", content))
        self.assertEqual(refs, {
            "references/design-system.md",
            "references/mobile-interactions.md",
            "references/visual-validation.md",
        })
        for ref in refs:
            self.assertTrue((SKILL / ref).is_file(), ref)

    def test_rendered_validation_and_interaction_boundaries(self):
        workflow = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        validation = (SKILL / "references/visual-validation.md").read_text(encoding="utf-8")
        interactions = (SKILL / "references/mobile-interactions.md").read_text(encoding="utf-8")
        self.assertIn("Never substitute a green build for visual inspection", workflow)
        self.assertIn("viewport emulation is not physical-device verification", validation)
        self.assertIn("Do not invent evidence", validation)
        self.assertIn("reset pagination on query changes", interactions)
        self.assertIn("Never falsely claim a save or sync succeeded", interactions)


if __name__ == "__main__":
    unittest.main()
