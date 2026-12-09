from qa_snapshot.diff import (
    ADDED,
    REMOVED,
    TYPE_MISMATCH,
    VALUE_DIFF,
    diff_snapshot,
    is_match,
    summarize,
)


def test_identical_snapshots_match():
    snapshot = {"a": 1, "b": [1, 2], "c": {"x": "y"}}
    assert diff_snapshot(snapshot, snapshot) == []
    assert is_match([])


def test_added_key():
    expected = {"a": 1}
    actual = {"a": 1, "b": 2}
    diffs = diff_snapshot(expected, actual)
    assert len(diffs) == 1
    assert diffs[0].code == ADDED
    assert diffs[0].path == "$.b"
    assert diffs[0].actual == 2


def test_removed_key():
    expected = {"a": 1, "b": 2}
    actual = {"a": 1}
    diffs = diff_snapshot(expected, actual)
    assert len(diffs) == 1
    assert diffs[0].code == REMOVED
    assert diffs[0].path == "$.b"
    assert diffs[0].expected == 2


def test_type_mismatch():
    diffs = diff_snapshot({"age": 30}, {"age": "30"})
    assert len(diffs) == 1
    assert diffs[0].code == TYPE_MISMATCH
    assert diffs[0].path == "$.age"


def test_scalar_value_diff():
    diffs = diff_snapshot({"name": "alice"}, {"name": "bob"})
    assert len(diffs) == 1
    assert diffs[0].code == VALUE_DIFF
    assert diffs[0].expected == "alice"
    assert diffs[0].actual == "bob"


def test_nested_dict_path():
    expected = {"user": {"id": 1, "tags": ["a"]}}
    actual = {"user": {"id": 2, "tags": ["a"]}}
    diffs = diff_snapshot(expected, actual)
    assert len(diffs) == 1
    assert diffs[0].path == "$.user.id"
    assert diffs[0].code == VALUE_DIFF


def test_list_length_mismatch():
    expected = {"items": [1, 2]}
    actual = {"items": [1, 2, 3]}
    diffs = diff_snapshot(expected, actual)
    assert [d.code for d in diffs] == [ADDED]
    assert diffs[0].path == "$.items[2]"


def test_list_removed_tail():
    expected = {"items": [1, 2, 3]}
    actual = {"items": [1]}
    diffs = diff_snapshot(expected, actual)
    assert [d.code for d in diffs] == [REMOVED, REMOVED]
    assert diffs[0].path == "$.items[1]"
    assert diffs[1].path == "$.items[2]"


def test_list_element_value_diff():
    expected = {"items": [1, 2]}
    actual = {"items": [1, 9]}
    diffs = diff_snapshot(expected, actual)
    assert len(diffs) == 1
    assert diffs[0].path == "$.items[1]"
    assert diffs[0].code == VALUE_DIFF


def test_bool_is_not_int():
    diffs = diff_snapshot({"flag": True}, {"flag": 1})
    assert len(diffs) == 1
    assert diffs[0].code == TYPE_MISMATCH


def test_null_vs_value():
    diffs = diff_snapshot({"note": None}, {"note": "x"})
    assert len(diffs) == 1
    assert diffs[0].code == TYPE_MISMATCH


def test_nested_list_and_dict_path():
    expected = {"rows": [{"id": 1}]}
    actual = {"rows": [{"id": 2}]}
    diffs = diff_snapshot(expected, actual)
    assert diffs[0].path == "$.rows[0].id"


def test_summarize_counts_by_code():
    expected = {"a": 1, "b": 2, "c": "x"}
    actual = {"a": 1, "b": 3, "d": 4}
    summary = summarize(diff_snapshot(expected, actual))
    assert summary["total"] == 3
    assert summary["by_code"][VALUE_DIFF] == 1
    assert summary["by_code"][REMOVED] == 1
    assert summary["by_code"][ADDED] == 1


def test_is_match_false_with_diffs():
    diffs = diff_snapshot({"a": 1}, {"a": 2})
    assert not is_match(diffs)
