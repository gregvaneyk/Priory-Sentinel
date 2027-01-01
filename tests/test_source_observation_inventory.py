"""Focused I01 tests for the static source-observation inventory."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import unittest

from sentinel.execution_observation import (
    SOURCE_PROFILE as REQUEST_SOURCE_PROFILE,
    parse_request,
)
from sentinel.execution_provenance import MODULE_PROFILES, ProvenanceError
from sentinel.source_observation import (
    MAX_REGISTRY_ENTRIES,
    MAX_RELEVANT_REGISTRY_ENTRIES,
    MAX_SOURCE_BYTES,
    MAX_SOURCE_FILES,
    MAX_TOTAL_SOURCE_BYTES,
    SOURCE_FILES,
    SOURCE_PROFILE,
)

ROOT = Path(__file__).resolve().parents[1]
REQUEST_FIXTURE = ROOT / "fixtures" / "execution-observation" / "request.json"
DECLARED_FIXTURE = ROOT / "fixtures" / "execution-provenance" / "complete.declared-a.json"

EXPECTED_SOURCE_FILES = (
    "sentinel/__init__.py",
    "sentinel/__main__.py",
    "sentinel/adapters.py",
    "sentinel/bridge.py",
    "sentinel/bridge_contract.py",
    "sentinel/bundle.py",
    "sentinel/bundle_verify.py",
    "sentinel/capture.py",
    "sentinel/capture_cli.py",
    "sentinel/collection.py",
    "sentinel/collection_cli.py",
    "sentinel/collection_report.py",
    "sentinel/envelope.py",
    "sentinel/evidence.py",
    "sentinel/execution_observation.py",
    "sentinel/execution_provenance.py",
    "sentinel/execution_provenance_cli.py",
    "sentinel/health.py",
    "sentinel/journal.py",
    "sentinel/journal_v1.py",
    "sentinel/librenms.py",
    "sentinel/librenms_cli.py",
    "sentinel/lifecycle.py",
    "sentinel/migration.py",
    "sentinel/replay.py",
    "sentinel/report.py",
    "sentinel/source_observation.py",
)

PROVENANCE_23 = (
    "sentinel/__init__.py",
    "sentinel/__main__.py",
    "sentinel/adapters.py",
    "sentinel/bridge.py",
    "sentinel/bridge_contract.py",
    "sentinel/bundle.py",
    "sentinel/bundle_verify.py",
    "sentinel/capture.py",
    "sentinel/capture_cli.py",
    "sentinel/collection.py",
    "sentinel/collection_cli.py",
    "sentinel/collection_report.py",
    "sentinel/envelope.py",
    "sentinel/evidence.py",
    "sentinel/health.py",
    "sentinel/journal.py",
    "sentinel/journal_v1.py",
    "sentinel/librenms.py",
    "sentinel/librenms_cli.py",
    "sentinel/lifecycle.py",
    "sentinel/migration.py",
    "sentinel/replay.py",
    "sentinel/report.py",
)

PROVENANCE_25 = (
    "sentinel/__init__.py",
    "sentinel/__main__.py",
    "sentinel/adapters.py",
    "sentinel/bridge.py",
    "sentinel/bridge_contract.py",
    "sentinel/bundle.py",
    "sentinel/bundle_verify.py",
    "sentinel/capture.py",
    "sentinel/capture_cli.py",
    "sentinel/collection.py",
    "sentinel/collection_cli.py",
    "sentinel/collection_report.py",
    "sentinel/envelope.py",
    "sentinel/evidence.py",
    "sentinel/execution_provenance.py",
    "sentinel/execution_provenance_cli.py",
    "sentinel/health.py",
    "sentinel/journal.py",
    "sentinel/journal_v1.py",
    "sentinel/librenms.py",
    "sentinel/librenms_cli.py",
    "sentinel/lifecycle.py",
    "sentinel/migration.py",
    "sentinel/replay.py",
    "sentinel/report.py",
)


def encode(value):
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


class SourceObservationInventoryTests(unittest.TestCase):
    def test_exact_literal_sorted_27_path_tuple(self):
        self.assertEqual(SOURCE_FILES, EXPECTED_SOURCE_FILES)
        self.assertEqual(len(SOURCE_FILES), 27)
        self.assertEqual(len(set(SOURCE_FILES)), 27)
        self.assertEqual(SOURCE_FILES, tuple(sorted(SOURCE_FILES)))
        for path in SOURCE_FILES:
            self.assertTrue(path.startswith("sentinel/"))
            self.assertEqual(path.count("/"), 1)
            self.assertTrue(path.endswith(".py"))

    def test_actual_flat_shipped_python_inventory_matches_tuple(self):
        actual = tuple(
            sorted(
                f"sentinel/{path.name}"
                for path in (ROOT / "sentinel").iterdir()
                if path.is_file() and path.suffix == ".py"
            )
        )
        self.assertEqual(actual, SOURCE_FILES)
        self.assertEqual(len(actual), 27)

    def test_source_profile_matches_request_and_is_independent_of_provenance_profiles(self):
        self.assertEqual(SOURCE_PROFILE, REQUEST_SOURCE_PROFILE)
        self.assertNotIn(SOURCE_PROFILE, MODULE_PROFILES)
        self.assertEqual(
            set(MODULE_PROFILES),
            {"sentinel-python-modules-0.0.9-v1", "sentinel-python-modules-0.0.10-v1"},
        )
        self.assertEqual(MODULE_PROFILES["sentinel-python-modules-0.0.9-v1"], PROVENANCE_23)
        self.assertEqual(MODULE_PROFILES["sentinel-python-modules-0.0.10-v1"], PROVENANCE_25)
        self.assertEqual(len(PROVENANCE_23), 23)
        self.assertEqual(len(PROVENANCE_25), 25)
        self.assertNotEqual(SOURCE_FILES, PROVENANCE_25)

    def test_fixed_numeric_bounds_and_types(self):
        bounds = (
            (MAX_SOURCE_FILES, 64),
            (MAX_SOURCE_BYTES, 1_048_576),
            (MAX_TOTAL_SOURCE_BYTES, 4_194_304),
            (MAX_REGISTRY_ENTRIES, 8_192),
            (MAX_RELEVANT_REGISTRY_ENTRIES, 64),
        )
        for value, expected in bounds:
            with self.subTest(expected=expected):
                self.assertIs(type(value), int)
                self.assertEqual(value, expected)

    def test_declared_build_fixture_admitted_and_observation_profile_rejected(self):
        request = json.loads(REQUEST_FIXTURE.read_bytes())
        declared = json.loads(DECLARED_FIXTURE.read_bytes())["build"]
        valid = deepcopy(request)
        valid["producer_build"] = deepcopy(declared)
        admitted = parse_request(encode(valid))
        self.assertEqual(admitted["producer_build"], declared)

        mutated_build = deepcopy(declared)
        mutated_build["inventory"]["profile"] = SOURCE_PROFILE
        self.assertEqual(mutated_build["inventory_sha256"], declared["inventory_sha256"])
        self.assertEqual(mutated_build["inventory"]["modules"], declared["inventory"]["modules"])
        mutated = deepcopy(valid)
        mutated["producer_build"] = mutated_build
        with self.assertRaises(ProvenanceError) as caught:
            parse_request(encode(mutated))
        self.assertEqual(caught.exception.code, "inventory_profile_unsupported")


if __name__ == "__main__":
    unittest.main()
