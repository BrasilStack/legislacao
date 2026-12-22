import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


class SourceEvidenceSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "docs/schemas/fonte-evidencia.v1.schema.json").read_text())
        cls.example = json.loads((ROOT / "examples/fonte-sintetica.json").read_text())
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())

    def test_schema_and_synthetic_fixture_validate(self):
        self.assertEqual(list(self.validator.iter_errors(self.example)), [])
        self.assertTrue(self.example["synthetic"])
        self.assertEqual(self.example["verificationStatus"], "unverified")

    def test_missing_provenance_is_rejected(self):
        invalid = {key: value for key, value in self.example.items() if key != "queriedAt"}
        errors = list(self.validator.iter_errors(invalid))
        self.assertTrue(errors)
        self.assertIn("queriedAt", errors[0].message)

    def test_bad_hash_and_http_url_are_rejected(self):
        invalid = {**self.example, "url": "http://example.invalid/source", "artifactSha256": "abc"}
        self.assertEqual(len(list(self.validator.iter_errors(invalid))), 2)

    def test_unknown_license_or_vigency_is_allowed_without_assumption(self):
        self.assertEqual(self.example["licenseStatus"], "unknown")
        self.assertEqual(self.example["effectivePeriod"]["status"], "unknown")


if __name__ == "__main__":
    unittest.main()
