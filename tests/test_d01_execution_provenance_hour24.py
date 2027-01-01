"""Focused D01.3 execution-provenance descriptor recorded_at regression tests.

These tests are additive to the existing execution-provenance suites and use
only synthetic fixtures.
"""
import json
from pathlib import Path
import unittest

from sentinel.execution_provenance import ProvenanceError, parse_descriptor

ROOT = Path(__file__).resolve().parents[1]
DESCRIPTOR = ROOT / "fixtures" / "execution-provenance" / "complete.unknown.json"


class D01ExecutionProvenanceHour24Tests(unittest.TestCase):
    def setUp(self):
        self.descriptor = json.loads(DESCRIPTOR.read_text())

    def raw(self, recorded_at):
        document = json.loads(json.dumps(self.descriptor))
        document["observation"]["recorded_at"] = recorded_at
        return json.dumps(
            document, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")

    def assert_invalid(self, recorded_at):
        with self.assertRaises(ProvenanceError) as caught:
            parse_descriptor(self.raw(recorded_at))
        self.assertEqual(caught.exception.code, "observation_time_invalid")

    def test_hour24_recorded_at_rejected(self):
        self.assert_invalid("2026-01-01T24:00:00.000000Z")

    def test_valid_midnight_hour23_epoch_and_null_accepted(self):
        for value in (
            "2026-01-01T00:00:00.000000Z",
            "2026-01-01T23:59:59.999999Z",
            "1970-01-01T00:00:00.000000Z",
            None,
        ):
            with self.subTest(value=value):
                parsed = parse_descriptor(self.raw(value))
                self.assertEqual(parsed["observation"]["recorded_at"], value)

    def test_existing_invalid_precision_offset_and_epoch_controls(self):
        for value in (
            "2026-01-01T00:00:00.1234567Z",
            "2026-01-01T00:00:00+00:00",
            "2026-01-01T00:00:00.000000+00:00",
            "1969-12-31T23:59:59.999999Z",
        ):
            with self.subTest(value=value):
                self.assert_invalid(value)


if __name__ == "__main__":
    unittest.main()
