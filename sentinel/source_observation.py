"""Static source-observation profile and private bounded source helpers.

The profile constants are an explicit, standalone, frozen literal inventory and
bound declaration. The private ``_read_source_file`` helper performs one bounded,
descriptor-relative read for an already-open trusted package directory. The
private ``_open_package_root`` helper validates and opens an internal candidate
absolute package-root path ending in ``sentinel`` for later use; actual
running-module origin admission and registry integration remain reserved for I03.
The private ``_read_source_inventory`` helper reads the frozen ``SOURCE_FILES``
inventory in order using ``_read_source_file`` and returns a private aggregate
result; the final public snapshot schema remains reserved for I02.c.
These helpers do not inspect the module registry, import Sentinel modules, wrap
the assessor, resolve symlinks or expose a public observation/result API. The
profile is separate from the 23/25-module producer-build declaration layouts.
The trusted stable outer-parent and no-hostile-process-protection limitations
remain.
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

# Conservative internal lexical bounds for candidate package roots, applied
# before any filesystem operation.
_PACKAGE_ROOT_MAX_BYTES = 4096
_PACKAGE_ROOT_MAX_COMPONENTS = 64
_PACKAGE_ROOT_INVALID_INPUT = "source_root_invalid_input"
_PACKAGE_ROOT_UNSUPPORTED = "source_root_unsupported"
_PACKAGE_ROOT_UNAVAILABLE = "source_root_unavailable"
_PACKAGE_ROOT_SYMLINK = "source_root_symlink"
_PACKAGE_ROOT_NOT_DIRECTORY = "source_root_not_directory"
_PACKAGE_ROOT_CHANGED = "source_root_changed"
_PACKAGE_ROOT_IO_ERROR = "source_root_io_error"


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


def _close_quietly(fd):
    try:
        os.close(fd)
    except Exception:
        return False
    return True


def _validated_package_root_components(candidate):
    if type(candidate) is not str or not candidate:
        return None
    if candidate[0] != "/" or candidate == "/" or candidate.endswith("/"):
        return None
    if "\x00" in candidate or "\\" in candidate:
        return None
    if any(ord(character) < 0x20 or ord(character) == 0x7F for character in candidate):
        return None
    try:
        encoded = candidate.encode("utf-8")
    except UnicodeEncodeError:
        return None
    if len(encoded) > _PACKAGE_ROOT_MAX_BYTES:
        return None
    components = candidate[1:].split("/")
    if len(components) > _PACKAGE_ROOT_MAX_COMPONENTS:
        return None
    if any(component in ("", ".", "..") for component in components):
        return None
    if components[-1] != "sentinel":
        return None
    return tuple(components)


def _package_root_capabilities_supported():
    return (
        bool(getattr(os, "O_DIRECTORY", 0))
        and _descriptor_relative_reads_supported()
    )


def _classify_package_root_stat_error(exc):
    if exc.errno in (errno.EOPNOTSUPP, getattr(errno, "ENOTSUP", errno.EOPNOTSUPP)):
        return _PACKAGE_ROOT_UNSUPPORTED
    if exc.errno in (errno.ENOENT, errno.ENOTDIR):
        return _PACKAGE_ROOT_UNAVAILABLE
    if exc.errno == errno.ELOOP:
        return _PACKAGE_ROOT_SYMLINK
    return _PACKAGE_ROOT_IO_ERROR


def _classify_package_root_open_error(exc, root):
    if exc.errno in (errno.EOPNOTSUPP, getattr(errno, "ENOTSUP", errno.EOPNOTSUPP)):
        return _PACKAGE_ROOT_UNSUPPORTED
    if exc.errno == errno.ELOOP:
        return _PACKAGE_ROOT_SYMLINK
    if root:
        if exc.errno == errno.ENOENT:
            return _PACKAGE_ROOT_UNAVAILABLE
        if exc.errno == errno.ENOTDIR:
            return _PACKAGE_ROOT_NOT_DIRECTORY
    elif exc.errno in (errno.ENOENT, errno.ENOTDIR):
        return _PACKAGE_ROOT_CHANGED
    return _PACKAGE_ROOT_IO_ERROR


def _open_package_root(candidate):
    """Validate and open an internal absolute candidate package root.

    ``candidate`` is an internal lexical POSIX path, not a public
    request-selected path; running-module origin admission and registry
    integration remain reserved for I03.  It must be an exact string starting
    with a single ``/``, ending in the literal component ``sentinel``, containing
    no empty, ``.`` or ``..`` components, no NUL, ASCII control or backslash
    characters, at most ``_PACKAGE_ROOT_MAX_BYTES`` UTF-8 bytes and at most
    ``_PACKAGE_ROOT_MAX_COMPONENTS`` components.  Traversal is descriptor-relative
    with non-following directory opens, before/after identity checks and a
    non-following directory-entry recheck.

    Returns ``(fd, None)`` on success; the caller owns ``fd`` and must close it.
    Returns ``(None, code)`` on refusal, where ``code`` is one of the private
    ``_PACKAGE_ROOT_*`` codes.  No path, exception text or filesystem content is
    returned.  The trusted stable outer-parent and no-hostile-process-protection
    limitations remain.
    """
    components = _validated_package_root_components(candidate)
    if components is None:
        return None, _PACKAGE_ROOT_INVALID_INPUT
    if not _package_root_capabilities_supported():
        return None, _PACKAGE_ROOT_UNSUPPORTED
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_NONBLOCK
    current_fd = None
    child_fd = None
    try:
        try:
            current_fd = os.open("/", flags)
        except NotImplementedError:
            return None, _PACKAGE_ROOT_UNSUPPORTED
        except OSError as exc:
            return None, _classify_package_root_open_error(exc, root=True)
        try:
            root_stat = os.fstat(current_fd)
        except NotImplementedError:
            return None, _PACKAGE_ROOT_UNSUPPORTED
        except OSError:
            return None, _PACKAGE_ROOT_IO_ERROR
        if not stat.S_ISDIR(root_stat.st_mode):
            return None, _PACKAGE_ROOT_NOT_DIRECTORY
        for index, component in enumerate(components):
            try:
                before = os.stat(component, dir_fd=current_fd, follow_symlinks=False)
            except NotImplementedError:
                return None, _PACKAGE_ROOT_UNSUPPORTED
            except OSError as exc:
                return None, _classify_package_root_stat_error(exc)
            if stat.S_ISLNK(before.st_mode):
                return None, _PACKAGE_ROOT_SYMLINK
            if not stat.S_ISDIR(before.st_mode):
                return None, _PACKAGE_ROOT_NOT_DIRECTORY
            try:
                child_fd = os.open(component, flags, dir_fd=current_fd)
            except NotImplementedError:
                child_fd = None
                return None, _PACKAGE_ROOT_UNSUPPORTED
            except OSError as exc:
                child_fd = None
                return None, _classify_package_root_open_error(exc, root=False)
            changed = False
            unsupported = False
            inspection_error = False
            try:
                opened = os.fstat(child_fd)
            except NotImplementedError:
                unsupported = True
            except OSError:
                inspection_error = True
            else:
                if (not stat.S_ISDIR(opened.st_mode)
                        or not _same_source_metadata(before, opened)):
                    changed = True
            try:
                after = os.stat(component, dir_fd=current_fd, follow_symlinks=False)
            except NotImplementedError:
                unsupported = True
            except OSError as exc:
                if exc.errno in (errno.ENOENT, errno.ENOTDIR):
                    changed = True
                elif exc.errno in (
                    errno.EOPNOTSUPP,
                    getattr(errno, "ENOTSUP", errno.EOPNOTSUPP),
                ):
                    unsupported = True
                else:
                    inspection_error = True
            else:
                if not _same_source_metadata(before, after):
                    changed = True
            if changed:
                return None, _PACKAGE_ROOT_CHANGED
            if unsupported:
                return None, _PACKAGE_ROOT_UNSUPPORTED
            if inspection_error:
                return None, _PACKAGE_ROOT_IO_ERROR
            if index == len(components) - 1:
                if not _close_quietly(current_fd):
                    current_fd = None
                    return None, _PACKAGE_ROOT_IO_ERROR
                current_fd = None
                owned_fd = child_fd
                child_fd = None
                return owned_fd, None
            if not _close_quietly(current_fd):
                current_fd = None
                return None, _PACKAGE_ROOT_IO_ERROR
            current_fd = child_fd
            child_fd = None
        return None, _PACKAGE_ROOT_IO_ERROR
    except Exception:
        return None, _PACKAGE_ROOT_IO_ERROR
    finally:
        if child_fd is not None:
            _close_quietly(child_fd)
        if current_fd is not None:
            _close_quietly(current_fd)


def _read_source_inventory(package_fd):
    """Read the frozen SOURCE_FILES inventory in deterministic order.

    Uses the existing trusted, already-open package-directory descriptor and the
    unchanged ``_read_source_file`` helper.  It never accepts caller-selected
    paths, never discovers additional files and never closes ``package_fd``.
    ``MAX_SOURCE_FILES`` is enforced before any read; each read receives the
    actual remaining budget from ``MAX_TOTAL_SOURCE_BYTES``.  The helper stops at
    the first unsuccessful entry, preserves earlier entries and the failing
    entry, and accounts for actual measured bytes read (including partial bytes
    consumed by unsuccessful reads).

    Returns a private dict with exactly these keys:

    - ``status``: ``"available"`` or ``"unavailable"``;
    - ``code``: ``None`` on complete success, otherwise the safe failure code;
    - ``entries``: tuple of measured entry dicts in ``SOURCE_FILES`` order, each
      using the exact ``_read_source_file`` result structure;
    - ``aggregate_bytes_read``: integer sum of measured bytes read across
      entries.

    An inventory-count overflow returns ``unavailable`` with code
    ``source_read_limit``, an empty entries tuple and ``aggregate_bytes_read``
    0.  The final public snapshot schema remains reserved for I02.c.
    """
    if len(SOURCE_FILES) > MAX_SOURCE_FILES:
        return {
            "status": "unavailable",
            "code": "source_read_limit",
            "entries": (),
            "aggregate_bytes_read": 0,
        }
    remaining = MAX_TOTAL_SOURCE_BYTES
    aggregate_bytes_read = 0
    entries = []
    for path in SOURCE_FILES:
        result = _read_source_file(package_fd, path, remaining)
        entries.append(result)
        measured = result.get("bytes_read")
        if type(measured) is int and measured > 0:
            aggregate_bytes_read += measured
        if result.get("status") != "available":
            code = result.get("code")
            if code is None:
                code = "source_read_io_error"
            return {
                "status": "unavailable",
                "code": code,
                "entries": tuple(entries),
                "aggregate_bytes_read": aggregate_bytes_read,
            }
        remaining = MAX_TOTAL_SOURCE_BYTES - aggregate_bytes_read
    return {
        "status": "available",
        "code": None,
        "entries": tuple(entries),
        "aggregate_bytes_read": aggregate_bytes_read,
    }
