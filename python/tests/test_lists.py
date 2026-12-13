import pytest

from dsa.data_structures import lists as L
from dsa.data_structures.exercises import lists_ex as ex


# ===========================================================================
# Walkthrough: documents the lesson, always runs
# ===========================================================================

def test_creating_grid_trap():
    r = L.creating()
    assert r["grid"] == [[0, 0, 0], [0, 0, 0]]
    assert r["bad"] == [[9, 0, 0], [9, 0, 0]]
    assert r["squares"] == [0, 1, 4, 9, 16]


def test_indexing():
    r = L.indexing()
    assert r["last"] == 50
    assert r["middle"] == [20, 30, 40]
    assert r["every_other"] == [10, 30, 50]
    assert r["reversed"] == [50, 40, 30, 20, 10]


def test_mutating():
    assert L.mutating() == [2, 4, 5]


def test_searching_and_sorting():
    r = L.searching_and_sorting()
    assert r["sorted_copy"] == [2, 2, 5, 8, 9]
    assert r["original"] == [5, 2, 8, 2, 9]
    assert r["ranked"] == [("amy", 90), ("bob", 90), ("cal", 80)]


def test_iterating():
    r = L.iterating()
    assert r["paired"] == [("x", 1), ("y", 2), ("z", 3)]
    assert r["adjacent"] == [("x", "y"), ("y", "z")]


def test_copy_traps():
    r = L.copy_traps()
    assert r["shallow"] == [[99, 2], [3, 4]]
    assert r["deep"] == [[1, 2], [3, 4]]


def test_prefix_sums_and_reverse():
    p = L.prefix_sums([2, 4, 6])
    assert p == [0, 2, 6, 12]
    assert p[3] - p[1] == 10
    a = [1, 2, 3, 4]
    L.reverse_in_place(a)
    assert a == [4, 3, 2, 1]


# ===========================================================================
# Drills: skipped until implemented
# ===========================================================================

def run(fn, *args):
    try:
        return fn(*args)
    except NotImplementedError:
        pytest.skip(f"{fn.__name__} not solved yet")


# --- 1. Creating -----------------------------------------------------------

def test_make_empty():
    assert run(ex.make_empty) == []


def test_make_zeros():
    assert run(ex.make_zeros, 3) == [0, 0, 0]
    assert run(ex.make_zeros, 0) == []


def test_make_range():
    assert run(ex.make_range, 2, 5) == [2, 3, 4]


def test_make_squares():
    assert run(ex.make_squares, 4) == [0, 1, 4, 9]


def test_make_evens():
    assert run(ex.make_evens, 7) == [0, 2, 4, 6]


def test_make_grid():
    g = run(ex.make_grid, 2, 3)
    assert g == [[0, 0, 0], [0, 0, 0]]
    g[0][0] = 9
    assert g[1][0] == 0, "rows must be independent"


def test_from_string():
    assert run(ex.from_string, "abc") == ["a", "b", "c"]


# --- 2. Indexing and slicing ----------------------------------------------

def test_first_and_last():
    assert run(ex.first, [1, 2, 3]) == 1
    assert run(ex.last, [1, 2, 3]) == 3


def test_first_n():
    a = [1, 2, 3, 4]
    assert run(ex.first_n, a, 2) == [1, 2]
    assert a == [1, 2, 3, 4], "must not modify the input"


def test_last_n():
    a = [1, 2, 3, 4]
    assert run(ex.last_n, a, 2) == [3, 4]
    assert a == [1, 2, 3, 4], "must not modify the input"


def test_middle():
    a = [1, 2, 3, 4, 5]
    assert run(ex.middle, a, 1, 4) == [2, 3, 4]
    assert a == [1, 2, 3, 4, 5], "must not modify the input"


def test_drop_first_and_last():
    a = [1, 2, 3, 4]
    assert run(ex.drop_first_and_last, a) == [2, 3]
    assert a == [1, 2, 3, 4], "must not modify the input: use a slice, not pop"


def test_every_other():
    a = [1, 2, 3, 4, 5]
    assert run(ex.every_other, a) == [1, 3, 5]
    assert a == [1, 2, 3, 4, 5], "must not modify the input"


def test_reversed_copy():
    a = [1, 2, 3]
    assert run(ex.reversed_copy, a) == [3, 2, 1]
    assert a == [1, 2, 3], "must not modify the original"


def test_rotated_copy():
    a = [1, 2, 3, 4, 5]
    assert run(ex.rotated_copy, a, 2) == [3, 4, 5, 1, 2]
    assert a == [1, 2, 3, 4, 5], "must not modify the input"


def test_replace_slice():
    a = [1, 2, 3, 4]
    run(ex.replace_slice, a, 1, 3, [9, 9, 9])
    assert a == [1, 9, 9, 9, 4]


# --- 3. Adding and removing -----------------------------------------------

def test_add_one():
    a = [1]
    run(ex.add_one, a, 2)
    assert a == [1, 2]


def test_add_many():
    a = [1]
    run(ex.add_many, a, [2, 3])
    assert a == [1, 2, 3], "extend flattens, append would nest"


def test_add_at_front():
    a = [2, 3]
    run(ex.add_at_front, a, 1)
    assert a == [1, 2, 3]


def test_remove_last():
    a = [1, 2, 3]
    assert run(ex.remove_last, a) == 3
    assert a == [1, 2]


def test_remove_at():
    a = [1, 2, 3]
    assert run(ex.remove_at, a, 0) == 1
    assert a == [2, 3]


def test_remove_value():
    a = [1, 2, 1]
    run(ex.remove_value, a, 1)
    assert a == [2, 1], "only the first occurrence"


def test_remove_all_of():
    a = [1, 2, 1, 3, 1]
    run(ex.remove_all_of, a, 1)
    assert a == [2, 3]


def test_empty_it():
    a = [1, 2, 3]
    run(ex.empty_it, a)
    assert a == []


# --- 4. Searching ----------------------------------------------------------

def test_contains():
    assert run(ex.contains, [1, 2], 2) is True
    assert run(ex.contains, [1, 2], 5) is False


def test_index_of():
    assert run(ex.index_of, [1, 2, 1], 1) == 0
    assert run(ex.index_of, [1, 2], 9) == -1


def test_count_of():
    assert run(ex.count_of, [1, 2, 1], 1) == 2
    assert run(ex.count_of, [1, 2, 1], 9) == 0


def test_all_indexes_of():
    assert run(ex.all_indexes_of, [1, 2, 1], 1) == [0, 2]
    assert run(ex.all_indexes_of, [1], 9) == []


# --- 5. Sorting ------------------------------------------------------------

def test_sort_in_place():
    a = [3, 1, 2]
    run(ex.sort_in_place, a)
    assert a == [1, 2, 3]


def test_sorted_copy():
    a = [3, 1, 2]
    assert run(ex.sorted_copy, a) == [1, 2, 3]
    assert a == [3, 1, 2], "sorted() must leave the original alone"


def test_sorted_desc():
    assert run(ex.sorted_desc, [3, 1, 2]) == [3, 2, 1]


def test_sorted_by_length():
    assert run(ex.sorted_by_length, ["ccc", "a", "bb"]) == ["a", "bb", "ccc"]


def test_sorted_by_second():
    assert run(ex.sorted_by_second, [("a", 3), ("b", 1), ("c", 2)]) == [
        ("b", 1), ("c", 2), ("a", 3)]


def test_sorted_by_two_keys():
    assert run(ex.sorted_by_two_keys,
               [("bob", 90), ("amy", 90), ("cal", 80)]) == [
        ("amy", 90), ("bob", 90), ("cal", 80)]


def test_reverse_in_place():
    a = [1, 2, 3]
    run(ex.reverse_in_place, a)
    assert a == [3, 2, 1]


# --- 6. Aggregating --------------------------------------------------------

def test_total():
    assert run(ex.total, [1, 2, 3]) == 6
    assert run(ex.total, []) == 0


def test_minimum_and_maximum():
    assert run(ex.minimum, [3, 1, 2]) == 1
    assert run(ex.maximum, [3, 1, 2]) == 3


def test_average():
    assert run(ex.average, [1, 2, 3, 4]) == 2.5


def test_longest_word():
    assert run(ex.longest_word, ["a", "ccc", "bb"]) == "ccc"


def test_any_negative():
    assert run(ex.any_negative, [1, -2, 3]) is True
    assert run(ex.any_negative, [1, 2]) is False


def test_all_positive():
    assert run(ex.all_positive, [1, 2]) is True
    assert run(ex.all_positive, [1, 0]) is False


def test_count_matching():
    assert run(ex.count_matching, [1, 5, 9], 4) == 2
    assert run(ex.count_matching, [1, 2], 10) == 0


# --- 7. Iterating ----------------------------------------------------------

def test_index_value_pairs():
    assert run(ex.index_value_pairs, ["x", "y"]) == [(0, "x"), (1, "y")]


def test_pair_up():
    assert run(ex.pair_up, [1, 2], ["a", "b"]) == [(1, "a"), (2, "b")]


def test_adjacent_pairs():
    assert run(ex.adjacent_pairs, [1, 2, 3]) == [(1, 2), (2, 3)]
    assert run(ex.adjacent_pairs, [1]) == []


def test_flatten():
    assert run(ex.flatten, [[1, 2], [3]]) == [1, 2, 3]
    assert run(ex.flatten, []) == []


# --- 8. Transforming -------------------------------------------------------

def test_doubled():
    assert run(ex.doubled, [1, 2, 3]) == [2, 4, 6]


def test_evens_only():
    assert run(ex.evens_only, [1, 2, 3, 4]) == [2, 4]


def test_to_strings():
    assert run(ex.to_strings, [1, 2]) == ["1", "2"]


def test_unique_preserve_order():
    assert run(ex.unique_preserve_order, [3, 1, 3, 2, 1]) == [3, 1, 2]


def test_concatenate():
    assert run(ex.concatenate, [1], [2, 3]) == [1, 2, 3]


def test_shallow_copy():
    inner = [1, 2]
    a = [inner]
    c = run(ex.shallow_copy, a)
    assert c == [[1, 2]]
    assert c is not a, "must be a new outer list"
    inner[0] = 9
    assert c[0][0] == 9, "inner objects are shared in a shallow copy"


def test_deep_copy():
    inner = [1, 2]
    a = [inner]
    c = run(ex.deep_copy, a)
    assert c == [[1, 2]]
    inner[0] = 9
    assert c[0][0] == 1, "a deep copy is independent"
