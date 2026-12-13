"""Lesson 3 drills: tuples. One operation each.

Run: pytest tests/test_tuples.py -v
Where a docstring names an operation, use that one.
"""
from collections import namedtuple

# ===========================================================================
# 1. Creating
# ===========================================================================


def make_pair(a, b) -> tuple:
    """A two-element tuple."""
    raise NotImplementedError


def make_empty() -> tuple:
    """An empty tuple."""
    raise NotImplementedError


def make_single(x) -> tuple:
    """A ONE-element tuple. Remember the trailing comma.
    make_single(5) -> (5,)  and len must be 1"""
    raise NotImplementedError


def from_list(a: list) -> tuple:
    """The list as a tuple. Use tuple()."""
    raise NotImplementedError


def to_list(t: tuple) -> list:
    """The tuple as a list. Use list()."""
    raise NotImplementedError


def repeat_tuple(t: tuple, n: int) -> tuple:
    """t repeated n times. Use *."""
    raise NotImplementedError


def concat(t1: tuple, t2: tuple) -> tuple:
    """t1 followed by t2. Use +."""
    raise NotImplementedError


# ===========================================================================
# 2. Unpacking
# ===========================================================================


def unpack_pair(t: tuple) -> tuple:
    """Unpack t into two names, then return them swapped.
    unpack_pair((3, 4)) -> (4, 3). Use unpacking, not indexing."""
    raise NotImplementedError


def swap(a, b) -> tuple:
    """Return (b, a) using tuple assignment, with no temp variable."""
    raise NotImplementedError


def head_and_rest(t: tuple) -> tuple:
    """(first element, list of the rest). Use star unpacking.
    head_and_rest((1, 2, 3)) -> (1, [2, 3])"""
    raise NotImplementedError


def init_and_last(t: tuple) -> tuple:
    """(list of all but last, last element). Use star unpacking.
    init_and_last((1, 2, 3)) -> ([1, 2], 3)"""
    raise NotImplementedError


def first_and_last(t: tuple) -> tuple:
    """(first, last), ignoring the middle. Use star unpacking with _.
    first_and_last((1, 2, 3, 4)) -> (1, 4)"""
    raise NotImplementedError


def min_and_max(a: list[int]) -> tuple[int, int]:
    """Return both as a tuple: several return values ARE a tuple."""
    raise NotImplementedError


def divide_and_remainder(a: int, b: int) -> tuple[int, int]:
    """(quotient, remainder) returned as a tuple."""
    raise NotImplementedError


# ===========================================================================
# 3. Hashability
# ===========================================================================


def is_hashable(x) -> bool:
    """Whether hash(x) works. Try it and catch TypeError.
    is_hashable((1, 2)) -> True;  is_hashable([1, 2]) -> False"""
    raise NotImplementedError


def coordinate_map(points: list[tuple[int, int]]) -> dict:
    """A dict mapping each point tuple to its index.
    coordinate_map([(0,0), (1,2)]) -> {(0,0): 0, (1,2): 1}"""
    raise NotImplementedError


def seen_set(points: list[tuple[int, int]]) -> set:
    """The points as a set, for O(1) "have I been here" checks."""
    raise NotImplementedError


def anagram_key(word: str) -> tuple:
    """A hashable signature that is equal for anagrams.
    Sort the characters and make a tuple. anagram_key("tea") -> ('a','e','t')"""
    raise NotImplementedError


# ===========================================================================
# 4. Comparing and sorting
# ===========================================================================


def sort_pairs(pairs: list[tuple]) -> list[tuple]:
    """Sorted element by element, with no key. Use sorted."""
    raise NotImplementedError


def sort_by_second(pairs: list[tuple]) -> list[tuple]:
    """Sorted by the second element. Use key=."""
    raise NotImplementedError


def sort_by_score_then_name(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Score DESCENDING, then name ASCENDING. Use a tuple key and negate the score.
    [("bob",90),("amy",90),("cal",80)] -> [("amy",90),("bob",90),("cal",80)]"""
    raise NotImplementedError


def highest_scorer(people: list[tuple[str, int]]) -> tuple[str, int]:
    """The person with the biggest score. Use max with key=."""
    raise NotImplementedError


def smallest_pair(pairs: list[tuple]) -> tuple:
    """The smallest tuple compared element by element. Use min with no key."""
    raise NotImplementedError


# ===========================================================================
# 5. Methods
# ===========================================================================


def count_in(t: tuple, x) -> int:
    """How many times x appears. Use count."""
    raise NotImplementedError


def index_in(t: tuple, x) -> int:
    """Index of the first x. Use index."""
    raise NotImplementedError


def contains(t: tuple, x) -> bool:
    """Whether x is present. Use in."""
    raise NotImplementedError


def slice_of(t: tuple, i: int, j: int) -> tuple:
    """t[i:j]."""
    raise NotImplementedError


def sorted_as_tuple(t: tuple) -> tuple:
    """t's elements sorted, as a TUPLE. sorted() gives a list, so convert."""
    raise NotImplementedError


def replace_at(t: tuple, i: int, x) -> tuple:
    """A new tuple with position i replaced.
    Tuples are immutable: go via a list, or slice around it.
    replace_at((1, 2, 3), 1, 9) -> (1, 9, 3)"""
    raise NotImplementedError


# ===========================================================================
# 6. namedtuple
# ===========================================================================

Point = namedtuple("Point", ["x", "y"])


def make_point(x: int, y: int) -> Point:
    """A Point using the namedtuple defined above."""
    raise NotImplementedError


def point_x(p: Point) -> int:
    """p's x, BY NAME."""
    raise NotImplementedError


def point_as_dict(p: Point) -> dict:
    """p as a dict. Use _asdict (and dict() it so == compares cleanly)."""
    raise NotImplementedError


def point_moved(p: Point, new_x: int) -> Point:
    """A copy of p with a different x. Use _replace."""
    raise NotImplementedError


# ===========================================================================
# 7. Idioms
# ===========================================================================


def enumerate_pairs(a: list) -> list[tuple]:
    """(index, value) tuples. Use enumerate and list()."""
    raise NotImplementedError


def zip_to_tuples(a: list, b: list) -> list[tuple]:
    """Element-wise tuples. Use zip and list()."""
    raise NotImplementedError


def unzip(pairs: list[tuple]) -> tuple[list, list]:
    """The inverse of zip: ([firsts], [seconds]).
    Use zip(*pairs) and convert each half to a list.
    unzip([(1,'a'), (2,'b')]) -> ([1, 2], ['a', 'b'])"""
    raise NotImplementedError


def group_anagrams(words: list[str]) -> dict[tuple, list[str]]:
    """Map each anagram signature to its words, using setdefault.
    group_anagrams(["eat","tea","tan"]) -> {('a','e','t'): ['eat','tea'],
                                            ('a','n','t'): ['tan']}"""
    raise NotImplementedError
