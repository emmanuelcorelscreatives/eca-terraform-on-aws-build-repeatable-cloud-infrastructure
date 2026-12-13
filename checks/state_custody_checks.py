#!/usr/bin/env python3
"""File/card inspection only: no subprocess, Terraform, state, AWS, secrets or network."""
import copy
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def migration_gate(card):
    """Decide ONLY whether synthetic cards meet paper preconditions; never authorize action."""
    if card.get("migration_destination") != "confirmed-unused-in-scenario":
        return "stop: destination ownership unresolved"
    if not card.get("current", {}).get("bindings"):
        return "stop: source record missing"
    if card["current"]["bindings"] != card["expected_bindings"]:
        return "stop: inventory mismatch"
    return "paper prerequisites matched; live migration not exercised"


def recovery_gate(card, inventory_known=True):
    if not inventory_known:
        return "stop: inventory unknown"
    # Neither newer nor older wins automatically: bind each expected address to its ID.
    for address, remote_id in card["expected_bindings"].items():
        if remote_id not in card["inventory_card"]:
            return "stop: inventory discrepancy"
        if card["candidate"]["bindings"].get(address) != remote_id:
            return "stop: candidate loses or changes ownership"
    if card["candidate"]["bindings"] != card["expected_bindings"]:
        return "stop: candidate includes unexpected ownership"
    return "paper comparison matched; approval and live verification still required"


class StateCustodyChecks(unittest.TestCase):
    def setUp(self):
        self.card = json.loads((ROOT / "checks/fixtures/custody-cards.json").read_text())
        self.assertEqual(self.card["kind"], "synthetic-classroom-cards-not-terraform-state")

    def test_bootstrap_declarations_and_learner_links(self):
        source = (ROOT / "bootstrap/main.tf").read_text()
        for pattern in (r'prevent_destroy\s*=\s*true', r'force_destroy\s*=\s*false',
                        r'status\s*=\s*"Enabled"', r'sse_algorithm\s*=\s*"AES256"'):
            self.assertRegex(source, pattern)
        for flag in ("block_public_acls", "block_public_policy", "ignore_public_acls", "restrict_public_buckets"):
            self.assertRegex(source, flag + r'\s*=\s*true')
        for file in (ROOT / "bootstrap").glob("*.tf"):
            self.assertNotRegex(file.read_text(), r'backend\s+"')
        for n in range(20, 25):
            page, = ROOT.glob(f"modules/04/lessons/{n:02d}-*/README.md")
            self.assertIn("## Clean-checkout exercise", page.read_text())
            for target in re.findall(r'\]\(([^\s)]+)\)', page.read_text()):
                self.assertTrue((page.parent / target).is_file(), target)

    def test_backend_permission_matrix_is_key_specific(self):
        for environment in ("dev", "staging"):
            text = (ROOT / f"envs/{environment}/backend.tf").read_text()
            key, = re.findall(r'key\s*=\s*"([^"]+)"', text)
            self.assertEqual(key, f"envs/{environment}/terraform.tfstate")
            self.assertRegex(text, r'use_lockfile\s*=\s*true')
        self.assertEqual(self.card["lock_key"], self.card["state_key"] + ".tflock")
        # Inspect the original policy example as text, not an effective policy/attachment.
        policy_file, = ROOT.glob("modules/04/lessons/21-*/resources/02-*")
        policy_text = policy_file.read_text()
        policy = json.JSONDecoder().raw_decode(policy_text[policy_text.index("{"):])[0]
        statements = policy["Statement"]
        self.assertEqual(statements[0]["Action"], "s3:ListBucket")
        self.assertNotIn("/", statements[0]["Resource"].split(":::", 1)[1])
        state = statements[1]
        lock = statements[2]
        self.assertEqual(set(state["Action"]), {"s3:GetObject", "s3:PutObject"})
        self.assertEqual(set(lock["Action"]), {"s3:GetObject", "s3:PutObject", "s3:DeleteObject"})
        self.assertEqual(lock["Resource"], state["Resource"] + ".tflock")
        # Same mapping for the default-workspace reference, without emitting attachable IAM.
        matrix = {self.card["state_key"]: set(state["Action"]), self.card["lock_key"]: set(lock["Action"])}
        self.assertNotIn("s3:DeleteObject", matrix[self.card["state_key"]])
        self.assertIn("s3:DeleteObject", matrix[self.card["lock_key"]])

    def test_migration_stop_cases_and_collaboration_cards(self):
        self.assertTrue(migration_gate(self.card).startswith("paper prerequisites"))
        for change in ("occupied", "missing-source", "wrong-binding"):
            card = copy.deepcopy(self.card)
            if change == "occupied":
                card["migration_destination"] = "unknown-existing-object"
            elif change == "missing-source":
                card["current"]["bindings"] = {}
            else:
                card["current"]["bindings"]["module.app_environment.aws_instance.app"] = "fixture-other"
            self.assertTrue(migration_gate(card).startswith("stop:"), change)
        outcomes = [c["outcome"] for c in self.card["collaboration_cards"]]
        self.assertEqual(outcomes, ["holds-lock-in-scenario", "blocked-in-scenario", "release-reported-in-scenario", "eligible-to-retry-in-scenario"])
        # Tuple equality is necessary for a scenario comparison, not a lock implementation.
        a = (self.card["bucket_label"], self.card["state_key"], self.card["workspace"], self.card["backend_region_label"])
        b = list(a)
        self.assertEqual(a, tuple(b))
        for index, wrong in ((1, "envs/staging/terraform.tfstate"), (2, "other-workspace")):
            b = list(a)
            b[index] = wrong
            self.assertNotEqual(a, tuple(b))

    def test_recovery_does_not_convert_unknown_or_old_to_safe(self):
        before = copy.deepcopy(self.card)
        self.assertEqual(recovery_gate(self.card), "stop: candidate loses or changes ownership")
        self.assertEqual(recovery_gate(self.card, inventory_known=False), "stop: inventory unknown")
        candidate = copy.deepcopy(self.card)
        candidate["candidate"]["bindings"] = copy.deepcopy(candidate["expected_bindings"])
        self.assertIn("approval and live verification still required", recovery_gate(candidate))
        candidate["candidate"]["bindings"]["module.app_environment.aws_instance.app"] = "fixture-different"
        self.assertTrue(recovery_gate(candidate).startswith("stop:"))
        candidate["candidate"]["bindings"] = dict(candidate["expected_bindings"], **{"fixture.extra": "fictional-extra"})
        self.assertEqual(recovery_gate(candidate), "stop: candidate includes unexpected ownership")
        self.assertEqual(self.card, before, "Read-only decisions must not alter the scenario")


if __name__ == "__main__":
    unittest.main(verbosity=2)
