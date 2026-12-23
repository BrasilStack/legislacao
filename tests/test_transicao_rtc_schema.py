import json
from copy import deepcopy
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


ROOT = Path(__file__).resolve().parents[1]


class TransicaoRtcPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "docs/schemas/pacote-transicao-rtc.v1.schema.json").read_text())
        cls.package = json.loads((ROOT / "data/transicao-rtc/0.1.0-draft.1/pacote.json").read_text())
        Draft202012Validator.check_schema(cls.schema)
        source_schema = json.loads((ROOT / "docs/schemas/fonte-evidencia.v1.schema.json").read_text())
        source_resource = Resource.from_contents(source_schema)
        registry = Registry().with_resource("fonte-evidencia.v1.schema.json", source_resource)
        registry = registry.with_resource(source_schema["$id"], source_resource)
        cls.validator = Draft202012Validator(cls.schema, registry=registry, format_checker=FormatChecker())

    def test_draft_package_and_sources_validate(self):
        self.assertEqual(list(self.validator.iter_errors(self.package)), [])
        self.assertEqual(self.package["status"], "revisao_especialista")
        self.assertTrue(all(s["verificationStatus"] == "unverified" for s in self.package["sources"]))

    def test_record_source_references_are_resolvable(self):
        source_ids = {source["id"] for source in self.package["sources"]}
        self.assertEqual(len(source_ids), len(self.package["sources"]))
        for record in self.package["records"]:
            self.assertTrue(set(record["sourceIds"]).issubset(source_ids), record["id"])

    def test_blocked_document_coverage_cannot_look_complete(self):
        record = next(r for r in self.package["records"] if r["id"] == "dfe-obligations-coverage-pending")
        self.assertEqual(record["status"], "bloqueado")
        self.assertIsNone(record["valueText"])
        self.assertEqual(record["sourceArticles"], [])

    def test_unblocked_record_requires_article_reference(self):
        record = next(r for r in self.package["records"] if r["id"] == "cbs-reference-2027")
        invalid = {**record, "sourceArticles": []}
        errors = list(self.validator.evolve(schema=self.schema["properties"]["records"]["items"]).iter_errors(invalid))
        self.assertTrue(errors)

    def test_empty_record_scope_is_rejected(self):
        record = next(r for r in self.package["records"] if r["id"] == "cbs-reference-2027")
        invalid = {**record, "scope": ""}
        errors = list(self.validator.evolve(schema=self.schema["properties"]["records"]["items"]).iter_errors(invalid))
        self.assertTrue(errors)

    def test_unknown_record_period_requires_blocked_status(self):
        record = next(r for r in self.package["records"] if r["id"] == "cbs-reference-2027")
        invalid = {**record, "period": {"from": None, "to": None, "status": "unknown"}}
        errors = list(self.validator.evolve(schema=self.schema["properties"]["records"]["items"]).iter_errors(invalid))
        self.assertTrue(errors)

    def test_conflict_source_requires_blocked_package(self):
        invalid = deepcopy(self.package)
        invalid["sources"][0]["verificationStatus"] = "conflict"
        self.assertTrue(list(self.validator.iter_errors(invalid)))

    def test_package_cannot_claim_validated_state_in_this_schema_version(self):
        invalid = {**self.package, "status": "validado"}
        self.assertTrue(list(self.validator.iter_errors(invalid)))

    def test_monetary_and_rate_values_are_text_not_floats(self):
        for record in self.package["records"]:
            self.assertIsInstance(record["valueText"], (str, type(None)))


if __name__ == "__main__":
    unittest.main()
