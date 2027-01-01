"""Focused D01 regression tests for hour-24 timestamp rejection.

These tests are additive to the existing timestamp suites. They use only
synthetic records and the established test helpers.
"""
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from sentinel.adapters import normalize_wazuh, parse_config as parse_legacy_config
from sentinel.collection import _receipt_time, load_batch, parse_config as parse_collection_config
from sentinel.replay import event_to_record, parse_event, parse_timestamp
from collection_support import collection_configuration, jsonl
from support import event_row, source_config, windows_record


class D01Hour24CompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.number = 0
        self.legacy_config = parse_legacy_config(source_config(adapter="wazuh-windows"))
        self.collection_config = parse_collection_config(collection_configuration())

    def batch(self, rows):
        self.number += 1
        path = self.root / f"input-{self.number}.jsonl"
        path.write_bytes(jsonl(rows))
        return load_batch(path, self.collection_config)

    def test_replay_rejects_midnight_hour_with_existing_calendar_diagnostic(self):
        for value in (
            "2026-01-01T24:00:00Z",
            "2026-01-01T24:00:00+00:00",
            "2026-01-01T24:00:00+02:00",
            "2026-01-01T24:00:00.000000Z",
            "2026-01-01T24:00:00.000000+02:00",
        ):
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                    ValueError,
                    r"^invalid timestamp: invalid or out-of-range calendar value$",
                ):
                    parse_timestamp(value)

    def test_valid_midnight_hour23_offsets_and_precision_preserved(self):
        self.assertEqual(
            parse_timestamp("2026-01-01T00:00:00Z"),
            datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        self.assertEqual(
            parse_timestamp("2026-01-01T23:59:59.999999Z"),
            datetime(2026, 1, 1, 23, 59, 59, 999999, tzinfo=timezone.utc),
        )
        self.assertEqual(
            parse_timestamp("2026-01-01T08:00:00.123456+02:00"),
            datetime(2026, 1, 1, 6, 0, 0, 123456, tzinfo=timezone.utc),
        )
        self.assertEqual(
            parse_timestamp("2026-01-01T08:00:00.123456-05:00"),
            datetime(2026, 1, 1, 13, 0, 0, 123456, tzinfo=timezone.utc),
        )
        self.assertEqual(
            parse_timestamp("2026-01-01T08:00:00+00:00"),
            datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc),
        )
        self.assertEqual(
            parse_timestamp("1970-01-01T00:00:00Z"),
            datetime(1970, 1, 1, tzinfo=timezone.utc),
        )
        with self.assertRaises(ValueError):
            parse_timestamp("2026-01-01T08:00:00.1234567Z")
        with self.assertRaises(ValueError):
            parse_timestamp("1969-12-31T23:59:59Z")

    def test_event_identity_preservation(self):
        with self.assertRaisesRegex(
            ValueError,
            r"^invalid timestamp: invalid or out-of-range calendar value$",
        ):
            parse_event(event_row(1, timestamp="2026-01-01T24:00:00Z"))
        accepted = parse_event(event_row(1, timestamp="2026-01-02T00:00:00Z"))
        record = event_to_record(accepted)
        self.assertEqual(record["timestamp"], "2026-01-02T00:00:00+00:00")
        self.assertEqual(record["event_id"], "event-1")
        late = event_to_record(parse_event(event_row(2, timestamp="2026-01-01T23:59:59Z")))
        self.assertEqual(late["timestamp"], "2026-01-01T23:59:59+00:00")

    def test_legacy_wazuh_seven_digit_midnight_rejected_and_valid_preserved(self):
        for stamp in (
            "2026-01-01T24:00:00.0000000Z",
            "2026-01-01T24:00:00.0000000+02:00",
        ):
            with self.subTest(stamp=stamp):
                with self.assertRaises(ValueError):
                    normalize_wazuh(windows_record(timestamp=stamp), self.legacy_config)
        event, reduced = normalize_wazuh(
            windows_record(timestamp="2026-01-01T23:59:59.1234567Z"),
            self.legacy_config,
        )
        self.assertTrue(reduced)
        self.assertEqual(event_to_record(event)["timestamp"], "2026-01-01T23:59:59.123456+00:00")

    def test_collection_padded_eight_and_nine_digit_midnight_rejected_and_valid_preserved(self):
        for stamp in (
            "2026-01-01T24:00:00.00000000Z",
            "2026-01-01T24:00:00.000000000Z",
        ):
            with self.subTest(stamp=stamp):
                batch = self.batch([windows_record(timestamp=stamp)])
                self.assertEqual((batch.counts["accepted"], batch.counts["rejected"]), (0, 1))
                self.assertEqual(batch.envelopes, ())
        for stamp in (
            "2026-01-01T23:59:59.12345670Z",
            "2026-01-01T23:59:59.123456700Z",
        ):
            with self.subTest(stamp=stamp):
                batch = self.batch([windows_record(timestamp=stamp)])
                self.assertEqual((batch.counts["accepted"], batch.counts["rejected"]), (1, 0))
                self.assertEqual(batch.counts["timestamp_precision_reductions"], 1)
                envelope = batch.envelopes[0]
                self.assertEqual(envelope.submicrosecond_tick, 7)
                self.assertEqual(
                    envelope.event.timestamp.isoformat(),
                    "2026-01-01T23:59:59.123456+00:00",
                )

    def test_collection_receipt_midnight_rejected_and_offsets_preserved(self):
        for value in (
            "2026-01-01T24:00:00Z",
            "2026-01-01T24:00:00+0000",
            "2026-01-01T24:00:00.000000Z",
        ):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    _receipt_time(value)
        self.assertEqual(
            _receipt_time("2026-01-01T23:59:59+0000"),
            "2026-01-01T23:59:59+00:00",
        )
        self.assertEqual(
            _receipt_time("2026-01-01T10:00:10.123456+0200"),
            "2026-01-01T08:00:10.123456+00:00",
        )
        row = windows_record(timestamp="2026-01-01T08:00:00.0000000Z")
        row["timestamp"] = "2026-01-01T24:00:00+0000"
        batch = self.batch([row])
        self.assertEqual((batch.counts["accepted"], batch.counts["rejected"]), (0, 1))

    def test_unsupported_wazuh_event_still_skipped_before_time_validation(self):
        row = windows_record(
            event_type="4688",
            timestamp="2026-01-01T24:00:00.000000000Z",
        )
        batch = self.batch([row])
        self.assertEqual(
            (batch.counts["accepted"], batch.counts["rejected"], batch.counts["skipped"]),
            (0, 0, 1),
        )
        self.assertEqual(dict(batch.skipped), {"unsupported_windows_event": 1})


if __name__ == "__main__":
    unittest.main()
