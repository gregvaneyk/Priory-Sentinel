"""Focused D01.2 LibreNMS hour-24 timestamp regression tests.

Synthetic recordings only; public assessment API wherever practical. These
tests are additive to the existing LibreNMS suites.
"""
import unittest

from sentinel.librenms import RecordingError, assess_recording
from librenms_support import device, encoded, fault, one_body_recording


class D01LibreNMSHour24CompatibilityTests(unittest.TestCase):
    def assert_rejected_timestamp(self, document, bodies):
        result = assess_recording(encoded(document), bodies)
        self.assertEqual(result["observations"], [])
        self.assertEqual(len(result["receipts"]), 1)
        receipt = result["receipts"][0]
        self.assertEqual(receipt["status"], "rejected")
        self.assertEqual(receipt["code"], "timestamp_unsupported")
        return result

    def assert_fatal_timestamp(self, document, bodies):
        with self.assertRaises(RecordingError) as caught:
            assess_recording(encoded(document), bodies)
        self.assertEqual(caught.exception.code, "timestamp_unsupported")

    def test_device_timestamp_hour24_rejected_with_established_receipt(self):
        for field in ("last_polled", "last_discovered", "last_ping"):
            for value in (
                "2026-12-13T24:00:00Z",
                "2026-12-13T24:00:00.000000Z",
                "2026-12-13T24:00:00+02:00",
            ):
                with self.subTest(field=field, value=value):
                    document, bodies = one_body_recording(
                        "devices", items=[device(**{field: value})]
                    )
                    self.assert_rejected_timestamp(document, bodies)

    def test_fault_naive_timestamp_hour24_rejected_with_established_receipt(self):
        for field in ("timestamp", "last_seen", "first_seen"):
            for value in (
                "2026-12-13 24:00:00",
                "2026-12-13 24:00:00.000000",
            ):
                with self.subTest(field=field, value=value):
                    document, bodies = one_body_recording(
                        "faults", items=[fault(**{field: value})]
                    )
                    self.assert_rejected_timestamp(document, bodies)

    def test_manifest_attempt_capture_hour24_is_fatal(self):
        for field in ("started_at", "finished_at"):
            for value in (
                "2026-12-13T24:00:00Z",
                "2026-12-13T24:00:00.000000Z",
                "2026-12-13T24:00:00+02:00",
            ):
                with self.subTest(field=field, value=value):
                    document, bodies = one_body_recording()
                    document["attempts"][0][field] = value
                    self.assert_fatal_timestamp(document, bodies)

    def test_valid_device_and_fault_times_preserve_raw_utc_profiles_and_identity(self):
        document, bodies = one_body_recording(
            "devices",
            items=[
                device(
                    last_polled="2026-12-13T09:59:50.123456+02:00",
                    last_discovered="2026-12-13T00:00:00Z",
                    last_ping="2026-12-13T23:59:59.999999Z",
                )
            ],
        )
        first = assess_recording(encoded(document), bodies)
        second = assess_recording(encoded(document), bodies)
        self.assertEqual(first["counts"]["observations"], 1)
        self.assertEqual(
            [item["observation_id"] for item in first["observations"]],
            [item["observation_id"] for item in second["observations"]],
        )
        times = first["observations"][0]["times"]
        self.assertEqual(
            times["last_polled"],
            {
                "raw": "2026-12-13T09:59:50.123456+02:00",
                "utc": "2026-12-13T07:59:50.123456Z",
                "profile": "librenms-device-iso-v1",
                "time_basis": "embedded_offset",
            },
        )
        self.assertEqual(
            times["last_discovered"],
            {
                "raw": "2026-12-13T00:00:00Z",
                "utc": "2026-12-13T00:00:00.000000Z",
                "profile": "librenms-device-iso-v1",
                "time_basis": "embedded_offset",
            },
        )
        self.assertEqual(
            times["last_ping"],
            {
                "raw": "2026-12-13T23:59:59.999999Z",
                "utc": "2026-12-13T23:59:59.999999Z",
                "profile": "librenms-device-iso-v1",
                "time_basis": "embedded_offset",
            },
        )

        document, bodies = one_body_recording(
            "faults",
            items=[
                fault(
                    timestamp="2026-12-13 00:00:00",
                    last_seen="2026-12-13 23:59:59.999999",
                    first_seen="2026-12-13 00:00:00",
                )
            ],
        )
        first = assess_recording(encoded(document), bodies)
        second = assess_recording(encoded(document), bodies)
        self.assertEqual(first["counts"]["observations"], 1)
        self.assertEqual(
            [item["observation_id"] for item in first["observations"]],
            [item["observation_id"] for item in second["observations"]],
        )
        times = first["observations"][0]["times"]
        self.assertEqual(
            times["timestamp"],
            {
                "raw": "2026-12-13 00:00:00",
                "utc": "2026-12-13T00:00:00.000000Z",
                "profile": "librenms-fault-naive-utc-v1",
                "time_basis": "UTC",
            },
        )
        self.assertEqual(
            times["last_seen"],
            {
                "raw": "2026-12-13 23:59:59.999999",
                "utc": "2026-12-13T23:59:59.999999Z",
                "profile": "librenms-fault-naive-utc-v1",
                "time_basis": "UTC",
            },
        )
        self.assertEqual(times["first_seen"]["utc"], "2026-12-13T00:00:00.000000Z")


if __name__ == "__main__":
    unittest.main()
