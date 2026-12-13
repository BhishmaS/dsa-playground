"""Lesson 1 drills: every list operation, one function each.

These are API drills, not algorithm puzzles. Each one is a one-liner or close to
it. The point is muscle memory: when you need "sort by two keys" or "slice every
other element", your fingers should know it without thinking.

Algorithm practice happens on LeetCode. This file is the vocabulary.

How to use it:
  1. Replace each `raise NotImplementedError` with the operation named in the docstring.
  2. Run: pytest tests/test_lists.py -v
  3. Unsolved drills show as skipped. Solved ones must pass.

Where a docstring names an operation ("use a slice", "use sorted with key="),
use that one even if another would work. The drill is the operation.
"""

import copy

# ===========================================================================
# 1. Creating
# ===========================================================================


def make_empty() -> list:
    emptyList = []
    return emptyList


def make_zeros(n: int) -> list[int]:
    zerosList = [0] * n
    return zerosList


def make_range(start: int, stop: int) -> list[int]:
    """start up to but excluding stop. Use list(range(...)).
    make_range(2, 5) -> [2, 3, 4]"""
    rangeList = list(range(start, stop))
    return rangeList


def make_squares(n: int) -> list[int]:
    """Squares of 0..n-1. Use a list comprehension.
    make_squares(4) -> [0, 1, 4, 9]"""
    return [i * i for i in range(n)]


def make_evens(n: int) -> list[int]:
    """Even numbers below n. Use a comprehension with an if.
    make_evens(7) -> [0, 2, 4, 6]"""
    evenNumbers = []
    for i in range(n):
        if i % 2 == 0:
            evenNumbers.append(i)

    return evenNumbers


def make_grid(rows: int, cols: int) -> list[list[int]]:
    """A rows x cols grid of zeros with INDEPENDENT rows.
    Use a comprehension, not [[0] * cols] * rows."""
    return [[0 for i in range(cols)] for j in range(rows)]


def from_string(s: str) -> list[str]:
    """The characters of s. from_string("abc") -> ['a', 'b', 'c']"""
    return list(s)


# ===========================================================================
# 2. Indexing and slicing  (all of these use a slice or an index)
# ===========================================================================


def first(a: list):
    """The first element."""
    return a[0]


def last(a: list):
    """The last element. Use a negative index, not len(a) - 1."""
    return a[len(a) - 1]


def first_n(a: list, n: int) -> list:
    """The first n elements. first_n([1,2,3,4], 2) -> [1, 2]"""
    return a[:n]


def last_n(a: list, n: int) -> list:
    """The last n elements. Use a negative start.
    last_n([1,2,3,4], 2) -> [3, 4]"""
    return a[len(a) - n:]


def middle(a: list, i: int, j: int) -> list:
    """Elements from i up to but excluding j."""
    return a[i:j]


def drop_first_and_last(a: list) -> list:
    """Everything except the ends. drop_first_and_last([1,2,3,4]) -> [2, 3]"""
    a.pop()
    a.pop(0)
    return a


def every_other(a: list) -> list:
    """Every second element from the start. Use a step.
    every_other([1,2,3,4,5]) -> [1, 3, 5]"""
    return a[::2]


def reversed_copy(a: list) -> list:
    """A reversed NEW list. Use a slice with a negative step."""
    return a[::-1]


def rotated_copy(a: list, k: int) -> list:
    """A new list starting at index k, wrapping around. Use two slices joined.
    rotated_copy([1,2,3,4,5], 2) -> [3, 4, 5, 1, 2]"""
    copy = a[k:]
    copy.extend(a[:k])
    return copy


def replace_slice(a: list, i: int, j: int, items: list) -> None:
    """Replace a[i:j] with items, IN PLACE. Assign to the slice."""
    raise NotImplementedError


# ===========================================================================
# 3. Adding and removing  (all IN PLACE, return None)
# ===========================================================================


def add_one(a: list, x) -> None:
    """Add x to the end. Use append."""
    raise NotImplementedError


def add_many(a: list, items: list) -> None:
    """Add every element of items to the end. Use extend, not append."""
    raise NotImplementedError


def add_at_front(a: list, x) -> None:
    """Put x at the front. Use insert."""
    raise NotImplementedError


def remove_last(a: list):
    """Remove the last element and RETURN it. Use pop."""
    raise NotImplementedError


def remove_at(a: list, i: int):
    """Remove the element at index i and RETURN it. Use pop with an argument."""
    raise NotImplementedError


def remove_value(a: list, x) -> None:
    """Remove the FIRST occurrence of x. Use remove."""
    raise NotImplementedError


def remove_all_of(a: list, x) -> None:
    """Remove EVERY occurrence of x, in place.
    Hint: assign to the whole slice, a[:] = ..., so the caller sees it."""
    raise NotImplementedError


def empty_it(a: list) -> None:
    """Remove everything. Use clear."""
    raise NotImplementedError


# ===========================================================================
# 4. Searching
# ===========================================================================


def contains(a: list, x) -> bool:
    """Whether x is present. Use the in operator."""
    raise NotImplementedError


def index_of(a: list, x) -> int:
    """Index of the first x, or -1 if absent.
    index never returns -1, it raises: guard with in, or catch ValueError."""
    raise NotImplementedError


def count_of(a: list, x) -> int:
    """How many times x appears. Use count."""
    raise NotImplementedError


def all_indexes_of(a: list, x) -> list[int]:
    """Every index where x appears. Use enumerate in a comprehension.
    all_indexes_of([1,2,1], 1) -> [0, 2]"""
    raise NotImplementedError


# ===========================================================================
# 5. Sorting
# ===========================================================================


def sort_in_place(a: list) -> None:
    """Sort a ascending, IN PLACE. Use .sort()."""
    raise NotImplementedError


def sorted_copy(a: list) -> list:
    """A sorted NEW list, leaving a untouched. Use sorted()."""
    raise NotImplementedError


def sorted_desc(a: list) -> list:
    """Sorted descending. Use sorted with reverse=."""
    raise NotImplementedError


def sorted_by_length(words: list[str]) -> list[str]:
    """Sorted by string length. Use sorted with key=.
    sorted_by_length(["ccc", "a", "bb"]) -> ['a', 'bb', 'ccc']"""
    raise NotImplementedError


def sorted_by_second(pairs: list[tuple]) -> list[tuple]:
    """Sorted by the second item of each tuple. Use key= with a lambda."""
    raise NotImplementedError


def sorted_by_two_keys(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Sort by score DESCENDING, then name ASCENDING.
    Use a key returning a tuple, and negate the score.
    [("bob", 90), ("amy", 90), ("cal", 80)] -> [("amy",90), ("bob",90), ("cal",80)]"""
    raise NotImplementedError


def reverse_in_place(a: list) -> None:
    """Reverse a IN PLACE. Use .reverse(), not a slice."""
    raise NotImplementedError


# ===========================================================================
# 6. Aggregating
# ===========================================================================


def total(a: list[int]) -> int:
    """Sum of a. Use sum."""
    raise NotImplementedError


def minimum(a: list[int]) -> int:
    """Smallest element. Use min."""
    raise NotImplementedError


def maximum(a: list[int]) -> int:
    """Largest element. Use max."""
    raise NotImplementedError


def average(a: list[int]) -> float:
    """Mean of a. Use sum and len."""
    raise NotImplementedError


def longest_word(words: list[str]) -> str:
    """The longest string. Use max with key=."""
    raise NotImplementedError


def any_negative(a: list[int]) -> bool:
    """Whether any element is negative. Use any with a generator."""
    raise NotImplementedError


def all_positive(a: list[int]) -> bool:
    """Whether every element is positive. Use all."""
    raise NotImplementedError


def count_matching(a: list[int], threshold: int) -> int:
    """How many elements are greater than threshold.
    Use sum over a generator of booleans."""
    raise NotImplementedError


# ===========================================================================
# 7. Iterating
# ===========================================================================


def index_value_pairs(a: list) -> list[tuple[int, object]]:
    """(index, value) for each element. Use enumerate.
    index_value_pairs(['x','y']) -> [(0, 'x'), (1, 'y')]"""
    raise NotImplementedError


def pair_up(a: list, b: list) -> list[tuple]:
    """Element-wise pairs of a and b. Use zip.
    pair_up([1,2], ['a','b']) -> [(1, 'a'), (2, 'b')]"""
    raise NotImplementedError


def adjacent_pairs(a: list) -> list[tuple]:
    """Each element paired with the next.
    adjacent_pairs([1,2,3]) -> [(1, 2), (2, 3)]"""
    raise NotImplementedError


def flatten(nested: list[list]) -> list:
    """One flat list. Use a comprehension with two for clauses.
    flatten([[1,2],[3]]) -> [1, 2, 3]"""
    raise NotImplementedError


# ===========================================================================
# 8. Transforming  (all return NEW lists)
# ===========================================================================


def doubled(a: list[int]) -> list[int]:
    """Each element times two. Use a comprehension."""
    raise NotImplementedError


def evens_only(a: list[int]) -> list[int]:
    """Only the even elements. Use a comprehension with an if."""
    raise NotImplementedError


def to_strings(a: list[int]) -> list[str]:
    """Each element as a string. Use a comprehension (or map)."""
    raise NotImplementedError


def unique_preserve_order(a: list) -> list:
    """Duplicates removed, first-seen order kept.
    set() loses order: use dict.fromkeys.
    unique_preserve_order([3,1,3,2,1]) -> [3, 1, 2]"""
    raise NotImplementedError


def concatenate(a: list, b: list) -> list:
    """a followed by b, as a new list. Use +."""
    raise NotImplementedError


def shallow_copy(a: list) -> list:
    """A copy whose outer list is new but inner objects are shared."""
    raise NotImplementedError


def deep_copy(a: list) -> list:
    """A fully independent copy. Use the copy module (imported above)."""
    raise NotImplementedError
