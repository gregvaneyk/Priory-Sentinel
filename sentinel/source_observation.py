"""Static source-observation profile and private bounded source-file reader.

The profile constants are an explicit, standalone, frozen literal inventory and
bound declaration. The private ``_read_source_file`` helper performs one bounded,
descriptor-relative read for an already-open trusted package directory. It does
not inspect the module registry, import Sentinel modules, resolve a package root,
wrap the assessor or expose a public observation/result API. The profile is
separate from the 23/25-module producer-build declaration layouts.
"""

import errno
import hashlib
import os
import stat

SOURCE_PROFILE = "sentinel-python-source-observation-0.0.11-v1"

SOURCE_FILES = (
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

MAX_SOURCE_FILES = 64
MAX_SOURCE_BYTES = 1_048_576
MAX_TOTAL_SOURCE_BYTES = 4_194_304
MAX_REGISTRY_ENTRIES = 8_192
MAX_RELEVANT_REGISTRY_ENTRIES = 64

_READ_CHUNK_BYTES = 65_536
_OS_OPEN = os.open
_OS_STAT = os.stat


def _read_result(path, status, code, filesystem_bytes=None, bytes_read=None,
                 reference=None):
    return {
        "path": path,
        "status": status,
        "code": code,
        "filesystem_bytes": filesystem_bytes,
        "bytes_read": bytes_read,
        "reference": reference,
    }


def _same_source_metadata(before, after):
    return (
        before.st_dev == after.st_dev
        and before.st_ino == after.st_ino
        and before.st_mode == after.st_mode
        and before.st_size == after.st_size
        and before.st_mtime_ns == after.st_mtime_ns
        and before.st_ctime_ns == after.st_ctime_ns
    )


def _descriptor_relative_reads_supported():
    if not getattr(os, "O_NOFOLLOW", 0) or not getattr(os, "O_NONBLOCK", 0):
        return False
    supports_dir_fd = getattr(os, "supports_dir_fd", ())
    supports_follow = getattr(os, "supports_follow_symlinks", ())
    return (
        _OS_OPEN in supports_dir_fd
        and _OS_STAT in supports_dir_fd
        and _OS_STAT in supports_follow
    )


def _read_source_contents(fd, before):
    hasher = hashlib.sha256()
    bytes_read = 0
    size = before.st_size
    try:
        while bytes_read < size:
            request = min(_READ_CHUNK_BYTES, size - bytes_read)
            data = os.read(fd, request)
            if not data:
                return bytes_read, "source_read_incomplete", None
            if len(data) > request:
                return bytes_read, "source_read_io_error", None
            hasher.update(data)
            bytes_read += len(data)
    except NotImplementedError:
        return bytes_read, "source_read_unsupported", None
    except OSError:
        return bytes_read, "source_read_io_error", None
    return bytes_read, None, hasher.hexdigest()


def _verify_post_read_metadata(fd, package_fd, leaf, before):
    changed = False
    unsupported = False
    inspection_error = False
    try:
        opened_after = os.fstat(fd)
    except NotImplementedError:
        unsupported = True
    except OSError:
        inspection_error = True
    else:
        if not _same_source_metadata(before, opened_after):
            changed = True
    try:
        entry_after = os.stat(leaf, dir_fd=package_fd, follow_symlinks=False)
    except NotImplementedError:
        unsupported = True
    except OSError as exc:
        if exc.errno in (errno.ENOENT, errno.ENOTDIR):
            changed = True
        elif exc.errno in (errno.EOPNOTSUPP, getattr(errno, "ENOTSUP", errno.EOPNOTSUPP)):
            unsupported = True
        else:
            inspection_error = True
    else:
        if not _same_source_metadata(before, entry_after):
            changed = True
    return changed, unsupported, inspection_error


def _read_source_file(package_fd, path, remaining_bytes):
    if type(path) is not str or path not in SOURCE_FILES:
        return _read_result(None, "unavailable", "source_read_invalid_input")
    if type(package_fd) is not int or package_fd < 0:
        return _read_result(path, "unavailable", "source_read_invalid_input")
    if (type(remaining_bytes) is not int
            or not 0 <= remaining_bytes <= MAX_TOTAL_SOURCE_BYTES):
        return _read_result(path, "unavailable", "source_read_invalid_input")
    try:
        package_stat = os.fstat(package_fd)
    except (OSError, OverflowError):
        return _read_result(path, "unavailable", "source_read_invalid_input")
    if not stat.S_ISDIR(package_stat.st_mode):
        return _read_result(path, "unavailable", "source_read_invalid_input")
    if not _descriptor_relative_reads_supported():
        return _read_result(path, "unavailable", "source_read_unsupported")

    # Every validated SOURCE_FILES member is a flat package-relative leaf; open
    # only that leaf relative to the trusted package-directory descriptor.
    leaf = path[len("sentinel/"):]
    try:
        before = os.stat(leaf, dir_fd=package_fd, follow_symlinks=False)
    except NotImplementedError:
        return _read_result(path, "unavailable", "source_read_unsupported")
    except OSError as exc:
        if exc.errno in (errno.EOPNOTSUPP, getattr(errno, "ENOTSUP", errno.EOPNOTSUPP)):
            return _read_result(path, "unavailable", "source_read_unsupported")
        if exc.errno in (errno.ENOENT, errno.ENOTDIR):
            return _read_result(path, "unavailable", "source_read_unavailable")
        return _read_result(path, "unavailable", "source_read_io_error")
    filesystem_bytes = before.st_size
    if stat.S_ISLNK(before.st_mode):
        return _read_result(
            path, "unavailable", "source_read_symlink",
            filesystem_bytes=filesystem_bytes,
        )
    if not stat.S_ISREG(before.st_mode):
        return _read_result(
            path, "unavailable", "source_read_not_regular",
            filesystem_bytes=filesystem_bytes,
        )
    limit = min(MAX_SOURCE_BYTES, remaining_bytes)
    if before.st_size > limit:
        return _read_result(
            path, "unavailable", "source_read_limit",
            filesystem_bytes=filesystem_bytes,
        )

    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    try:
        fd = os.open(leaf, flags, dir_fd=package_fd)
    except NotImplementedError:
        return _read_result(
            path, "unavailable", "source_read_unsupported",
            filesystem_bytes=filesystem_bytes,
        )
    except OSError as exc:
        if exc.errno in (errno.EOPNOTSUPP, getattr(errno, "ENOTSUP", errno.EOPNOTSUPP)):
            return _read_result(
                path, "unavailable", "source_read_unsupported",
                filesystem_bytes=filesystem_bytes,
            )
        if exc.errno == errno.ELOOP:
            return _read_result(
                path, "unavailable", "source_read_symlink",
                filesystem_bytes=filesystem_bytes,
            )
        if exc.errno in (errno.ENOENT, errno.ENOTDIR):
            return _read_result(
                path, "unavailable", "source_read_changed",
                filesystem_bytes=filesystem_bytes,
            )
        return _read_result(
            path, "unavailable", "source_read_io_error",
            filesystem_bytes=filesystem_bytes,
        )

    result = _read_result(
        path, "unavailable", "source_read_io_error",
        filesystem_bytes=filesystem_bytes,
    )
    try:
        try:
            opened_before = os.fstat(fd)
        except OSError:
            result = _read_result(
                path, "unavailable", "source_read_io_error",
                filesystem_bytes=filesystem_bytes,
            )
        else:
            if not stat.S_ISREG(opened_before.st_mode):
                result = _read_result(
                    path, "unavailable", "source_read_not_regular",
                    filesystem_bytes=filesystem_bytes,
                )
            elif not _same_source_metadata(before, opened_before):
                result = _read_result(
                    path, "unavailable", "source_read_changed",
                    filesystem_bytes=filesystem_bytes,
                )
            else:
                bytes_read, read_code, digest = _read_source_contents(fd, before)
                changed, unsupported, inspection_error = (
                    _verify_post_read_metadata(fd, package_fd, leaf, before)
                )
                if changed:
                    result = _read_result(
                        path, "unavailable", "source_read_changed",
                        filesystem_bytes=filesystem_bytes,
                        bytes_read=bytes_read,
                    )
                elif unsupported:
                    result = _read_result(
                        path, "unavailable", "source_read_unsupported",
                        filesystem_bytes=filesystem_bytes,
                        bytes_read=bytes_read,
                    )
                elif inspection_error:
                    result = _read_result(
                        path, "unavailable", "source_read_io_error",
                        filesystem_bytes=filesystem_bytes,
                        bytes_read=bytes_read,
                    )
                elif read_code is not None:
                    result = _read_result(
                        path, "unavailable", read_code,
                        filesystem_bytes=filesystem_bytes,
                        bytes_read=bytes_read,
                    )
                else:
                    result = _read_result(
                        path, "available", None,
                        filesystem_bytes=filesystem_bytes,
                        bytes_read=bytes_read,
                        reference={"bytes": bytes_read, "sha256": digest},
                    )
    finally:
        try:
            os.close(fd)
        except OSError:
            if result["status"] == "available":
                result = _read_result(
                    path, "unavailable", "source_read_io_error",
                    filesystem_bytes=filesystem_bytes,
                    bytes_read=result["bytes_read"],
                )
    return result
