"""Lesson 5 drills: set. One operation each.

Run: pytest tests/test_sets.py -v
Where a docstring names an operation, use that one.
"""

# ===========================================================================
# 1. Creating
# ===========================================================================


def make_empty() -> set:
    """An EMPTY set. Careful: {} gives a dict."""
    raise NotImplementedError


def from_list(a: list) -> set:
    """The list as a set, duplicates collapsed. Use set()."""
    raise NotImplementedError


def from_string(s: str) -> set:
    """The distinct characters of s."""
    raise NotImplementedError


def squares_set(n: int) -> set:
    """Squares of 0..n-1. Use a set comprehension.
    squares_set(4) -> {0, 1, 4, 9}"""
    raise NotImplementedError


def make_frozen(a: list) -> frozenset:
    """An immutable set. Use frozenset()."""
    raise NotImplementedError


def distinct_count(a: list) -> int:
    """How many distinct values a holds."""
    raise NotImplementedError


# ===========================================================================
# 2. Membership and editing
# ===========================================================================


def contains(s: set, x) -> bool:
    """Whether x is a member. Use in."""
    raise NotImplementedError


def add_one(s: set, x) -> None:
    """Add x, in place. Use add."""
    raise NotImplementedError


def add_many(s: set, items) -> None:
    """Add every item, in place. Use update."""
    raise NotImplementedError


def remove_safely(s: set, x) -> None:
    """Remove x if present, doing nothing when absent. Use discard, not remove."""
    raise NotImplementedError


def size(s: set) -> int:
    """How many members. Use len."""
    raise NotImplementedError


def clear_all(s: set) -> None:
    """Remove everything. Use clear."""
    raise NotImplementedError


# ===========================================================================
# 3. Set algebra
# ===========================================================================


def union(a: set, b: set) -> set:
    """Everything in either. Use |."""
    raise NotImplementedError


def intersection(a: set, b: set) -> set:
    """Only what is in both. Use &."""
    raise NotImplementedError


def difference(a: set, b: set) -> set:
    """In a but not in b. Use -."""
    raise NotImplementedError


def symmetric_difference(a: set, b: set) -> set:
    """In exactly one of them. Use ^."""
    raise NotImplementedError


def is_subset(a: set, b: set) -> bool:
    """Whether every member of a is in b. Use <=."""
    raise NotImplementedError


def is_superset(a: set, b: set) -> bool:
    """Whether a contains every member of b. Use >=."""
    raise NotImplementedError


def is_disjoint(a: set, b: set) -> bool:
    """Whether they share nothing. Use isdisjoint."""
    raise NotImplementedError


def union_with_list(s: set, a: list) -> set:
    """s combined with a plain list.
    The | operator needs sets on both sides, so use the union METHOD."""
    raise NotImplementedError


# ===========================================================================
# 4. Ordering
# ===========================================================================


def sorted_members(s: set) -> list:
    """The members sorted, as a list. Use sorted."""
    raise NotImplementedError


def largest(s: set):
    """The biggest member. Use max."""
    raise NotImplementedError


def smallest(s: set):
    """The smallest member. Use min."""
    raise NotImplementedError


def total(s: set) -> int:
    """Sum of the members. Use sum."""
    raise NotImplementedError


def dedupe_keep_order(a: list) -> list:
    """Duplicates removed, first-seen order KEPT.
    A set loses order, so use dict.fromkeys.
    dedupe_keep_order([3,1,3,2]) -> [3, 1, 2]"""
    raise NotImplementedError


# ===========================================================================
# 5. Idioms
# ===========================================================================


def has_duplicates(a: list) -> bool:
    """Whether a holds any repeated value. Compare len(set(a)) with len(a)."""
    raise NotImplementedError


def first_repeated(a: list):
    """The first value seen twice, or None. Track a `seen` set."""
    raise NotImplementedError


def only_in_first(a: list, b: list) -> set:
    """Values in a that are not in b, as a set."""
    raise NotImplementedError


def shared_values(a: list, b: list) -> set:
    """Values in both lists, as a set. Use an intersection, not a nested loop."""
    raise NotImplementedError


def count_present(haystack: list, needles: list) -> int:
    """How many needles appear in haystack.
    Convert haystack to a set FIRST so each lookup is O(1)."""
    raise NotImplementedError


def is_pangram(s: str) -> bool:
    """Whether s uses all 26 lowercase letters.
    Compare a set of s's letters against a set of 'abcdefghijklmnopqrstuvwxyz'."""
    raise NotImplementedError


def visited_cells(cells: list[tuple[int, int]]) -> int:
    """How many DISTINCT cells were visited. Tuples are hashable, so a set works."""
    raise NotImplementedError
