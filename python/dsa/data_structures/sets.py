"""Lesson 5: set — O(1) membership, dedupe, and set algebra.

Run it:  python -m dsa.data_structures.sets

A set is an unordered collection of distinct hashable values. It is a dict
without the values, and it has the same rules: str, int and tuples of hashables
are fine; a list can never be a member.

COMPLEXITY (average)
    x in s, s.add(x), s.discard(x)      O(1)      <- the reason sets exist
    len(s)                               O(1)
    a | b, a & b, a - b, a ^ b           O(len(a) + len(b))
    iterating                            O(n)
    sorted(s)                            O(n log n) -> returns a LIST

SET VS LIST
    `x in list` is O(n); `x in set` is O(1). Converting a list to a set to do
    many lookups is one of the most common optimizations in interviews.

SET VS DICT
    Use a set for "have I seen this". Use a dict when you also need to remember
    something about it (an index, a count).
"""


# --- 1. Creating -----------------------------------------------------------

def creating() -> dict[str, object]:
    # TRAP: {} is an empty DICT. The empty set has no literal.
    empty = set()
    empty_braces_type = type({}).__name__     # 'dict'
    literal = {1, 2, 3}
    from_list = set([1, 2, 2, 3])             # {1, 2, 3}  duplicates collapse
    from_string = set("banana")               # {'b', 'a', 'n'}
    comprehension = {x * x for x in range(4)}  # {0, 1, 4, 9}
    frozen = frozenset([1, 2])                # immutable, so itself hashable
    set_of_tuples = {(0, 0), (1, 2)}          # tuples are fine as members
    return {"empty": empty, "empty_braces_type": empty_braces_type,
            "literal": literal, "from_list": from_list,
            "from_string": from_string, "comprehension": comprehension,
            "frozen": frozen, "set_of_tuples": set_of_tuples,
            "dedupe_len": len(from_list)}     # 3


# --- 2. Membership and editing ---------------------------------------------

def editing() -> dict[str, object]:
    s = {1, 2, 3}
    s.add(4)             # no-op if already present
    s.add(4)
    s.discard(9)         # silent when missing  <- prefer this
    removed_raises = False
    try:
        s.remove(99)     # raises KeyError when missing
    except KeyError:
        removed_raises = True
    popped = s.pop()     # removes an ARBITRARY element (sets are unordered)
    s.update([7, 8])     # add many
    return {"s": s, "removed_raises": removed_raises,
            "popped_was_in_set": popped in {1, 2, 3, 4},
            "contains": 7 in s, "len": len(s)}


# --- 3. Set algebra --------------------------------------------------------

def algebra() -> dict[str, object]:
    a, b = {1, 2, 3}, {3, 4}
    return {
        "union": a | b,                   # {1, 2, 3, 4}
        "union_method": a.union(b),       # same; the method accepts any iterable
        "intersection": a & b,            # {3}
        "difference": a - b,              # {1, 2}       in a, not in b
        "difference_rev": b - a,          # {4}          order matters
        "symmetric": a ^ b,               # {1, 2, 4}    in exactly one
        "is_subset": {1, 2} <= a,         # True
        "is_strict_subset": {1, 2} < a,   # True
        "is_superset": a >= {1, 2},       # True
        "disjoint": a.isdisjoint({9}),    # True   no shared elements
        # The operators need a set on both sides; the methods take any iterable.
        "union_with_list": a.union([5]),  # {1, 2, 3, 5}
    }


# --- 4. Ordering: there is none ---------------------------------------------

def ordering() -> dict[str, object]:
    s = {3, 1, 2}
    return {
        "sorted_list": sorted(s),         # [1, 2, 3]   a LIST, not a set
        "max": max(s),                    # 3
        "min": min(s),                    # 1
        "sum": sum(s),                    # 6
        # A set loses original order. To dedupe AND keep order, use a dict.
        "set_dedupe": set("banana"),              # unordered
        "ordered_dedupe": list(dict.fromkeys("banana")),   # ['b', 'a', 'n']
    }


# --- 5. Interview idioms ---------------------------------------------------

def has_duplicates(a: list) -> bool:
    """A set's length tells you immediately. O(n) time, O(n) space."""
    return len(set(a)) != len(a)


def first_repeated(a: list):
    """The "have I seen this" pattern. O(n) time, O(n) space."""
    seen = set()
    for x in a:
        if x in seen:
            return x
        seen.add(x)
    return None


def common_elements(a: list, b: list) -> set:
    """Intersection beats a nested loop: O(n + m) instead of O(n * m)."""
    return set(a) & set(b)


def fast_lookup_demo(haystack: list[int], needles: list[int]) -> int:
    """Converting to a set first turns O(n * m) into O(n + m)."""
    lookup = set(haystack)
    return sum(1 for n in needles if n in lookup)


def longest_consecutive(nums: list[int]) -> int:
    """A set makes O(n) possible: only start counting at a run's first number."""
    pool = set(nums)
    best = 0
    for n in pool:
        if n - 1 in pool:
            continue          # not the start of a run
        length = 1
        while n + length in pool:
            length += 1
        best = max(best, length)
    return best


def visited_grid_demo() -> int:
    """Tuples in a set: how every grid traversal tracks where it has been."""
    visited: set[tuple[int, int]] = set()
    for cell in [(0, 0), (0, 1), (0, 0)]:
        visited.add(cell)
    return len(visited)      # 2


if __name__ == "__main__":
    for name, fn in [("creating", creating), ("editing", editing),
                     ("algebra", algebra), ("ordering", ordering)]:
        print(f"--- {name}")
        for k, v in fn().items():
            print(f"  {k:<22} {v!r}")
    print("--- idioms")
    print(f"  has_duplicates       {has_duplicates([1, 2, 1])}")
    print(f"  common_elements      {common_elements([1, 2], [2, 3])}")
    print(f"  longest_consecutive  {longest_consecutive([100, 4, 200, 1, 3, 2])}")
