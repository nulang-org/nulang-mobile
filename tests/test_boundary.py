import copy
import json
import pathlib
import unittest
from tools.check_boundary import validate, release_allowed

ROOT = pathlib.Path(__file__).resolve().parents[1]

class BoundaryTests(unittest.TestCase):
    def setUp(self):
        self.lock = json.loads((ROOT / "upstream-lock.json").read_text())

    def test_exact_audit_lock_is_valid(self):
        validate(self.lock)

    def test_unknown_protocol_version_rejected(self):
        self.lock["contracts"]["message"] = "nulang-ui-msg/2"
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_native_codegen_profile_rejected(self):
        self.lock["contracts"]["runtime_profile"] = "native-codegen"
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_missing_mobile_authority_lineage_rejected(self):
        self.lock["pull_requests"] = [p for p in self.lock["pull_requests"] if p["number"] != 212]
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_duplicate_pr_rejected(self):
        self.lock["pull_requests"].append(copy.deepcopy(self.lock["pull_requests"][0]))
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_invalid_parent_rejected(self):
        self.lock["pull_requests"][0]["parents"] = ["not-a-commit"]
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_review_only_never_authorizes_release(self):
        self.assertFalse(release_allowed(self.lock))

    def test_self_attested_qualification_cannot_enable_release(self):
        self.lock["qualification"] = dict.fromkeys(self.lock["qualification"], "passed")
        self.assertFalse(release_allowed(self.lock))

    def test_invalid_core_tree_rejected(self):
        self.lock["core"]["tree"] = "main"
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_unknown_contract_key_rejected(self):
        self.lock["contracts"]["alternate_protocol"] = "mobile-ui/1"
        with self.assertRaises(ValueError):
            validate(self.lock)

    def test_missing_qualification_gate_rejected(self):
        del self.lock["qualification"]["independent_review"]
        with self.assertRaises(ValueError):
            validate(self.lock)
