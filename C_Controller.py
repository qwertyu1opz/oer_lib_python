"""Backward-compatible import shim for the packaged library."""

from pathlib import Path
import sys

_SRC_DIR = Path(__file__).resolve().parent / "src"
if _SRC_DIR.is_dir():
    sys.path.insert(0, str(_SRC_DIR))

from oer_lib import (  # noqa: E402
    C_Controller,
    CatalogConfig,
    ResolvedEvent,
    ResolvedOrganization,
    SearchOptions,
    SearchResult,
    TextSpan,
)

__all__ = [
    "CatalogConfig",
    "C_Controller",
    "ResolvedEvent",
    "ResolvedOrganization",
    "SearchOptions",
    "SearchResult",
    "TextSpan",
]
