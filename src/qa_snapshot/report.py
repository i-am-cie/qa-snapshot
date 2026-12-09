"""Render snapshot diffs as Markdown tables."""

from __future__ import annotations

from typing import Any

from .diff import Diff

_HEADERS = ("Path", "Type", "Expected", "Actual", "Message")


def _format(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list):
        return f"<list: {len(value)} items>"
    if isinstance(value, dict):
        return f"<dict: {len(value)} keys>"
    text = str(value)
    if len(text) > 40:
        text = text[:37] + "..."
    return text.replace("|", "\\|")


def render_markdown(diffs: list[Diff]) -> str:
    if not diffs:
        return "_Snapshots match._"

    lines = ["| " + " | ".join(_HEADERS) + " |",
             "| " + " | ".join("---" for _ in _HEADERS) + " |"]
    for diff in diffs:
        row = (
            diff.path,
            diff.code,
            _format(diff.expected),
            _format(diff.actual),
            _format(diff.message),
        )
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)
