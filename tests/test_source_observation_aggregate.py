"""Focused I02.b.2 tests for bounded aggregate source reading."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from sentinel import source_observation
from sentinel.source_observation import (
    MAX_SOURCE_BYTES,
    MAX_TOTAL_SOURCE_BYTES,
    SOURCE_FILES,
    _read_source_inventory,
)

AGGREGATE_KEYS = {"status", "code", "entries", "aggregate_bytes_read"}
ENTRY_KEYS = {"path", "status", "code", "filesystem_bytes", "bytes_read", "reference"}


class SourceObservationAggregateTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.counter = 0

    def leaf(self, path):
        return path.rsplit("/", 1)[-1]

    def package_dir(self, name):
        package = self.base / name / "sentinel"
        package.mkdir(parents=True)
        fd = os.open(package, os.O_RDONLY)
        self.addCleanup(os.close, fd)
        return package, fd

    def write(self, package, path, content):
        (package / self.leaf(path)).write_bytes(content)

    def test_complete_27_file_inventory_deterministic_order_and_hashes(self):
        package, fd = self.package_dir("complete")
        contents = {
            path: f"inventory:{path}\n".encode("ascii") for path in SOURCE_FILES
        }
        for path, content in contents.items():
            self.write(package, path, content)
        opened_leaves = []
        real_open = os.open

        def capture_open(path, flags, *args, **kwargs):
            result = real_open(path, flags, *args, **kwargs)
            if "dir_fd" in kwargs:
                opened_leaves.append(path)
            return result

        with patch.object(os, "open", side_effect=capture_open):
            result = _read_source_inventory(fd)
        self.assertEqual(set(result), AGGREGATE_KEYS)
        self.assertEqual(result["status"], "available")
        self.assertIsNone(result["code"])
        self.assertIsInstance(result["entries"], tuple)
        entries = result["entries"]
        self.assertEqual(len(entries), 27)
        self.assertEqual([entry["path"] for entry in entries], list(SOURCE_FILES))
        for entry in entries:
            self.assertEqual(set(entry), ENTRY_KEYS)
            content = contents[entry["path"]]
            self.assertEqual(entry["status"], "available")
            self.assertIsNone(entry["code"])
            self.assertEqual(entry["filesystem_bytes"], len(content))
            self.assertEqual(entry["bytes_read"], len(content))
            self.assertEqual(
                entry["reference"],
                {"bytes": len(content), "sha256": hashlib.sha256(content).hexdigest()},
            )
        self.assertEqual(
            result["aggregate_bytes_read"], sum(len(content) for content in contents.values())
        )
        self.assertEqual(opened_leaves, [self.leaf(path) for path in SOURCE_FILES])

    def test_exact_aggregate_boundary_and_following_zero_byte_files(self):
        package, fd = self.package_dir("boundary")
        first_four = SOURCE_FILES[:4]
        remaining_files = SOURCE_FILES[4:]
        expected = {}
        for index, path in enumerate(first_four):
            content = bytes([65 + index]) * MAX_SOURCE_BYTES
            expected[path] = content
            self.write(package, path, content)
        for path in remaining_files:
            expected[path] = b""
            self.write(package, path, b"")
        result = _read_source_inventory(fd)
        self.assertEqual(result["status"], "available")
        self.assertIsNone(result["code"])
        self.assertEqual(len(result["entries"]), 27)
        self.assertEqual(result["aggregate_bytes_read"], MAX_TOTAL_SOURCE_BYTES)
        for entry in result["entries"]:
            content = expected[entry["path"]]
            self.assertEqual(entry["status"], "available")
            self.assertEqual(entry["bytes_read"], len(content))
            self.assertEqual(entry["filesystem_bytes"], len(content))
            self.assertEqual(
                entry["reference"],
                {"bytes": len(content), "sha256": hashlib.sha256(content).hexdigest()},
            )
        for entry in result["entries"][4:]:
            self.assertEqual(entry["bytes_read"], 0)
            self.assertEqual(
                entry["reference"],
                {"bytes": 0, "sha256": hashlib.sha256(b"").hexdigest()},
            )

    def test_aggregate_overflow_refuses_before_reading_offending_file(self):
        package, fd = self.package_dir("aggregate_overflow")
        first_four = SOURCE_FILES[:4]
        offending = SOURCE_FILES[4]
        for index, path in enumerate(first_four):
            self.write(package, path, bytes([65 + index]) * MAX_SOURCE_BYTES)
        self.write(package, offending, b"X")
        opened_leaves = []
        real_open = os.open

        def capture_open(path, flags, *args, **kwargs):
            result = real_open(path, flags, *args, **kwargs)
            if "dir_fd" in kwargs:
                opened_leaves.append(path)
            return result

        with patch.object(os, "open", side_effect=capture_open):
            result = _read_source_inventory(fd)
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["code"], "source_read_limit")
        self.assertEqual(result["aggregate_bytes_read"], MAX_TOTAL_SOURCE_BYTES)
        entries = result["entries"]
        self.assertEqual(len(entries), 5)
        self.assertTrue(all(entry["status"] == "available" for entry in entries[:4]))
        failing = entries[4]
        self.assertEqual(failing["path"], offending)
        self.assertEqual(failing["status"], "unavailable")
        self.assertEqual(failing["code"], "source_read_limit")
        self.assertEqual(failing["filesystem_bytes"], 1)
        self.assertIsNone(failing["bytes_read"])
        self.assertIsNone(failing["reference"])
        self.assertEqual(opened_leaves, [self.leaf(path) for path in first_four])
        self.assertNotIn(self.leaf(offending), opened_leaves)

    def test_per_file_overflow_refusal(self):
        package, fd = self.package_dir("per_file_overflow")
        first = SOURCE_FILES[0]
        self.write(package, first, b"x" * (MAX_SOURCE_BYTES + 1))
        with patch.object(os, "open") as open_mock, \
             patch.object(os, "read") as read_mock:
            result = _read_source_inventory(fd)
            open_mock.assert_not_called()
            read_mock.assert_not_called()
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["code"], "source_read_limit")
        self.assertEqual(result["aggregate_bytes_read"], 0)
        self.assertEqual(len(result["entries"]), 1)
        failing = result["entries"][0]
        self.assertEqual(failing["path"], first)
        self.assertEqual(failing["code"], "source_read_limit")
        self.assertEqual(failing["filesystem_bytes"], MAX_SOURCE_BYTES + 1)
        self.assertIsNone(failing["bytes_read"])
        self.assertIsNone(failing["reference"])

    def test_inventory_count_limit_refused_before_source_reads(self):
        _, fd = self.package_dir("count_limit")
        with patch.object(source_observation, "MAX_SOURCE_FILES", 3), \
             patch.object(source_observation, "_read_source_file") as read_mock:
            result = _read_source_inventory(fd)
            read_mock.assert_not_called()
        self.assertEqual(result, {
            "status": "unavailable",
            "code": "source_read_limit",
            "entries": (),
            "aggregate_bytes_read": 0,
        })

    def test_missing_or_refused_file_after_earlier_successes_is_incomplete(self):
        first, second, third = SOURCE_FILES[:3]
        for mode in ("missing", "symlink"):
            with self.subTest(mode=mode):
                package, fd = self.package_dir(f"incomplete_{mode}")
                self.write(package, first, b"abc")
                self.write(package, second, b"defgh")
                if mode == "missing":
                    expected_code = "source_read_unavailable"
                else:
                    target = package / "target.txt"
                    target.write_bytes(b"symlink-target")
                    os.symlink(target.name, package / self.leaf(third))
                    expected_code = "source_read_symlink"
                result = _read_source_inventory(fd)
                self.assertEqual(result["status"], "unavailable")
                self.assertEqual(result["code"], expected_code)
                self.assertEqual(result["aggregate_bytes_read"], 8)
                entries = result["entries"]
                self.assertEqual(len(entries), 3)
                self.assertEqual(entries[0]["path"], first)
                self.assertEqual(entries[0]["status"], "available")
                self.assertEqual(
                    entries[0]["reference"],
                    {"bytes": 3, "sha256": hashlib.sha256(b"abc").hexdigest()},
                )
                self.assertEqual(entries[1]["path"], second)
                self.assertEqual(entries[1]["status"], "available")
                self.assertEqual(
                    entries[1]["reference"],
                    {"bytes": 5, "sha256": hashlib.sha256(b"defgh").hexdigest()},
                )
                failing = entries[2]
                self.assertEqual(failing["path"], third)
                self.assertEqual(failing["status"], "unavailable")
                self.assertEqual(failing["code"], expected_code)
                self.assertIsNone(failing["bytes_read"])
                self.assertIsNone(failing["reference"])

    def test_partial_read_failure_accounts_bytes_and_stops_without_retry(self):
        first, second, third = SOURCE_FILES[:3]
        for mode in ("io_error", "eof"):
            with self.subTest(mode=mode):
                package, fd = self.package_dir(f"partial_{mode}")
                self.write(package, first, b"abc")
                self.write(package, second, b"abcdefghij")
                self.write(package, third, b"XYZ")
                real_open = os.open
                real_read = os.read
                state = {"second_fd": None}
                opened_leaves = []
                read_counts = {}

                def capture_open(path, flags, *args, **kwargs):
                    result = real_open(path, flags, *args, **kwargs)
                    if "dir_fd" in kwargs:
                        opened_leaves.append(path)
                        if path == self.leaf(second):
                            state["second_fd"] = result
                    return result

                def controlled_read(fd, n):
                    if fd == state["second_fd"]:
                        count = read_counts.get(fd, 0) + 1
                        read_counts[fd] = count
                        if count == 1:
                            return b"abc"
                        if mode == "io_error":
                            raise OSError("secret-marker partial read failure")
                        return b""
                    return real_read(fd, n)

                with patch.object(os, "open", side_effect=capture_open), \
                     patch.object(os, "read", side_effect=controlled_read):
                    result = _read_source_inventory(fd)
                expected_code = (
                    "source_read_io_error" if mode == "io_error"
                    else "source_read_incomplete"
                )
                self.assertEqual(result["status"], "unavailable")
                self.assertEqual(result["code"], expected_code)
                self.assertEqual(result["aggregate_bytes_read"], 6)
                entries = result["entries"]
                self.assertEqual(len(entries), 2)
                self.assertEqual(entries[0]["status"], "available")
                self.assertEqual(entries[0]["bytes_read"], 3)
                self.assertEqual(
                    entries[0]["reference"],
                    {"bytes": 3, "sha256": hashlib.sha256(b"abc").hexdigest()},
                )
                failing = entries[1]
                self.assertEqual(failing["path"], second)
                self.assertEqual(failing["status"], "unavailable")
                self.assertEqual(failing["code"], expected_code)
                self.assertEqual(failing["filesystem_bytes"], 10)
                self.assertEqual(failing["bytes_read"], 3)
                self.assertIsNone(failing["reference"])
                self.assertEqual(opened_leaves, [self.leaf(first), self.leaf(second)])
                self.assertNotIn(self.leaf(third), opened_leaves)
                self.assertEqual(read_counts[state["second_fd"]], 2)
                self.assertNotIn("secret-marker", repr(result))
                self.assertNotIn(str(self.base), repr(result))

    def test_caller_descriptor_preserved_and_safe_diagnostics(self):
        first, second = SOURCE_FILES[:2]
        with self.subTest("complete inventory"):
            package, fd = self.package_dir("descriptor_success")
            for path in SOURCE_FILES:
                self.write(package, path, b"secret-marker-content:" + path.encode("ascii"))
            with patch.object(os, "close", wraps=os.close) as close_mock:
                result = _read_source_inventory(fd)
            self.assertEqual(result["status"], "available")
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertNotIn(fd, closed)
            self.assertTrue(closed)
            os.fstat(fd)
            self.assertNotIn("secret-marker", repr(result))
            self.assertNotIn(str(self.base), repr(result))

        with self.subTest("incomplete inventory"):
            package, fd = self.package_dir("descriptor_failure")
            self.write(package, first, b"secret-marker-content")
            with patch.object(os, "close", wraps=os.close) as close_mock:
                result = _read_source_inventory(fd)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_unavailable")
            self.assertEqual(len(result["entries"]), 2)
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertNotIn(fd, closed)
            self.assertTrue(closed)
            os.fstat(fd)
            self.assertNotIn("secret-marker", repr(result))
            self.assertNotIn(str(self.base), repr(result))


if __name__ == "__main__":
    unittest.main()
