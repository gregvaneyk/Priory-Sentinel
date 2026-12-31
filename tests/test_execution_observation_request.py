"""Strict request-admission cases for the partial execution-observation increment."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import unittest

from sentinel.execution_observation import (
    MAX_REQUEST_BYTES, parse_request,
)
from sentinel.execution_provenance import ProvenanceError

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures" / "execution-observation" / "request.json"
DECLARED_BUILDS = (
    ROOT / "fixtures" / "execution-provenance" / "complete.declared-a.json",
    ROOT / "fixtures" / "execution-provenance" / "complete.declared-b.json",
)


class RequestAdmissionTests(unittest.TestCase):
    def setUp(self):
        self.raw = FIXTURE.read_bytes()
        self.request = json.loads(self.raw)

    def encode(self, value):
        return json.dumps(value, ensure_ascii=False).encode("utf-8")

    def rejects(self, raw):
        with self.assertRaises(ProvenanceError) as caught:
            parse_request(raw)
        self.assertRegex(caught.exception.code, r"^[a-z_]+$")

    def rejection_code(self, raw):
        with self.assertRaises(ProvenanceError) as caught:
            parse_request(raw)
        return caught.exception.code

    def test_fixture_and_no_inferred_build(self):
        value = parse_request(self.raw)
        self.assertEqual(value["producer_build"], {"status": "unknown"})
        self.assertEqual(value["execution_id"], "synthetic-observation-001")

    def test_boolean_schema_version_refused(self):
        value = deepcopy(self.request)
        value["schema_version"] = True
        self.rejects(self.encode(value))

    def test_float_schema_version_refused(self):
        value = deepcopy(self.request)
        value["schema_version"] = 1.0
        self.rejects(self.encode(value))

    def test_non_synthetic_and_real_data_refused(self):
        for key, value in (("execution", "real"),):
            modified = deepcopy(self.request)
            modified[key] = value
            self.rejects(self.encode(modified))
        for key, value in (("contains_real_data", True),
                           ("declaration", "real"), ("fixture_author", "invalid path")):
            modified = deepcopy(self.request)
            modified["provenance"][key] = value
            self.rejects(self.encode(modified))

    def test_extra_and_missing_keys_refused(self):
        modified = deepcopy(self.request)
        modified["arbitrary"] = "not allowed"
        self.rejects(self.encode(modified))
        modified = deepcopy(self.request)
        del modified["operation"]
        self.rejects(self.encode(modified))

    def test_no_caller_selected_module_or_callable(self):
        for key, value in (("operation", "os.system"),
                           ("observer_profile", "other"),
                           ("source_profile", "old")):
            modified = deepcopy(self.request)
            modified[key] = value
            self.rejects(self.encode(modified))

    def test_duplicate_json_keys_refused(self):
        self.rejects(self.raw.replace(b'"schema_version": 1,',
                                      b'"schema_version": 1, "schema_version": 1,', 1))

    def test_execution_id_strict_token(self):
        for value in ("../unsafe", "bad\nname", "", "x" * 65, 123, True):
            modified = deepcopy(self.request)
            modified["execution_id"] = value
            self.rejects(self.encode(modified))

    def test_unknown_build_only_exact_shape(self):
        modified = deepcopy(self.request)
        modified["producer_build"]["extra"] = 1
        self.rejects(self.encode(modified))

    def test_raw_and_canonical_limits(self):
        self.rejects(b"x" * (MAX_REQUEST_BYTES + 1))
        modified = deepcopy(self.request)
        modified["execution_id"] = "x" * 64
        self.assertIsInstance(parse_request(self.encode(modified)), dict)

    def test_parse_does_not_mutate_input(self):
        original = bytes(self.raw)
        parse_request(self.raw)
        self.assertEqual(self.raw, original)

    def test_malformed_json_refused(self):
        for raw in (b"", b"{", b'{"schema": }', self.raw + b" trailing"):
            with self.subTest(raw=raw):
                self.assertEqual(
                    self.rejection_code(raw), "observation_request_json_invalid"
                )

    def test_non_finite_values_refused(self):
        for token in (b"NaN", b"Infinity", b"-Infinity", b"1e9999"):
            modified = self.raw.replace(
                b'"schema_version": 1', b'"schema_version": ' + token
            )
            with self.subTest(token=token):
                self.assertEqual(
                    self.rejection_code(modified), "observation_request_json_invalid"
                )

    def test_invalid_utf8_refused(self):
        for raw in (b"\xff", b'{"schema": "\xff"}',
                    self.raw.decode("utf-8").encode("utf-16")):
            with self.subTest(raw=raw[:16]):
                self.assertEqual(
                    self.rejection_code(raw), "observation_request_json_invalid"
                )

    def test_excessive_nesting_refused(self):
        raw = b'{"a":' * 65 + b"1" + b"}" * 65
        self.assertEqual(
            self.rejection_code(raw), "observation_request_json_invalid"
        )

    def test_duplicate_nested_keys_refused(self):
        nested_provenance = self.raw.replace(
            b'"fixture_author": "sentinel-fixtures",',
            b'"fixture_author": "sentinel-fixtures", '
            b'"fixture_author": "sentinel-fixtures",',
        )
        nested_build = self.raw.replace(
            b'"producer_build": {"status": "unknown"}',
            b'"producer_build": {"status": "unknown", "status": "unknown"}',
        )
        for raw in (nested_provenance, nested_build):
            with self.subTest(raw=raw[:32]):
                self.assertEqual(
                    self.rejection_code(raw), "observation_request_json_invalid"
                )

    def test_non_bytes_input_refused(self):
        for value in ("text", bytearray(self.raw), memoryview(self.raw),
                      None, 123):
            with self.subTest(value_type=type(value).__name__):
                with self.assertRaises(ProvenanceError) as caught:
                    parse_request(value)
                self.assertEqual(
                    caught.exception.code, "observation_request_bytes_limit"
                )

    def test_valid_declared_producer_builds_accepted(self):
        for path in DECLARED_BUILDS:
            declared = json.loads(path.read_text())["build"]
            modified = deepcopy(self.request)
            modified["producer_build"] = declared
            with self.subTest(fixture=path.name):
                parsed = parse_request(self.encode(modified))
                self.assertEqual(parsed["producer_build"], declared)

    def test_invalid_build_structures_refused(self):
        declared = json.loads(DECLARED_BUILDS[0].read_text())["build"]
        cases = [
            ("list", [], "build_schema_invalid"),
            ("none", None, "build_schema_invalid"),
            ("string", "unknown", "build_schema_invalid"),
            ("unknown-extra", {"status": "unknown", "extra": 1},
             "build_schema_invalid"),
            ("declared-missing", {"status": "declared"},
             "build_schema_invalid"),
            ("declared-extra", {**declared, "extra": 1},
             "build_schema_invalid"),
        ]
        wrong_kind = deepcopy(declared)
        wrong_kind["evidence_kind"] = "other"
        cases.append(("wrong-evidence-kind", wrong_kind,
                      "build_evidence_unsupported"))
        wrong_profile = deepcopy(declared)
        wrong_profile["inventory"]["profile"] = "other"
        cases.append(("wrong-profile", wrong_profile,
                      "inventory_profile_unsupported"))
        wrong_digest = deepcopy(declared)
        wrong_digest["inventory_sha256"] = "0" * 64
        cases.append(("wrong-inventory-digest", wrong_digest,
                      "inventory_digest_mismatch"))
        wrong_inventory = deepcopy(declared)
        wrong_inventory["inventory"] = []
        cases.append(("wrong-inventory-shape", wrong_inventory,
                      "inventory_schema_invalid"))
        for label, build, expected in cases:
            modified = deepcopy(self.request)
            modified["producer_build"] = build
            with self.subTest(case=label):
                self.assertEqual(
                    self.rejection_code(self.encode(modified)), expected
                )

    def test_build_boolean_and_float_aliases_refused(self):
        declared = json.loads(DECLARED_BUILDS[0].read_text())["build"]
        cases = []
        module_bytes = declared["inventory"]["modules"][0]["bytes"]
        for label, value in (("true", True), ("float", float(module_bytes))):
            build = deepcopy(declared)
            build["inventory"]["modules"][0]["bytes"] = value
            cases.append((f"module-bytes-{label}", build, "module_bytes_limit"))
        for label, value in (("true", True), ("float", 1.0)):
            build = deepcopy(declared)
            build["inventory"]["schema_version"] = value
            cases.append((f"inventory-version-{label}", build,
                          "inventory_schema_unsupported"))
        for label, value in (("zero", 0), ("one", 1)):
            build = deepcopy(declared)
            build["git_dirty"] = value
            cases.append((f"git-dirty-{label}", build, "build_schema_invalid"))
        for label, value in (("true", True), ("float", 1.0)):
            build = deepcopy(declared)
            build["distribution"] = {
                "kind": "wheel", "bytes": value, "sha256": "a" * 64,
            }
            cases.append((f"distribution-bytes-{label}", build,
                          "distribution_bytes_limit"))
        build = deepcopy(declared)
        build["environment"]["python_version"] = True
        cases.append(("environment-label-bool", build,
                      "environment_label_invalid"))
        for label, build, expected in cases:
            modified = deepcopy(self.request)
            modified["producer_build"] = build
            with self.subTest(case=label):
                self.assertEqual(
                    self.rejection_code(self.encode(modified)), expected
                )

    def test_leading_and_trailing_whitespace_accepted(self):
        raw = b" \t\r\n" + self.raw + b"\r\n\t "
        self.assertEqual(parse_request(raw), self.request)

    def test_utf8_bom_refused(self):
        for raw in (b"\xef\xbb\xbf" + self.raw,
                    b" " + b"\xef\xbb\xbf" + self.raw):
            with self.subTest(raw=raw[:4]):
                self.assertEqual(
                    self.rejection_code(raw), "observation_request_json_invalid"
                )


if __name__ == "__main__":
    unittest.main()
