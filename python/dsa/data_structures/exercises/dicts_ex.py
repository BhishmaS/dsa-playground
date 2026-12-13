"""Lesson 4 drills: dict. One operation each.

Run: pytest tests/test_dicts.py -v
Where a docstring names an operation, use that one.
"""
from collections import defaultdict  # noqa: F401  (needed by some drills)

# ===========================================================================
# 1. Creating
# ===========================================================================


def make_empty() -> dict:
    """An empty dict."""
    raise NotImplementedError


def from_pairs(pairs: list[tuple]) -> dict:
    """Build a dict from (key, value) pairs. Use dict()."""
    raise NotImplementedError


def from_two_lists(keys: list, values: list) -> dict:
    """Pair them up into a dict. Use dict() and zip."""
    raise NotImplementedError


def with_same_default(keys: list, default) -> dict:
    """Every key mapped to the same value. Use dict.fromkeys."""
    raise NotImplementedError


def char_to_code(s: str) -> dict[str, int]:
    """Each character mapped to its ord(). Use a dict comprehension.
    char_to_code("ab") -> {'a': 97, 'b': 98}"""
    raise NotImplementedError


def keep_above(d: dict, threshold: int) -> dict:
    """Only the entries whose value is greater than threshold.
    Use a dict comprehension over items()."""
    raise NotImplementedError


def invert(d: dict) -> dict:
    """Values become keys and keys become values. Use a dict comprehension."""
    raise NotImplementedError


# ===========================================================================
# 2. Reading
# ===========================================================================


def get_value(d: dict, k):
    """d[k]. Assume k is present."""
    raise NotImplementedError


def get_or_none(d: dict, k):
    """The value, or None when missing. Use get."""
    raise NotImplementedError


def get_or_default(d: dict, k, default):
    """The value, or default when missing. Use get with two arguments."""
    raise NotImplementedError


def has_key(d: dict, k) -> bool:
    """Whether k is a key. Use in."""
    raise NotImplementedError


def has_value(d: dict, v) -> bool:
    """Whether v appears as a VALUE. Use in with .values()."""
    raise NotImplementedError


def size(d: dict) -> int:
    """How many entries. Use len."""
    raise NotImplementedError


def get_and_insert(d: dict, k, default):
    """Return d[k], inserting default first if k is missing. Use setdefault.
    Mutates d."""
    raise NotImplementedError


# ===========================================================================
# 3. Writing and removing
# ===========================================================================


def put(d: dict, k, v) -> None:
    """Set d[k] = v, in place."""
    raise NotImplementedError


def merge_into(d: dict, other: dict) -> None:
    """Copy other's entries into d, in place. Use update."""
    raise NotImplementedError


def merged_copy(a: dict, b: dict) -> dict:
    """A NEW dict with both, b winning on conflicts. Use the | operator."""
    raise NotImplementedError


def remove_key(d: dict, k):
    """Remove k and RETURN its value. Use pop."""
    raise NotImplementedError


def remove_key_safely(d: dict, k, default):
    """Remove k and return its value, or default when absent.
    Use pop with two arguments."""
    raise NotImplementedError


def remove_last(d: dict) -> tuple:
    """Remove and return the most recently inserted pair. Use popitem."""
    raise NotImplementedError


def clear_all(d: dict) -> None:
    """Remove everything. Use clear."""
    raise NotImplementedError


# ===========================================================================
# 4. Iterating
# ===========================================================================


def all_keys(d: dict) -> list:
    """The keys as a list."""
    raise NotImplementedError


def all_values(d: dict) -> list:
    """The values as a list."""
    raise NotImplementedError


def all_items(d: dict) -> list[tuple]:
    """The (key, value) pairs as a list."""
    raise NotImplementedError


def sum_values(d: dict) -> int:
    """Total of the values. Use sum."""
    raise NotImplementedError


def key_with_largest_value(d: dict):
    """The key whose value is biggest. Use max with key=d.get."""
    raise NotImplementedError


def sorted_by_key(d: dict) -> list[tuple]:
    """Items sorted by key. Use sorted on items()."""
    raise NotImplementedError


def sorted_by_value_desc(d: dict) -> list[tuple]:
    """Items sorted by value, largest first. Use sorted with key=."""
    raise NotImplementedError


def top_n_by_value(d: dict, n: int) -> list[tuple]:
    """The n items with the biggest values, largest first."""
    raise NotImplementedError


def shared_keys(a: dict, b: dict) -> set:
    """Keys present in both. Use the & operator on .keys()."""
    raise NotImplementedError


# ===========================================================================
# 5. Counting and grouping
# ===========================================================================


def count_chars(s: str) -> dict[str, int]:
    """Frequency of each character. Use get with a default of 0.
    count_chars("aba") -> {'a': 2, 'b': 1}"""
    raise NotImplementedError


def count_chars_defaultdict(s: str) -> dict[str, int]:
    """Same result, built with defaultdict(int). Return a PLAIN dict."""
    raise NotImplementedError


def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """Words grouped by their first letter, using setdefault.
    group_by_first_letter(["ant","ape","bee"]) -> {'a': ['ant','ape'], 'b': ['bee']}"""
    raise NotImplementedError


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """Words grouped by length, built with defaultdict(list).
    Return a PLAIN dict."""
    raise NotImplementedError


def index_map(a: list) -> dict:
    """Each value mapped to its index. Use enumerate in a comprehension.
    index_map(['x','y']) -> {'x': 0, 'y': 1}"""
    raise NotImplementedError


def first_duplicate(a: list):
    """The first value that appears twice, or None.
    Track what you have seen in a dict or set."""
    raise NotImplementedError


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Indexes of the two numbers adding to target, or None.
    One pass, storing value -> index as you go.
    two_sum([2, 7, 11], 9) -> (0, 1)"""
    raise NotImplementedError
