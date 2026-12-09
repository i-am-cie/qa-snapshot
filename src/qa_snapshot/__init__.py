"""Offline deterministic structural snapshot diff for QA.

Pure Python stdlib, no third-party runtime dependencies.
"""

from . import diff, report
from .diff import (
    ADDED,
    CODES,
    Diff,
    REMOVED,
    TYPE_MISMATCH,
    VALUE_DIFF,
    diff_snapshot,
    is_match,
    summarize,
)
from .report import render_markdown

__version__ = "0.1.0"

__all__ = [
    "diff",
    "report",
    "ADDED",
    "CODES",
    "Diff",
    "REMOVED",
    "TYPE_MISMATCH",
    "VALUE_DIFF",
    "diff_snapshot",
    "is_match",
    "summarize",
    "render_markdown",
    "__version__",
]
