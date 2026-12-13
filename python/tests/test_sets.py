from dsa.data_structures import sets as S
from dsa.data_structures.exercises import sets_ex as ex
from tests.drills import run


# ===========================================================================
# Walkthrough
# ===========================================================================

def test_creating():
    r = S.creating()
    assert r["empty"] == set()
    assert r["empty_braces_type"] == "dict", "{} is a dict, not a set"
    assert r["from_list"] == {1, 2, 3}
    assert r["dedupe_len"] == 3
    assert r["from_string"] == {"b", "a", "n"}
    assert r["comprehension"] == {0, 1, 4, 9}
    assert isinstance(r["frozen"], frozenset)
    assert hash(r["frozen"]) is not None, "a frozenset is hashable"


def test_editing():
    r = S.editing()
    assert r["removed_raises"] is True, "remove raises on a missing member"
    assert r["popped_was_in_set"] is True
    assert r["contains"] is True


def test_algebra():
    r = S.algebra()
    assert r["union"] == {1, 2, 3, 4}
    assert r["intersection"] == {3}
    assert r["difference"] == {1, 2}
    assert r["difference_rev"] == {4}
    assert r["symmetric"] == {1, 2, 4}
    assert r["is_subset"] is True
    assert r["is_superset"] is True
    assert r["disjoint"] is True
    assert r["union_with_list"] == {1, 2, 3, 5}


def test_ordering():
    r = S.ordering()
    assert r["sorted_list"] == [1, 2, 3]
    assert isinstance(r["sorted_list"], list)
    assert r["ordered_dedupe"] == ["b", "a", "n"], "dict.fromkeys keeps order"


def test_idioms():
    assert S.has_duplicates([1, 2, 1]) is True
    assert S.has_duplicates([1, 2]) is False
    assert S.first_repeated([1, 2, 1]) == 1
    assert S.first_repeated([1, 2]) is None
    assert S.common_elements([1, 2], [2, 3]) == {2}
    assert S.fast_lookup_demo([1, 2, 3], [2, 3, 9]) == 2
    assert S.longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert S.longest_consecutive([]) == 0
    assert S.visited_grid_demo() == 2


# ===========================================================================
# Drills
# ===========================================================================

def test_creating_drills():
    empty = run(ex.make_empty)
    assert empty == set()
    assert isinstance(empty, set), "{} would give a dict"
    assert run(ex.from_list, [1, 2, 2, 3]) == {1, 2, 3}
    assert run(ex.from_string, "banana") == {"b", "a", "n"}
    assert run(ex.squares_set, 4) == {0, 1, 4, 9}
    assert isinstance(run(ex.make_frozen, [1, 2]), frozenset)
    assert run(ex.distinct_count, [1, 2, 2, 3]) == 3


def test_membership_drills():
    s = {1, 2}
    assert run(ex.contains, s, 1) is True
    assert run(ex.contains, s, 9) is False
    assert run(ex.size, s) == 2


def test_editing_drills():
    s = {1}
    run(ex.add_one, s, 2)
    assert s == {1, 2}
    run(ex.add_many, s, [3, 4])
    assert s == {1, 2, 3, 4}
    run(ex.remove_safely, s, 1)
    assert s == {2, 3, 4}
    run(ex.remove_safely, s, 99)
    assert s == {2, 3, 4}, "discard must not raise on a missing member"
    run(ex.clear_all, s)
    assert s == set()


def test_algebra_drills():
    a, b = {1, 2, 3}, {3, 4}
    assert run(ex.union, a, b) == {1, 2, 3, 4}
    assert run(ex.intersection, a, b) == {3}
    assert run(ex.difference, a, b) == {1, 2}
    assert run(ex.symmetric_difference, a, b) == {1, 2, 4}
    assert run(ex.is_subset, {1, 2}, a) is True
    assert run(ex.is_subset, {9}, a) is False
    assert run(ex.is_superset, a, {1, 2}) is True
    assert run(ex.is_disjoint, a, {9}) is True
    assert run(ex.is_disjoint, a, {1}) is False
    assert run(ex.union_with_list, a, [5]) == {1, 2, 3, 5}
    assert a == {1, 2, 3}, "the algebra drills must not modify their inputs"


def test_ordering_drills():
    s = {3, 1, 2}
    assert run(ex.sorted_members, s) == [1, 2, 3]
    assert run(ex.largest, s) == 3
    assert run(ex.smallest, s) == 1
    assert run(ex.total, s) == 6
    assert run(ex.dedupe_keep_order, [3, 1, 3, 2]) == [3, 1, 2]


def test_idiom_drills():
    assert run(ex.has_duplicates, [1, 2, 1]) is True
    assert run(ex.has_duplicates, [1, 2]) is False
    assert run(ex.first_repeated, [1, 2, 1]) == 1
    assert run(ex.first_repeated, [1, 2]) is None
    assert run(ex.only_in_first, [1, 2, 3], [3]) == {1, 2}
    assert run(ex.shared_values, [1, 2], [2, 3]) == {2}
    assert run(ex.count_present, [1, 2, 3], [2, 3, 9]) == 2
    assert run(ex.is_pangram, "the quick brown fox jumps over the lazy dog") is True
    assert run(ex.is_pangram, "hello") is False
    assert run(ex.visited_cells, [(0, 0), (0, 1), (0, 0)]) == 2
