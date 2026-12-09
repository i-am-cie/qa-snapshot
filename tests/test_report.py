from qa_snapshot.diff import Diff, VALUE_DIFF
from qa_snapshot.report import render_markdown


def test_markdown_empty():
    assert render_markdown([]) == "_Snapshots match._"


def test_markdown_header_and_row():
    diffs = [Diff(
        path="$.age", code=VALUE_DIFF, expected=30, actual="30",
        message="scalar values differ",
    )]
    md = render_markdown(diffs)
    assert "| Path | Type | Expected | Actual | Message |" in md
    assert "$.age" in md
    assert "30" in md


def test_format_null_and_bool():
    diffs = [
        Diff(path="$.a", code=VALUE_DIFF, expected=None, actual=True,
             message="x"),
        Diff(path="$.b", code=VALUE_DIFF, expected=False, actual=None,
             message="y"),
    ]
    md = render_markdown(diffs)
    assert "null" in md
    assert "true" in md
    assert "false" in md


def test_format_container_summary():
    diffs = [Diff(
        path="$.rows", code=VALUE_DIFF, expected=[1, 2, 3],
        actual={"k": 1}, message="x",
    )]
    md = render_markdown(diffs)
    assert "<list: 3 items>" in md
    assert "<dict: 1 keys>" in md
