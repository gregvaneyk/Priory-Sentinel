"""Focused I02.a tests for the bounded single-source-file reader."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from sentinel.source_observation import (
    MAX_SOURCE_BYTES,
    MAX_TOTAL_SOURCE_BYTES,
    _read_source_file,
)

VALID_PATH = "sentinel/adapters.py"
EMPTY_PATH = "sentinel/__init__.py"
OTHER_PATH = "sentinel/bridge.py"


class SourceObservationReadTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.package_dir = Path(self.temp.name) / "package"
        self.package_dir.mkdir()
        self.package_fd = os.open(self.package_dir, os.O_RDONLY)
        self.addCleanup(os.close, self.package_fd)

    def write(self, leaf, data):
        (self.package_dir / leaf).write_bytes(data)

    def read(self, path, remaining_bytes=MAX_TOTAL_SOURCE_BYTES):
        return _read_source_file(self.package_fd, path, remaining_bytes)

    def test_exact_digest_and_byte_counts_for_ordinary_and_empty_files(self):
        content = b"synthetic-source\n"
        self.write("adapters.py", content)
        result = self.read(VALID_PATH)
        self.assertEqual(
            result,
            {
                "path": VALID_PATH,
                "status": "available",
                "code": None,
                "filesystem_bytes": len(content),
                "bytes_read": len(content),
                "reference": {
                    "bytes": len(content),
                    "sha256": hashlib.sha256(content).hexdigest(),
                },
            },
        )
        self.write("__init__.py", b"")
        empty = self.read(EMPTY_PATH)
        self.assertEqual(
            empty,
            {
                "path": EMPTY_PATH,
                "status": "available",
                "code": None,
                "filesystem_bytes": 0,
                "bytes_read": 0,
                "reference": {"bytes": 0, "sha256": hashlib.sha256(b"").hexdigest()},
            },
        )

    def test_exact_and_overflow_bounds_refuse_before_reading(self):
        content = b"x" * MAX_SOURCE_BYTES
        self.write("adapters.py", content)
        exact = self.read(VALID_PATH)
        self.assertEqual(exact["status"], "available")
        self.assertEqual(exact["bytes_read"], MAX_SOURCE_BYTES)
        self.assertEqual(exact["reference"]["bytes"], MAX_SOURCE_BYTES)

        self.write("adapters.py", content + b"x")
        with patch.object(os, "read") as read_mock:
            overflow = self.read(VALID_PATH)
        self.assertEqual(overflow["status"], "unavailable")
        self.assertEqual(overflow["code"], "source_read_limit")
        self.assertEqual(overflow["filesystem_bytes"], MAX_SOURCE_BYTES + 1)
        self.assertIsNone(overflow["bytes_read"])
        self.assertIsNone(overflow["reference"])
        read_mock.assert_not_called()

        self.write("bridge.py", b"12345")
        with patch.object(os, "read") as read_mock:
            over_budget = self.read(OTHER_PATH, 4)
        self.assertEqual(over_budget["code"], "source_read_limit")
        self.assertEqual(over_budget["filesystem_bytes"], 5)
        self.assertIsNone(over_budget["bytes_read"])
        self.assertIsNone(over_budget["reference"])
        read_mock.assert_not_called()
        exact_budget = self.read(OTHER_PATH, 5)
        self.assertEqual(exact_budget["status"], "available")
        self.assertEqual(exact_budget["bytes_read"], 5)

        self.write("__init__.py", b"")
        empty_zero = self.read(EMPTY_PATH, 0)
        self.assertEqual(empty_zero["status"], "available")
        self.assertEqual(
            empty_zero["reference"], {"bytes": 0, "sha256": hashlib.sha256(b"").hexdigest()}
        )
        with patch.object(os, "read") as read_mock:
            nonempty_zero = self.read(OTHER_PATH, 0)
        self.assertEqual(nonempty_zero["code"], "source_read_limit")
        read_mock.assert_not_called()

    def test_invalid_paths_arguments_descriptors_and_budgets(self):
        invalid_paths = (
            "/synthetic/outside.py",
            "sentinel/../sentinel/adapters.py",
            "sentinel/not-real.py",
            "sentinel/adapters.py/..",
            "",
            None,
            123,
            b"sentinel/adapters.py",
        )
        with patch.object(os, "read") as read_mock:
            for path in invalid_paths:
                with self.subTest(path=path):
                    result = _read_source_file(
                        self.package_fd, path, MAX_TOTAL_SOURCE_BYTES
                    )
                    self.assertEqual(result["status"], "unavailable")
                    self.assertEqual(result["code"], "source_read_invalid_input")
                    self.assertIsNone(result["path"])
                    self.assertIsNone(result["filesystem_bytes"])
                    self.assertIsNone(result["bytes_read"])
                    self.assertIsNone(result["reference"])
            for package_fd in (True, None, "fd", -1, 10**100):
                with self.subTest(package_fd=package_fd):
                    result = _read_source_file(
                        package_fd, VALID_PATH, MAX_TOTAL_SOURCE_BYTES
                    )
                    self.assertEqual(result["code"], "source_read_invalid_input")
            for budget in (
                True,
                False,
                -1,
                MAX_TOTAL_SOURCE_BYTES + 1,
                1.5,
                "1",
                None,
            ):
                with self.subTest(budget=budget):
                    result = _read_source_file(self.package_fd, VALID_PATH, budget)
                    self.assertEqual(result["code"], "source_read_invalid_input")
            closed_fd = os.open(self.package_dir, os.O_RDONLY)
            os.close(closed_fd)
            result = _read_source_file(
                closed_fd, VALID_PATH, MAX_TOTAL_SOURCE_BYTES
            )
            self.assertEqual(result["code"], "source_read_invalid_input")
            regular = self.package_dir / "regular.txt"
            regular.write_bytes(b"not a directory")
            regular_fd = os.open(regular, os.O_RDONLY)
            try:
                result = _read_source_file(
                    regular_fd, VALID_PATH, MAX_TOTAL_SOURCE_BYTES
                )
                self.assertEqual(result["code"], "source_read_invalid_input")
            finally:
                os.close(regular_fd)
            read_mock.assert_not_called()

    def test_missing_symlink_directory_and_fifo_refused(self):
        with patch.object(os, "read") as read_mock:
            missing = self.read(VALID_PATH)
            self.assertEqual(missing["status"], "unavailable")
            self.assertEqual(missing["code"], "source_read_unavailable")
            self.assertIsNone(missing["filesystem_bytes"])
            self.assertIsNone(missing["bytes_read"])
            self.assertIsNone(missing["reference"])

            target = self.package_dir / "target.txt"
            target.write_bytes(b"target")
            os.symlink(target.name, self.package_dir / "adapters.py")
            link = self.read(VALID_PATH)
            self.assertEqual(link["code"], "source_read_symlink")
            self.assertIsNone(link["reference"])
            os.unlink(self.package_dir / "adapters.py")

            (self.package_dir / "adapters.py").mkdir()
            directory = self.read(VALID_PATH)
            self.assertEqual(directory["code"], "source_read_not_regular")
            self.assertIsNone(directory["reference"])
            os.rmdir(self.package_dir / "adapters.py")

            os.mkfifo(self.package_dir / "adapters.py")
            fifo = self.read(VALID_PATH)
            self.assertEqual(fifo["code"], "source_read_not_regular")
            self.assertIsNone(fifo["reference"])
        read_mock.assert_not_called()

    def test_file_replacement_between_stat_and_open_detected(self):
        self.write("adapters.py", b"original")
        replacement = self.package_dir / "replacement.tmp"
        replacement.write_bytes(b"replacement")
        real_open = os.open

        def open_and_replace(path, flags, *args, **kwargs):
            if path == "adapters.py" and kwargs.get("dir_fd") == self.package_fd:
                os.replace(replacement, self.package_dir / "adapters.py")
            return real_open(path, flags, *args, **kwargs)

        with patch.object(os, "open", side_effect=open_and_replace):
            result = self.read(VALID_PATH)
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["code"], "source_read_changed")
        self.assertEqual(result["filesystem_bytes"], len(b"original"))
        self.assertIsNone(result["bytes_read"])
        self.assertIsNone(result["reference"])

    def test_modification_during_read_and_directory_entry_replacement_detected(self):
        self.write("adapters.py", b"A" * 64)
        target = self.package_dir / "adapters.py"
        real_read = os.read
        calls = {"count": 0}

        def read_and_modify(fd, n):
            data = real_read(fd, n)
            if calls["count"] == 0:
                calls["count"] += 1
                with open(target, "ab") as stream:
                    stream.write(b"B")
            return data

        with patch.object(os, "read", side_effect=read_and_modify):
            modified = self.read(VALID_PATH)
        self.assertEqual(modified["status"], "unavailable")
        self.assertEqual(modified["code"], "source_read_changed")
        self.assertEqual(modified["filesystem_bytes"], 64)
        self.assertEqual(modified["bytes_read"], 64)
        self.assertIsNone(modified["reference"])

        self.write("bridge.py", b"C" * 32)
        target = self.package_dir / "bridge.py"
        replacement = self.package_dir / "replacement.tmp"
        replacement.write_bytes(b"D" * 32)

        def read_and_replace(fd, n):
            data = real_read(fd, n)
            if data:
                os.replace(replacement, target)
            return data

        with patch.object(os, "read", side_effect=read_and_replace):
            replaced = self.read(OTHER_PATH)
        self.assertEqual(replaced["status"], "unavailable")
        self.assertEqual(replaced["code"], "source_read_changed")
        self.assertEqual(replaced["filesystem_bytes"], 32)
        self.assertEqual(replaced["bytes_read"], 32)
        self.assertIsNone(replaced["reference"])

    def test_short_reads_io_failures_partial_counts_and_descriptor_cleanup(self):
        content = b"abcdefghij"
        self.write("adapters.py", content)
        with patch.object(os, "read", side_effect=[b"abc", b"def", b"ghij"]):
            short_ok = self.read(VALID_PATH)
        self.assertEqual(short_ok["status"], "available")
        self.assertEqual(short_ok["bytes_read"], 10)
        self.assertEqual(
            short_ok["reference"],
            {"bytes": 10, "sha256": hashlib.sha256(content).hexdigest()},
        )

        with patch.object(os, "read", side_effect=[b"abc", b""]):
            incomplete = self.read(VALID_PATH)
        self.assertEqual(incomplete["status"], "unavailable")
        self.assertEqual(incomplete["code"], "source_read_incomplete")
        self.assertEqual(incomplete["filesystem_bytes"], 10)
        self.assertEqual(incomplete["bytes_read"], 3)
        self.assertIsNone(incomplete["reference"])

        real_open = os.open
        opened = []

        def capture_open(*args, **kwargs):
            fd = real_open(*args, **kwargs)
            opened.append(fd)
            return fd

        with patch.object(os, "open", side_effect=capture_open), \
             patch.object(
                 os, "read",
                 side_effect=[b"abc", OSError("secret-marker synthetic failure")],
             ), \
             patch.object(os, "close", wraps=os.close) as close_mock:
            io_failed = self.read(VALID_PATH)
        self.assertEqual(io_failed["status"], "unavailable")
        self.assertEqual(io_failed["code"], "source_read_io_error")
        self.assertEqual(io_failed["filesystem_bytes"], 10)
        self.assertEqual(io_failed["bytes_read"], 3)
        self.assertIsNone(io_failed["reference"])
        self.assertNotIn("secret-marker", repr(io_failed))
        self.assertNotIn(str(self.package_dir), repr(io_failed))
        self.assertEqual(len(opened), 1)
        closed = [call.args[0] for call in close_mock.call_args_list if call.args]
        self.assertIn(opened[0], closed)
        self.assertNotIn(self.package_fd, closed)
        os.fstat(self.package_fd)

    def test_unsupported_capability_and_caller_directory_descriptor_preserved(self):
        self.write("adapters.py", b"data")
        with patch.object(os, "close", wraps=os.close) as close_mock:
            result = self.read(VALID_PATH)
        self.assertEqual(result["status"], "available")
        closed = [call.args[0] for call in close_mock.call_args_list if call.args]
        self.assertNotIn(self.package_fd, closed)
        self.assertTrue(closed)
        os.fstat(self.package_fd)

        with patch.object(os, "supports_dir_fd", set()):
            unsupported = self.read(VALID_PATH)
        self.assertEqual(unsupported["status"], "unavailable")
        self.assertEqual(unsupported["code"], "source_read_unsupported")
        self.assertIsNone(unsupported["filesystem_bytes"])
        self.assertIsNone(unsupported["bytes_read"])
        self.assertIsNone(unsupported["reference"])
        os.fstat(self.package_fd)

    def test_truncation_followed_by_eof_is_classified_as_changed(self):
        self.write("adapters.py", b"A" * (2 * 65_536))
        target = self.package_dir / "adapters.py"
        real_read = os.read
        calls = {"count": 0}

        def read_and_truncate(fd, n):
            data = real_read(fd, n)
            if calls["count"] == 0:
                calls["count"] += 1
                os.truncate(target, 65_536)
            return data

        with patch.object(os, "read", side_effect=read_and_truncate), \
             patch.object(os, "stat", wraps=os.stat) as stat_mock:
            result = self.read(VALID_PATH)
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["code"], "source_read_changed")
        self.assertEqual(result["filesystem_bytes"], 131_072)
        self.assertEqual(result["bytes_read"], 65_536)
        self.assertIsNone(result["reference"])
        self.assertGreaterEqual(stat_mock.call_count, 2)

    def test_modification_then_read_error_and_unchanged_metadata_controls(self):
        content = b"abcdefghij"
        self.write("adapters.py", content)
        target = self.package_dir / "adapters.py"

        with self.subTest("unchanged metadata with read error"):
            with patch.object(
                os, "read",
                side_effect=[b"abc", OSError("secret-marker read failure")],
            ):
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_io_error")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 3)
            self.assertIsNone(result["reference"])

        with self.subTest("unchanged metadata with early EOF"):
            with patch.object(os, "read", side_effect=[b"abc", b""]):
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_incomplete")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 3)
            self.assertIsNone(result["reference"])

        with self.subTest("modification followed by read error"):
            calls = {"count": 0}

            def read_error_after_modification(fd, n):
                if calls["count"] == 0:
                    calls["count"] += 1
                    return b"abc"
                with open(target, "ab") as stream:
                    stream.write(b"B")
                raise OSError("secret-marker read failure after modification")

            with patch.object(
                os, "read", side_effect=read_error_after_modification
            ):
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_changed")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 3)
            self.assertIsNone(result["reference"])
            self.assertNotIn("secret-marker", repr(result))

    def test_final_metadata_inspection_failure_unsupported_and_disappearance(self):
        content = b"abcdefghij"
        self.write("adapters.py", content)
        target = self.package_dir / "adapters.py"
        real_fstat = os.fstat
        real_stat = os.stat
        real_read = os.read

        def final_fstat_raises(error):
            calls = {"count": 0}

            def side_effect(fd):
                calls["count"] += 1
                if calls["count"] < 3:
                    return real_fstat(fd)
                raise error

            return side_effect

        with self.subTest("ordinary final fstat I/O failure"):
            self.write("adapters.py", content)
            with patch.object(
                os, "fstat",
                side_effect=final_fstat_raises(
                    PermissionError("secret-marker final fstat")
                ),
            ), patch.object(os, "close", wraps=os.close) as close_mock:
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_io_error")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 10)
            self.assertIsNone(result["reference"])
            self.assertNotIn("secret-marker", repr(result))
            self.assertNotIn(str(self.package_dir), repr(result))
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertEqual(len(closed), 1)
            self.assertNotIn(self.package_fd, closed)
            os.fstat(self.package_fd)

        with self.subTest("final fstat failure with entry change established"):
            self.write("adapters.py", content)

            def read_and_modify(fd, n):
                data = real_read(fd, n)
                if data:
                    with open(target, "ab") as stream:
                        stream.write(b"B")
                return data

            with patch.object(
                os, "fstat",
                side_effect=final_fstat_raises(
                    PermissionError("secret-marker final fstat")
                ),
            ), patch.object(os, "read", side_effect=read_and_modify):
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_changed")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 10)
            self.assertIsNone(result["reference"])

        with self.subTest("unsupported final fstat verification"):
            self.write("adapters.py", content)
            with patch.object(
                os, "fstat",
                side_effect=final_fstat_raises(
                    NotImplementedError("secret-marker unsupported fstat")
                ),
            ), patch.object(os, "close", wraps=os.close) as close_mock:
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_unsupported")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 10)
            self.assertIsNone(result["reference"])
            self.assertNotIn("secret-marker", repr(result))
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertEqual(len(closed), 1)
            self.assertNotIn(self.package_fd, closed)
            os.fstat(self.package_fd)

        with self.subTest("unsupported final entry stat verification"):
            self.write("adapters.py", content)
            stat_calls = {"count": 0}

            def final_stat_unsupported(*args, **kwargs):
                stat_calls["count"] += 1
                if stat_calls["count"] == 1:
                    return real_stat(*args, **kwargs)
                raise NotImplementedError("secret-marker unsupported stat")

            with patch.object(
                os, "stat", side_effect=final_stat_unsupported
            ), patch.object(os, "close", wraps=os.close) as close_mock:
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_unsupported")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 10)
            self.assertIsNone(result["reference"])
            self.assertNotIn("secret-marker", repr(result))
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertEqual(len(closed), 1)
            self.assertNotIn(self.package_fd, closed)
            os.fstat(self.package_fd)

        with self.subTest("directory entry disappearance"):
            self.write("adapters.py", content)

            def read_then_unlink(fd, n):
                data = real_read(fd, n)
                if data:
                    os.unlink(target)
                return data

            with patch.object(
                os, "read", side_effect=read_then_unlink
            ), patch.object(os, "close", wraps=os.close) as close_mock:
                result = self.read(VALID_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_changed")
            self.assertEqual(result["filesystem_bytes"], 10)
            self.assertEqual(result["bytes_read"], 10)
            self.assertIsNone(result["reference"])
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertEqual(len(closed), 1)
            self.assertNotIn(self.package_fd, closed)
            os.fstat(self.package_fd)

        with self.subTest("empty file final metadata inspection failure"):
            self.write("__init__.py", b"")
            with patch.object(
                os, "fstat",
                side_effect=final_fstat_raises(
                    PermissionError("secret-marker empty final fstat")
                ),
            ), patch.object(os, "close", wraps=os.close) as close_mock:
                result = self.read(EMPTY_PATH)
            self.assertEqual(result["status"], "unavailable")
            self.assertEqual(result["code"], "source_read_io_error")
            self.assertEqual(result["filesystem_bytes"], 0)
            self.assertEqual(result["bytes_read"], 0)
            self.assertIsNone(result["reference"])
            self.assertNotIn("secret-marker", repr(result))
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertEqual(len(closed), 1)
            self.assertNotIn(self.package_fd, closed)
            os.fstat(self.package_fd)


if __name__ == "__main__":
    unittest.main()
