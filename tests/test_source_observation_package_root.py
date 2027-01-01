"""Focused I02.b.1 tests for internal package-root validation and opening."""
from __future__ import annotations

import os
from pathlib import Path
import stat
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from sentinel.source_observation import (
    _PACKAGE_ROOT_CHANGED,
    _PACKAGE_ROOT_INVALID_INPUT,
    _PACKAGE_ROOT_IO_ERROR,
    _PACKAGE_ROOT_MAX_BYTES,
    _PACKAGE_ROOT_MAX_COMPONENTS,
    _PACKAGE_ROOT_NOT_DIRECTORY,
    _PACKAGE_ROOT_SYMLINK,
    _PACKAGE_ROOT_UNAVAILABLE,
    _PACKAGE_ROOT_UNSUPPORTED,
    _open_package_root,
)


class PackageRootValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.package = self.base / "sentinel"
        self.package.mkdir()

    def candidate(self, *parts):
        return str(self.base.joinpath(*parts))

    def test_successful_open_returns_owned_directory_descriptor(self):
        nested = self.base / "a" / "b" / "sentinel"
        nested.mkdir(parents=True)
        result = _open_package_root(str(nested))
        fd, code = result
        self.assertIsNone(code)
        self.assertIsInstance(fd, int)
        self.assertGreaterEqual(fd, 0)
        try:
            opened = os.fstat(fd)
            expected = os.stat(nested, follow_symlinks=False)
            self.assertTrue(stat.S_ISDIR(opened.st_mode))
            self.assertEqual(opened.st_dev, expected.st_dev)
            self.assertEqual(opened.st_ino, expected.st_ino)
            self.assertEqual(opened.st_mode, expected.st_mode)
        finally:
            os.close(fd)
        with self.assertRaises(OSError):
            os.fstat(fd)

    def test_invalid_input_types_malformed_paths_and_bounds_rejected(self):
        class StringSubclass(str):
            pass

        invalid_inputs = (
            None,
            123,
            b"/tmp/sentinel",
            Path("/tmp/sentinel"),
            [],
            StringSubclass("/tmp/sentinel"),
        )
        malformed = (
            "",
            "sentinel",
            "relative/sentinel",
            "./sentinel",
            "~/sentinel",
            "/",
            "/tmp/sentinel/",
            "/tmp//sentinel",
            "//tmp/sentinel",
            "/tmp/./sentinel",
            "/tmp/../sentinel",
            "/tmp/sentinel/..",
            "/tmp/not-sentinel",
            "/tmp/Sentinel",
            "/tmp/sentinel\x00",
            "/tmp/sentinel\n",
            "/tmp/foo\\bar/sentinel",
            "C:\\tmp\\sentinel",
            "\\\\server\\share\\sentinel",
            "/tmp/sentinel ",
        )
        too_long = "/" + "a" * _PACKAGE_ROOT_MAX_BYTES + "/sentinel"
        too_many = "/" + "/".join(
            ["a"] * _PACKAGE_ROOT_MAX_COMPONENTS + ["sentinel"]
        )
        multibyte_too_long = "/" + "\u00e9" * (_PACKAGE_ROOT_MAX_BYTES // 2) + "/sentinel"
        with patch.object(os, "open") as open_mock, \
             patch.object(os, "stat") as stat_mock:
            for candidate in (
                *invalid_inputs,
                *malformed,
                too_long,
                too_many,
                multibyte_too_long,
            ):
                with self.subTest(candidate=candidate):
                    result = _open_package_root(candidate)
                    self.assertEqual(result, (None, _PACKAGE_ROOT_INVALID_INPUT))
            open_mock.assert_not_called()
            stat_mock.assert_not_called()

    def test_missing_and_non_directory_components_rejected(self):
        self.base.joinpath("parent").mkdir()
        self.assertEqual(
            _open_package_root(self.candidate("parent", "sentinel")),
            (None, _PACKAGE_ROOT_UNAVAILABLE),
        )
        self.assertEqual(
            _open_package_root(self.candidate("missing", "sentinel")),
            (None, _PACKAGE_ROOT_UNAVAILABLE),
        )
        self.base.joinpath("file").write_bytes(b"not a directory")
        self.assertEqual(
            _open_package_root(self.candidate("file", "sentinel")),
            (None, _PACKAGE_ROOT_NOT_DIRECTORY),
        )
        self.base.joinpath("parent2").mkdir()
        self.base.joinpath("parent2", "sentinel").write_bytes(b"not a directory")
        self.assertEqual(
            _open_package_root(self.candidate("parent2", "sentinel")),
            (None, _PACKAGE_ROOT_NOT_DIRECTORY),
        )

    def test_final_and_intermediate_symlinks_rejected(self):
        self.package.rmdir()
        self.base.joinpath("real_sentinel").mkdir()
        os.symlink("real_sentinel", self.base / "sentinel")
        self.assertEqual(
            _open_package_root(self.candidate("sentinel")),
            (None, _PACKAGE_ROOT_SYMLINK),
        )
        self.base.joinpath("real_parent", "sentinel").mkdir(parents=True)
        os.symlink("real_parent", self.base / "link_parent")
        self.assertEqual(
            _open_package_root(self.candidate("link_parent", "sentinel")),
            (None, _PACKAGE_ROOT_SYMLINK),
        )
        self.base.joinpath("dangling_parent").mkdir()
        os.symlink("missing_target", self.base / "dangling_parent" / "sentinel")
        self.assertEqual(
            _open_package_root(self.candidate("dangling_parent", "sentinel")),
            (None, _PACKAGE_ROOT_SYMLINK),
        )

    def test_deterministic_directory_replacement_during_open_or_verification(self):
        real_open = os.open

        with self.subTest("replace final directory before open"):
            target = self.base / "sentinel"
            replacement = self.base / "sentinel_new"
            old = self.base / "sentinel_old"
            replacement.mkdir()

            def replace_before_open(path, flags, *args, **kwargs):
                if path == "sentinel" and "dir_fd" in kwargs:
                    os.rename(target, old)
                    os.rename(replacement, target)
                return real_open(path, flags, *args, **kwargs)

            with patch.object(os, "open", side_effect=replace_before_open):
                result = _open_package_root(str(target))
            self.assertEqual(result, (None, _PACKAGE_ROOT_CHANGED))

        with self.subTest("replace final directory after open"):
            parent = self.base / "after"
            parent.mkdir()
            target = parent / "sentinel"
            replacement = parent / "sentinel_new"
            old = parent / "sentinel_old"
            target.mkdir()
            replacement.mkdir()

            def replace_after_open(path, flags, *args, **kwargs):
                fd = real_open(path, flags, *args, **kwargs)
                if path == "sentinel" and "dir_fd" in kwargs:
                    os.rename(target, old)
                    os.rename(replacement, target)
                return fd

            with patch.object(os, "open", side_effect=replace_after_open):
                result = _open_package_root(str(target))
            self.assertEqual(result, (None, _PACKAGE_ROOT_CHANGED))

        with self.subTest("replace intermediate directory after open"):
            mid = self.base / "mid"
            mid_new = self.base / "mid_new"
            mid_old = self.base / "mid_old"
            mid.joinpath("sentinel").mkdir(parents=True)
            mid_new.joinpath("sentinel").mkdir(parents=True)

            def replace_mid_after_open(path, flags, *args, **kwargs):
                fd = real_open(path, flags, *args, **kwargs)
                if path == "mid" and "dir_fd" in kwargs:
                    os.rename(mid, mid_old)
                    os.rename(mid_new, mid)
                return fd

            with patch.object(os, "open", side_effect=replace_mid_after_open):
                result = _open_package_root(str(mid / "sentinel"))
            self.assertEqual(result, (None, _PACKAGE_ROOT_CHANGED))

    def test_unsupported_capabilities_refused(self):
        candidate = str(self.package)
        with self.subTest("descriptor-relative support absent"):
            with patch.object(os, "supports_dir_fd", set()), \
                 patch.object(os, "open") as open_mock, \
                 patch.object(os, "stat") as stat_mock:
                self.assertEqual(
                    _open_package_root(candidate),
                    (None, _PACKAGE_ROOT_UNSUPPORTED),
                )
                open_mock.assert_not_called()
                stat_mock.assert_not_called()
        with self.subTest("O_DIRECTORY absent"):
            with patch.object(os, "O_DIRECTORY", 0), \
                 patch.object(os, "open") as open_mock, \
                 patch.object(os, "stat") as stat_mock:
                self.assertEqual(
                    _open_package_root(candidate),
                    (None, _PACKAGE_ROOT_UNSUPPORTED),
                )
                open_mock.assert_not_called()
                stat_mock.assert_not_called()
        with self.subTest("follow-symlinks support absent"):
            with patch.object(os, "supports_follow_symlinks", set()), \
                 patch.object(os, "open") as open_mock, \
                 patch.object(os, "stat") as stat_mock:
                self.assertEqual(
                    _open_package_root(candidate),
                    (None, _PACKAGE_ROOT_UNSUPPORTED),
                )
                open_mock.assert_not_called()
                stat_mock.assert_not_called()

    def test_injected_filesystem_errors_and_safe_diagnostics(self):
        candidate = str(self.package)
        components = candidate[1:].split("/")
        real_open = os.open
        real_stat = os.stat
        real_fstat = os.fstat

        def assert_safe(result, expected_code):
            self.assertEqual(result, (None, expected_code))
            self.assertNotIn("secret-marker", repr(result))
            self.assertNotIn(str(self.base), repr(result))

        with self.subTest("root open PermissionError"):
            with patch.object(
                os, "open", side_effect=PermissionError("secret-marker root open")
            ):
                result = _open_package_root(candidate)
            assert_safe(result, _PACKAGE_ROOT_IO_ERROR)

        with self.subTest("component pre-stat PermissionError"):
            with patch.object(
                os, "stat", side_effect=PermissionError("secret-marker stat")
            ):
                result = _open_package_root(candidate)
            assert_safe(result, _PACKAGE_ROOT_IO_ERROR)

        with self.subTest("component open PermissionError"):
            def open_component_fails(path, flags, *args, **kwargs):
                if path == "/" and "dir_fd" not in kwargs:
                    return real_open(path, flags, *args, **kwargs)
                raise PermissionError("secret-marker component open")

            with patch.object(os, "open", side_effect=open_component_fails):
                result = _open_package_root(candidate)
            assert_safe(result, _PACKAGE_ROOT_IO_ERROR)

        with self.subTest("final fstat PermissionError with cleanup"):
            opened = []
            fstat_calls = {"count": 0}
            final_fstat_call = len(components) + 1

            def capture_open(*args, **kwargs):
                fd = real_open(*args, **kwargs)
                opened.append(fd)
                return fd

            def fstat_fails_final(fd):
                fstat_calls["count"] += 1
                if fstat_calls["count"] == final_fstat_call:
                    raise PermissionError("secret-marker final fstat")
                return real_fstat(fd)

            with patch.object(os, "open", side_effect=capture_open), \
                 patch.object(os, "fstat", side_effect=fstat_fails_final), \
                 patch.object(os, "close", wraps=os.close) as close_mock:
                result = _open_package_root(candidate)
            assert_safe(result, _PACKAGE_ROOT_IO_ERROR)
            closed = [call.args[0] for call in close_mock.call_args_list if call.args]
            self.assertEqual(set(opened), set(closed))

        with self.subTest("final entry recheck PermissionError"):
            total_stat_calls = 2 * len(components)
            stat_calls = {"count": 0}

            def stat_fails_final_recheck(*args, **kwargs):
                stat_calls["count"] += 1
                if stat_calls["count"] == total_stat_calls:
                    raise PermissionError("secret-marker final recheck")
                return real_stat(*args, **kwargs)

            with patch.object(os, "stat", side_effect=stat_fails_final_recheck):
                result = _open_package_root(candidate)
            assert_safe(result, _PACKAGE_ROOT_IO_ERROR)

    def test_descriptor_ownership_and_cleanup_on_success_and_failure(self):
        real_open = os.open
        real_close = os.close
        with self.subTest("successful nested open"):
            nested = self.base / "a" / "b" / "sentinel"
            nested.mkdir(parents=True)
            events = []

            def capture_open(*args, **kwargs):
                fd = real_open(*args, **kwargs)
                events.append(("open", fd))
                return fd

            def capture_close(fd):
                events.append(("close", fd))
                return real_close(fd)

            with patch.object(os, "open", side_effect=capture_open), \
                 patch.object(os, "close", side_effect=capture_close):
                fd, code = _open_package_root(str(nested))
            self.assertIsNone(code)
            self.assertIsInstance(fd, int)
            active = set()
            for action, event_fd in events:
                if action == "open":
                    active.add(event_fd)
                else:
                    active.remove(event_fd)
            self.assertEqual(active, {fd})
            os.fstat(fd)
            os.close(fd)

        with self.subTest("unsuccessful open cleanup"):
            self.base.joinpath("a").mkdir(exist_ok=True)
            events = []

            def capture_open(*args, **kwargs):
                fd = real_open(*args, **kwargs)
                events.append(("open", fd))
                return fd

            def capture_close(fd):
                events.append(("close", fd))
                return real_close(fd)

            with patch.object(os, "open", side_effect=capture_open), \
                 patch.object(os, "close", side_effect=capture_close):
                result = _open_package_root(self.candidate("a", "sentinel"))
            self.assertEqual(result, (None, _PACKAGE_ROOT_UNAVAILABLE))
            active = set()
            for action, event_fd in events:
                if action == "open":
                    active.add(event_fd)
                else:
                    active.remove(event_fd)
            self.assertEqual(active, set())


if __name__ == "__main__":
    unittest.main()
