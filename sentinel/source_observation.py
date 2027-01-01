"""Static source-observation profile for the 0.0.11 observer inventory.

This module is an explicit, standalone, frozen literal inventory and bound
declaration. It performs no source reading, module-registry inspection, path
resolution, callable wrapping or bound enforcement. The profile is separate from
the 23/25-module producer-build declaration layouts.
"""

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
