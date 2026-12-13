from dsa.data_structures import dicts as D
from dsa.data_structures.exercises import dicts_ex as ex
from tests.drills import run


# ===========================================================================
# Walkthrough
# ===========================================================================

def test_creating():
    r = D.creating()
    assert r["from_pairs"] == {"a": 1, "b": 2}
    assert r["from_zip"] == {"a": 1, "b": 2}
    assert r["defaults"] == {"a": 0, "b": 0}
    assert r["comprehension"] == {"a": 97, "b": 98, "c": 99}
    assert r["filtered"] == {"b": 2}
    assert r["inverted"] == {1: "a", 2: "b"}


def test_reading():
    r = D.reading()
    assert r["missing_raises"] is False, "d['z'] raises KeyError"
    assert r["get"] is None
    assert r["get_default"] == 0
    assert r["setdefault_existing"] == 1, "setdefault leaves an existing key alone"
    assert r["setdefault_new"] == 3
    assert r["after_setdefault"] == {"a": 1, "b": 2, "c": 3}


def test_writing():
    r = D.writing()
    assert r["popped"] == 5
    assert r["pop_missing"] == -1
    assert r["last"] == ("c", 3), "popitem removes the LAST inserted pair"
    assert r["d"] == {"a": 10, "b": 2}
    assert r["merged"]["f"] == 6


def test_iterating():
    r = D.iterating()
    assert r["keys"] == ["a", "b", "c"]
    assert r["order_kept"] is True, "dicts keep insertion order since 3.7"
    assert r["items"] == [("a", 1), ("b", 2), ("c", 3)]
    assert r["sum_values"] == 6
    assert r["max_by_value"] == "c"
    assert r["sorted_by_value_desc"] == [("c", 3), ("b", 2), ("a", 1)]
    assert r["common_keys"] == {"a"}


def test_nesting_and_defaultdict():
    r = D.nesting()
    assert r["plain"] == {"a": [1, 2], "b": [3]}
    assert r["auto"] == {"a": [1, 2], "b": [3]}
    assert r["counts"] == {"b": 1, "a": 3, "n": 2}
    assert r["probe_len"] == 1, "reading a missing key INSERTS it in a defaultdict"


def test_idioms():
    assert D.char_counts("banana") == {"b": 1, "a": 3, "n": 2}
    assert D.two_sum([2, 7, 11], 9) == (0, 1)
    assert D.two_sum([1, 2], 99) is None
    assert D.first_duplicate([1, 2, 1]) == 1
    assert D.first_duplicate([1, 2]) is None
    assert D.memoized_fib(30) == 832040


# ===========================================================================
# Drills
# ===========================================================================

def test_creating_drills():
    assert run(ex.make_empty) == {}
    assert run(ex.from_pairs, [("a", 1), ("b", 2)]) == {"a": 1, "b": 2}
    assert run(ex.from_two_lists, ["a", "b"], [1, 2]) == {"a": 1, "b": 2}
    assert run(ex.with_same_default, ["a", "b"], 0) == {"a": 0, "b": 0}
    assert run(ex.char_to_code, "ab") == {"a": 97, "b": 98}
    assert run(ex.keep_above, {"a": 1, "b": 2}, 1) == {"b": 2}
    assert run(ex.invert, {"a": 1}) == {1: "a"}


def test_reading_drills():
    d = {"a": 1, "b": 2}
    assert run(ex.get_value, d, "a") == 1
    assert run(ex.get_or_none, d, "z") is None
    assert run(ex.get_or_default, d, "z", 0) == 0
    assert run(ex.has_key, d, "a") is True
    assert run(ex.has_key, d, 1) is False, "in checks keys, not values"
    assert run(ex.has_value, d, 1) is True
    assert run(ex.has_value, d, 9) is False
    assert run(ex.size, d) == 2


def test_get_and_insert():
    d = {"a": 1}
    assert run(ex.get_and_insert, d, "a", 99) == 1
    assert d == {"a": 1}, "an existing key is left alone"
    assert run(ex.get_and_insert, d, "b", 5) == 5
    assert d == {"a": 1, "b": 5}, "a missing key is inserted"


def test_writing_drills():
    d = {"a": 1}
    run(ex.put, d, "b", 2)
    assert d == {"a": 1, "b": 2}
    run(ex.merge_into, d, {"c": 3})
    assert d == {"a": 1, "b": 2, "c": 3}


def test_merged_copy():
    a, b = {"x": 1}, {"x": 9, "y": 2}
    assert run(ex.merged_copy, a, b) == {"x": 9, "y": 2}
    assert a == {"x": 1}, "must not modify the inputs"


def test_removing_drills():
    d = {"a": 1, "b": 2}
    assert run(ex.remove_key, d, "a") == 1
    assert d == {"b": 2}
    assert run(ex.remove_key_safely, d, "zz", -1) == -1
    d2 = {"a": 1, "b": 2}
    assert run(ex.remove_last, d2) == ("b", 2)
    run(ex.clear_all, d2)
    assert d2 == {}


def test_iterating_drills():
    d = {"a": 1, "b": 3, "c": 2}
    assert run(ex.all_keys, d) == ["a", "b", "c"]
    assert run(ex.all_values, d) == [1, 3, 2]
    assert run(ex.all_items, d) == [("a", 1), ("b", 3), ("c", 2)]
    assert run(ex.sum_values, d) == 6
    assert run(ex.key_with_largest_value, d) == "b"
    assert run(ex.sorted_by_key, d) == [("a", 1), ("b", 3), ("c", 2)]
    assert run(ex.sorted_by_value_desc, d) == [("b", 3), ("c", 2), ("a", 1)]
    assert run(ex.top_n_by_value, d, 2) == [("b", 3), ("c", 2)]
    assert run(ex.shared_keys, d, {"a": 0, "z": 0}) == {"a"}


def test_counting_drills():
    assert run(ex.count_chars, "aba") == {"a": 2, "b": 1}
    assert run(ex.count_chars, "") == {}
    result = run(ex.count_chars_defaultdict, "aba")
    assert result == {"a": 2, "b": 1}
    assert type(result) is dict, "convert the defaultdict back to a plain dict"


def test_grouping_drills():
    assert run(ex.group_by_first_letter, ["ant", "ape", "bee"]) == {
        "a": ["ant", "ape"], "b": ["bee"]}
    grouped = run(ex.group_by_length, ["a", "bb", "cc"])
    assert grouped == {1: ["a"], 2: ["bb", "cc"]}
    assert type(grouped) is dict


def test_index_map():
    assert run(ex.index_map, ["x", "y"]) == {"x": 0, "y": 1}


def test_first_duplicate_drill():
    assert run(ex.first_duplicate, [1, 2, 1]) == 1
    assert run(ex.first_duplicate, [1, 2]) is None


def test_two_sum_drill():
    assert run(ex.two_sum, [2, 7, 11], 9) == (0, 1)
    assert run(ex.two_sum, [3, 2, 4], 6) == (1, 2)
    assert run(ex.two_sum, [1, 2], 99) is None
