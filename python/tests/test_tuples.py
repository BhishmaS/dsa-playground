from dsa.data_structures import tuples as T
from dsa.data_structures.exercises import tuples_ex as ex
from tests.drills import run


# ===========================================================================
# Walkthrough
# ===========================================================================

def test_creating_single_comma_trap():
    r = T.creating()
    assert r["single"] == (5,)
    assert r["single_len"] == 1
    assert r["not_a_tuple"] == 5, "parentheses alone do not make a tuple"
    assert not isinstance(r["not_a_tuple"], tuple)
    assert r["no_parens"] == (1, 2), "the comma makes the tuple"


def test_unpacking():
    r = T.unpacking()
    assert (r["x"], r["y"]) == (3, 4)
    assert r["swapped"] == (2, 1)
    assert r["first"] == 1 and r["rest"] == [2, 3, 4]
    assert r["init"] == [1, 2, 3] and r["last"] == 4
    assert (r["head"], r["tail"]) == (1, 4)
    assert (r["p"], r["q"], r["r"]) == (1, 2, 3)


def test_multiple_return_values():
    assert T.divide_with_remainder(7, 2) == (3, 1)


def test_hashability():
    r = T.hashability()
    assert r["cost"] == 9
    assert r["seen"] is True
    assert r["list_hashable"] is False, "a list can never be a key"
    assert r["nested_list_hashable"] is False, "a tuple holding a list is unhashable"
    assert r["mutable_inside"] == (1, [2, 3, 4]), "a mutable element can still change"


def test_comparing():
    r = T.comparing()
    assert r["lt"] is True
    assert r["shorter_first"] is True
    assert r["sorted_pairs"] == [("amy", 90), ("bob", 90), ("cal", 80)]
    assert r["ranked"] == [("amy", 90), ("bob", 90), ("cal", 80)]
    assert r["min_pair"] == (1, "z")


def test_methods():
    r = T.methods()
    assert r["count"] == 2
    assert r["index"] == 0
    assert r["concat"] == (3, 1, 3, 2, 9)
    assert r["sorted_list"] == [1, 2, 3, 3]
    assert isinstance(r["sorted_list"], list), "sorted() always returns a list"
    assert r["sorted_tuple"] == (1, 2, 3, 3)


def test_namedtuple():
    r = T.named()
    assert r["by_name"] == 3
    assert r["by_index"] == 4
    assert r["is_tuple"] is True
    assert dict(r["as_dict"]) == {"x": 3, "y": 4}
    assert tuple(r["replaced"]) == (9, 4)


def test_idioms():
    assert T.memo_key_demo() == 20
    groups = T.group_by_signature(["eat", "tea", "tan"])
    assert groups[("a", "e", "t")] == ["eat", "tea"]
    assert groups[("a", "n", "t")] == ["tan"]


# ===========================================================================
# Drills
# ===========================================================================

def test_creating_drills():
    assert run(ex.make_pair, 1, 2) == (1, 2)
    assert run(ex.make_empty) == ()
    single = run(ex.make_single, 5)
    assert single == (5,) and len(single) == 1
    assert run(ex.from_list, [1, 2]) == (1, 2)
    assert run(ex.to_list, (1, 2)) == [1, 2]
    assert run(ex.repeat_tuple, (0,), 3) == (0, 0, 0)
    assert run(ex.concat, (1,), (2, 3)) == (1, 2, 3)


def test_unpack_pair():
    assert run(ex.unpack_pair, (3, 4)) == (4, 3)


def test_swap():
    assert run(ex.swap, 1, 2) == (2, 1)


def test_star_unpacking():
    assert run(ex.head_and_rest, (1, 2, 3)) == (1, [2, 3])
    assert run(ex.init_and_last, (1, 2, 3)) == ([1, 2], 3)
    assert run(ex.first_and_last, (1, 2, 3, 4)) == (1, 4)


def test_multi_return():
    assert run(ex.min_and_max, [3, 1, 2]) == (1, 3)
    assert run(ex.divide_and_remainder, 7, 2) == (3, 1)


def test_is_hashable():
    assert run(ex.is_hashable, (1, 2)) is True
    assert run(ex.is_hashable, [1, 2]) is False
    assert run(ex.is_hashable, (1, [2])) is False
    assert run(ex.is_hashable, "abc") is True


def test_tuple_keys():
    assert run(ex.coordinate_map, [(0, 0), (1, 2)]) == {(0, 0): 0, (1, 2): 1}
    assert run(ex.seen_set, [(0, 0), (1, 2), (0, 0)]) == {(0, 0), (1, 2)}


def test_anagram_key():
    assert run(ex.anagram_key, "tea") == ("a", "e", "t")
    assert run(ex.anagram_key, "eat") == run(ex.anagram_key, "tea")


def test_sorting_drills():
    assert run(ex.sort_pairs, [(2, "a"), (1, "z")]) == [(1, "z"), (2, "a")]
    assert run(ex.sort_by_second, [("a", 3), ("b", 1)]) == [("b", 1), ("a", 3)]
    assert run(ex.sort_by_score_then_name,
               [("bob", 90), ("amy", 90), ("cal", 80)]) == [
        ("amy", 90), ("bob", 90), ("cal", 80)]
    assert run(ex.highest_scorer, [("a", 1), ("b", 9)]) == ("b", 9)
    assert run(ex.smallest_pair, [(2, "a"), (1, "z")]) == (1, "z")


def test_method_drills():
    t = (3, 1, 3, 2)
    assert run(ex.count_in, t, 3) == 2
    assert run(ex.index_in, t, 3) == 0
    assert run(ex.contains, t, 2) is True
    assert run(ex.contains, t, 9) is False
    assert run(ex.slice_of, t, 1, 3) == (1, 3)
    assert run(ex.sorted_as_tuple, t) == (1, 2, 3, 3)
    assert run(ex.replace_at, (1, 2, 3), 1, 9) == (1, 9, 3)


def test_namedtuple_drills():
    p = run(ex.make_point, 3, 4)
    assert tuple(p) == (3, 4)
    assert run(ex.point_x, ex.Point(3, 4)) == 3
    assert run(ex.point_as_dict, ex.Point(3, 4)) == {"x": 3, "y": 4}
    assert tuple(run(ex.point_moved, ex.Point(3, 4), 9)) == (9, 4)


def test_idiom_drills():
    assert run(ex.enumerate_pairs, ["x", "y"]) == [(0, "x"), (1, "y")]
    assert run(ex.zip_to_tuples, [1, 2], ["a", "b"]) == [(1, "a"), (2, "b")]
    assert run(ex.unzip, [(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])
    groups = run(ex.group_anagrams, ["eat", "tea", "tan"])
    assert groups[("a", "e", "t")] == ["eat", "tea"]
    assert groups[("a", "n", "t")] == ["tan"]
