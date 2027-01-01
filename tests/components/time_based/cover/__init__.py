"""Builds the time_based cover platform for its C++ unit tests."""

from tests.testing_helpers import ComponentManifestOverride


def override_manifest(manifest: ComponentManifestOverride) -> None:
    # The platform does not declare cover, whose test override defines USE_COVER_PREFERENCES
    manifest.dependencies = manifest.dependencies + ["cover"]
