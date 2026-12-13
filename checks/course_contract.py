#!/usr/bin/env python3
"""Offline file-only checks: no Terraform invocation, state, credentials or sockets."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CourseContract(unittest.TestCase):
    def test_all_lessons_have_route_and_valid_links(self):
        lessons = sorted(ROOT.glob("modules/[0-9][0-9]/lessons/*/README.md"))
        self.assertEqual(len(lessons), 48)
        for lesson in lessons:
            text = lesson.read_text()
            with self.subTest(path=str(lesson.relative_to(ROOT))):
                for section in ("## Learning objective", "## Next lesson", "## Prerequisite and evidence boundary"):
                    self.assertIn(section, text)
                for target in re.findall(r"\]\(([^\s)]+)\)", text):
                    if not target.startswith(("http:", "https:", "#")):
                        self.assertTrue((lesson.parent / target.split("#")[0]).exists(), target)

    def test_roots_share_implementation_not_identity(self):
        keys = []
        for environment, octet in (("dev", 42), ("staging", 43)):
            root = ROOT / "envs" / environment
            main = (root / "main.tf").read_text()
            self.assertRegex(main, r'source\s*=\s*"../../modules/app_environment"')
            self.assertRegex(main, rf'environment\s*=\s*"{environment}"')
            self.assertIn(f'10.{octet}.0.0/16', main)
            self.assertRegex(main, r'lab_note\s*=\s*var.lab_note')
            backend = (root / "backend.tf").read_text()
            key, = re.findall(r'key\s*=\s*"([^"]+)"', backend)
            self.assertEqual(key, f"envs/{environment}/terraform.tfstate")
            self.assertRegex(backend, r'use_lockfile\s*=\s*true')
            keys.append(key)
            self.assertEqual((root / ".terraform.lock.hcl").read_bytes(),
                             (ROOT / "bootstrap/.terraform.lock.hcl").read_bytes())
        self.assertNotEqual(*keys)

    def test_download_contract_and_boundaries(self):
        resources = list(ROOT.glob("modules/05/lessons/*/resources/*"))
        self.assertEqual(len(resources), 8)
        text = "\n".join(path.read_text() for path in resources)
        for token in ("modules/app_environment", "envs/dev/terraform.tfstate",
                      "envs/staging/terraform.tfstate", "10.42.1.0/24", "10.43.1.0/24",
                      "LabNote", "dev-trial", "not evidence of state migration"):
            self.assertIn(token, text)
        self.assertNotIn('source = "../../modules/application"', text)
        self.assertNotIn("terraform apply", text)
        self.assertNotIn("lab/dev/terraform.tfstate", text)
        route = (ROOT / "docs/learner-route.md").read_text()
        for lesson in range(1, 49):
            self.assertRegex(route, rf"(?m)^### {lesson}\. ")


if __name__ == "__main__":
    unittest.main(verbosity=2)
