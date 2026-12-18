import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/media_preflight.py"
SPEC = importlib.util.spec_from_file_location("media_preflight", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.package = Path(self.temp.name)
        (self.package / "reference.png").write_bytes(b"test reference bytes")
        digest = MODULE.probe_file(self.package / "reference.png")["sha256"]
        self.lock = {"style_family": "project_cast",
                     "reference_priority": [{"role": role, "file": "reference.png", "sha256": digest}
                                            for role in MODULE.REQUIRED_ROLES]}

    def test_unchanged_references_pass_bytes_check(self):
        records, issues = MODULE.validate_references(self.package, self.lock)
        self.assertEqual(issues, [])
        self.assertEqual(len(records), 2)

    def test_alternate_style_requires_explicit_expectation(self):
        self.lock["style_family"] = "film_specific_3d_presenter_and_live_action_cast"
        self.assertTrue(MODULE.validate_references(self.package, self.lock)[1])
        self.assertEqual(MODULE.validate_references(
            self.package, self.lock, expected_style_family=self.lock["style_family"])[1], [])
        (self.package / "reference.png").write_bytes(b"wrong face source")
        self.assertTrue(MODULE.validate_references(
            self.package, self.lock, expected_style_family=self.lock["style_family"])[1])

    def test_empty_expected_style_is_blocked(self):
        self.lock["style_family"] = ""
        self.assertTrue(MODULE.validate_references(
            self.package, self.lock, expected_style_family="")[1])

    def test_changed_reference_is_blocked(self):
        (self.package / "reference.png").write_bytes(b"replaced style")
        self.assertTrue(MODULE.validate_references(self.package, self.lock)[1])

    def test_missing_role_is_blocked(self):
        self.lock["reference_priority"] = self.lock["reference_priority"][:1]
        self.assertTrue(MODULE.validate_references(self.package, self.lock)[1])

    def test_reference_escape_is_blocked(self):
        self.lock["reference_priority"][0]["file"] = "../outside.png"
        self.assertTrue(MODULE.validate_references(self.package, self.lock)[1])

    def test_excluded_source_style_is_blocked(self):
        self.lock["prohibited_references"] = ["realistic.png"]
        self.lock["reference_priority"][0]["source_path"] = "/source/realistic.png"
        self.assertTrue(MODULE.validate_references(self.package, self.lock)[1])

    def test_quotes_do_not_expand_approval(self):
        self.assertTrue(MODULE.quote_within_cap("50", "50"))
        self.assertFalse(MODULE.quote_within_cap("54", "50"))
        self.assertTrue(MODULE.quote_within_cap("54", "54"))
        for bad in (None, "nan", "Infinity", "-1", "unknown"):
            self.assertFalse(MODULE.quote_within_cap(bad, "54"))

    def test_missing_runtime_fails_cleanly(self):
        self.assertFalse(MODULE.command(["/no/such/program"])["ok"])

    def test_malformed_lock_is_a_blocker(self):
        for lock in ([], {"reference_priority": [None]}, {"reference_priority": "wrong"}):
            self.assertTrue(MODULE.validate_references(self.package, lock)[1])


if __name__ == "__main__":
    unittest.main()
