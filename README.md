# qa-snapshot

Offline, deterministic structural snapshot diff for QA work. Pure Python
standard library — no database, no API keys, no third-party runtime dependency.

Part of the QA helper toolkit:

- [qa-case-manager](https://github.com/i-am-cie/qa-case-manager) — case registry, priority/status/tag filtering, sorting, de-duplication
- [qa-data-factory](https://github.com/i-am-cie/qa-data-factory) — test data, validators, boundary values, masking
- [qa-coverage-matrix](https://github.com/i-am-cie/qa-coverage-matrix) — requirement-to-case coverage
- [qa-bug-tracker](https://github.com/i-am-cie/qa-bug-tracker) — defect ledger, state machine, duplicates, aggregation
- [qa-assertions](https://github.com/i-am-cie/qa-assertions) — reusable numeric/text/collection/mapping checks
- [qa-config-check](https://github.com/i-am-cie/qa-config-check) — schema-based config validation, environment parsing
- [qa-report-parser](https://github.com/i-am-cie/qa-report-parser) — JUnit/pytest report parsing
- **qa-snapshot** — deep two-snapshot comparison, typed differences with paths, summary, Markdown report

## Features

- **Deep comparison** — recursively diff mappings, sequences and scalars; nested paths are reported as dotted keys and indexed items.
- **Typed differences** — `added`, `removed`, `type` mismatch, `value` difference; booleans are not treated as integers.
- **Whole-structure view** — collect every difference instead of failing on the first one.
- **Summary** — totals and per-code breakdown.
- **Markdown report** — path, type, expected, actual and message per difference.

## Install

No install required for use: add `src/` to `PYTHONPATH`, or install in editable mode.

```bash
pip install -r requirements-dev.txt   # pytest only, for tests
```

## Quick start

```python
from qa_snapshot.diff import diff_snapshot, is_match, summarize
from qa_snapshot.report import render_markdown

expected = {"id": 1, "tags": ["a", "b"], "active": True}
actual = {"id": 2, "tags": ["a"], "active": 1}

diffs = diff_snapshot(expected, actual)
print(is_match(diffs))       # False
print(summarize(diffs))
print(render_markdown(diffs))
```

## Layout

```
src/qa_snapshot/
  diff.py    # Diff record, diff_snapshot, is_match, summarize
  report.py  # Markdown renderer
tests/
  test_diff.py
  test_report.py
```

## Tests

```bash
pytest tests/ -q
```

CI runs the same suite on push and pull request to `main` (Ubuntu, Python 3.12).

## License

MIT © 2026 cie
