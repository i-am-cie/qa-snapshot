"""Deep structural diff between two JSON-like snapshots.

Compares mappings, sequences and scalars and returns a list of typed
``Diff`` records with a dotted path. Pure Python standard library.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ADDED = "added"
REMOVED = "removed"
TYPE_MISMATCH = "type"
VALUE_DIFF = "value"
CODES = (ADDED, REMOVED, TYPE_MISMATCH, VALUE_DIFF)


def _type_name(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "str"
    if isinstance(value, list):
        return "list"
    if isinstance(value, dict):
        return "dict"
    return type(value).__name__


@dataclass(frozen=True)
class Diff:
    """A single detected difference between expected and actual snapshots."""

    path: str
    code: str
    expected: Any
    actual: Any
    message: str

    __test__ = False


def _key(path: str, key: Any) -> str:
    return f"{path}.{key}"


def _index(path: str, index: int) -> str:
    return f"{path}[{index}]"


def diff_snapshot(expected: Any, actual: Any, path: str = "$") -> list[Diff]:
    """Return every difference between ``expected`` and ``actual``."""
    diffs: list[Diff] = []
    expected_type = _type_name(expected)
    actual_type = _type_name(actual)

    if expected_type != actual_type:
        diffs.append(Diff(
            path=path,
            code=TYPE_MISMATCH,
            expected=expected,
            actual=actual,
            message=f"expected {expected_type}, got {actual_type}",
        ))
        return diffs

    if expected_type == "dict":
        expected_keys = set(expected)
        actual_keys = set(actual)
        for key in sorted(expected_keys - actual_keys):
            diffs.append(Diff(
                path=_key(path, key),
                code=REMOVED,
                expected=expected[key],
                actual=None,
                message="key present in expected but missing in actual",
            ))
        for key in sorted(actual_keys - expected_keys):
            diffs.append(Diff(
                path=_key(path, key),
                code=ADDED,
                expected=None,
                actual=actual[key],
                message="key present in actual but missing in expected",
            ))
        for key in sorted(expected_keys & actual_keys):
            diffs.extend(diff_snapshot(expected[key], actual[key], _key(path, key)))
        return diffs

    if expected_type == "list":
        min_len = min(len(expected), len(actual))
        for i in range(min_len):
            diffs.extend(diff_snapshot(expected[i], actual[i], _index(path, i)))
        for i in range(min_len, len(expected)):
            diffs.append(Diff(
                path=_index(path, i),
                code=REMOVED,
                expected=expected[i],
                actual=None,
                message="list item present in expected but missing in actual",
            ))
        for i in range(min_len, len(actual)):
            diffs.append(Diff(
                path=_index(path, i),
                code=ADDED,
                expected=None,
                actual=actual[i],
                message="list item present in actual but missing in expected",
            ))
        return diffs

    # Scalar comparison; equal values produce no record.
    if expected != actual:
        diffs.append(Diff(
            path=path,
            code=VALUE_DIFF,
            expected=expected,
            actual=actual,
            message="scalar values differ",
        ))
    return diffs


def is_match(diffs: list[Diff]) -> bool:
    """True when the diff list is empty."""
    return not diffs


def summarize(diffs: list[Diff]) -> dict[str, Any]:
    """Count differences by code."""
    by_code: dict[str, int] = {code: 0 for code in CODES}
    for diff in diffs:
        by_code[diff.code] = by_code.get(diff.code, 0) + 1
    return {"total": len(diffs), "by_code": by_code}
