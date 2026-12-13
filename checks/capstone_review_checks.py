#!/usr/bin/env python3
"""Paper-review decisions and tracked-file checks only. No external operations."""
import copy
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def release_gate(approved, actual_target, health, normal_plan_exit):
    # A card match is NOT permission to execute anything.
    if actual_target != approved:
        return "stop: review/target/artifact mismatch"
    if health != {"http": 200, "status": "ok", "environment": "dev", "version": approved["version"]}:
        return "stop: health contract mismatch"
    if normal_plan_exit != 0:
        return "stop: normal no-change not established"
    return "paper criteria matched; live release unverified"


def deletion_gate(entries, expected):
    if not entries or len({e["address"] for e in entries}) != len(entries):
        return "stop: missing or duplicate entries"
    for entry in entries:
        if entry["owner"] != "envs/dev" or expected.get(entry["address"]) != entry["id"]:
            return "stop: ownership or ID mismatch"
    if set(e["address"] for e in entries) != set(expected):
        return "stop: incomplete inventory comparison"
    return "paper scope matched; execution not authorized"


def closeout_gate(card):
    if not card["inventory_scope_known"]:
        return "stop: inventory unknown"
    if card["dev_managed_addresses"] or card["dev_unresolved_ids"]:
        return "stop: dev reconciliation open"
    if card["staging_http"] != 200:
        return "stop: staging health unresolved"
    return "paper next-review prerequisites only; retirement unverified"


class CapstoneReviewChecks(unittest.TestCase):
    def setUp(self):
        self.cards = json.loads((ROOT / "checks/fixtures/capstone-cards.json").read_text())
        self.assertEqual(self.cards["kind"], "synthetic-paper-cards-only")

    def test_release_digests_and_actual_reference_wiring(self):
        module = ROOT / "modules/app_environment"
        manifest = json.loads((module / "releases/manifest.json").read_text())
        for release in (self.cards["approved"], self.cards["prior_release"]):
            row = manifest[release["version"]]
            digest = hashlib.sha256((module / "releases" / row["file"]).read_bytes()).hexdigest()
            self.assertEqual(digest, row["sha256"])
            self.assertEqual(digest, release["sha256"])
        runtime = (module / "runtime.tf").read_text()
        self.assertIn("filesha256(local.release_path) == local.release.sha256", runtime)
        self.assertRegex(runtime, r'user_data_replace_on_change\s*=\s*true')
        self.assertIn('LabNote = var.lab_note', runtime)
        self.assertNotIn('extra_tags', (module / "network.tf").read_text())
        keys = []
        for env in ("dev", "staging"):
            root = ROOT / "envs" / env
            key, = re.findall(r'key\s*=\s*"([^"]+)"', (root / "backend.tf").read_text())
            self.assertEqual(key, f"envs/{env}/terraform.tfstate")
            keys.append(key)
            self.assertTrue((root / ".terraform.lock.hcl").is_file())
            self.assertIn('output "health_url"', (root / "main.tf").read_text())
        self.assertNotEqual(*keys)
        self.assertTrue((ROOT / "bootstrap/.terraform.lock.hcl").is_file())

    def test_target_health_and_exit_code_stop_cases(self):
        approved = self.cards["approved"]
        healthy = {"http": 200, "status": "ok", "environment": "dev", "version": approved["version"]}
        self.assertEqual(release_gate(approved, approved, healthy, 0), "paper criteria matched; live release unverified")
        for field in approved:
            target = dict(approved)
            target[field] = "DIFFERENT SCENARIO VALUE"
            self.assertTrue(release_gate(approved, target, healthy, 0).startswith("stop:"), field)
        self.assertIn("health", release_gate(approved, approved, self.cards["wrong_version_health"], 0))
        for field, wrong in (("environment", "staging"), ("http", 503), ("status", "failed")):
            health = dict(healthy)
            health[field] = wrong
            self.assertIn("health", release_gate(approved, approved, health, 0))
        for code in (1, 2, None):
            self.assertIn("no-change", release_gate(approved, approved, healthy, code))

    def test_deletion_scope_and_partial_review_blockers(self):
        entries = self.cards["proposed_dev_deletions"]
        expected = {entries[0]["address"]: entries[0]["id"]}
        self.assertIn("ownership", deletion_gate(entries, expected))
        self.assertIn("not authorized", deletion_gate(entries[:1], expected))
        wrong = copy.deepcopy(entries[:1])
        wrong[0]["id"] = "fixture-other"
        self.assertIn("mismatch", deletion_gate(wrong, expected))
        self.assertTrue(deletion_gate(entries[:1] * 2, expected).startswith("stop:"))
        expected["module.app_environment.aws_vpc.lab"] = "fixture-vpc"
        self.assertIn("incomplete", deletion_gate(entries[:1], expected))

    def test_empty_address_list_does_not_close_inventory(self):
        before = copy.deepcopy(self.cards)
        card = copy.deepcopy(self.cards["closeout"])
        self.assertEqual(closeout_gate(card), "stop: dev reconciliation open")
        card["dev_unresolved_ids"] = []
        self.assertEqual(closeout_gate(card), "stop: staging health unresolved")
        card["inventory_scope_known"] = False
        self.assertEqual(closeout_gate(card), "stop: inventory unknown")
        self.assertEqual(self.cards, before)

    def test_lesson_route_links_and_explicit_live_gaps(self):
        for lesson in range(43, 49):
            page, = ROOT.glob(f"modules/08/lessons/{lesson}-*/README.md")
            self.assertIn("## Clean-checkout exercise", page.read_text())
        paths = list(ROOT.glob("modules/08/lessons/*/README.md")) + [ROOT / "docs/capstone-release.md", ROOT / "docs/capstone-cleanup.md"]
        supplement, = ROOT.glob("modules/08/lessons/48-*/resources/05-*")
        paths.append(supplement)
        for path in paths:
            for target in re.findall(r'\]\(([^\s)]+)\)', path.read_text()):
                if not target.startswith(("http:", "https:", "#")):
                    self.assertTrue((path.parent / target).is_file(), (path, target))
        text = supplement.read_text()
        for token in ("not exercised", "25", "20", "15", "70/100", "Exposed credentials/state", "shared environment state", "missing cleanup evidence"):
            self.assertIn(token, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
