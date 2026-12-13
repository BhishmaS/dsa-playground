"""Lesson 3: tuple — immutable, hashable, and the reason dicts and sets work.

Run it:  python -m dsa.data_structures.tuples

A tuple is a fixed sequence. Indexing and slicing work exactly as on a list;
nothing can be added, removed or replaced. Because it cannot change, a tuple of
hashable things is itself HASHABLE, so it can be a dict key or a set member.
A list can never be either. That is the whole point of this lesson.

COMPLEXITY
    t[i], len(t)        O(1)
    x in t              O(n)
    t1 + t2             O(n + m)   builds a new tuple
    hash(t)             O(n)
    sorted(t)           O(n log n) -> returns a LIST
"""
from collections import namedtuple


# --- 1. Creating -----------------------------------------------------------

def creating() -> dict[str, object]:
    pair = (1, 2)
    no_parens = 1, 2             # parentheses are optional: the COMMA makes it
    empty = ()
    # TRAP: one element needs a trailing comma, or it is just a value.
    single = (5,)
    not_a_tuple = (5)            # this is the int 5
    from_list = tuple([1, 2, 3])
    nested = ((1, 2), (3, 4))
    return {"pair": pair, "no_parens": no_parens, "empty": empty,
            "single": single, "not_a_tuple": not_a_tuple,
            "from_list": from_list, "nested": nested,
            "single_len": len(single)}      # 1


# --- 2. Unpacking: the feature you will use most ---------------------------

def unpacking() -> dict[str, object]:
    point = (3, 4)
    x, y = point                       # basic unpacking

    a, b = 1, 2
    a, b = b, a                        # swap, no temp variable

    first, *rest = (1, 2, 3, 4)        # first=1, rest=[2, 3, 4]  (rest is a LIST)
    *init, last = (1, 2, 3, 4)         # init=[1, 2, 3], last=4
    head, *_, tail = (1, 2, 3, 4)      # _ by convention means "ignored"

    # Nested unpacking, straight out of enumerate(zip(...))
    (p, q), r = ((1, 2), 3)

    return {"x": x, "y": y, "swapped": (a, b), "first": first, "rest": rest,
            "init": init, "last": last, "head": head, "tail": tail,
            "p": p, "q": q, "r": r}


def divide_with_remainder(a: int, b: int) -> tuple[int, int]:
    """Returning several values IS returning a tuple. No out-params needed."""
    return a // b, a % b


# --- 3. Immutability and hashability ---------------------------------------

def hashability() -> dict[str, object]:
    # A tuple of hashables can be a dict key or a set member.
    grid_costs = {(0, 0): 5, (1, 2): 9}
    visited = {(0, 0), (1, 2)}

    # Lists cannot: hash(["a"]) raises TypeError.
    list_hashable = True
    try:
        hash([1, 2])
    except TypeError:
        list_hashable = False

    # Nor can a tuple that CONTAINS a list.
    nested_list_hashable = True
    try:
        hash((1, [2]))
    except TypeError:
        nested_list_hashable = False

    # Immutable means the tuple's own slots are fixed...
    t = (1, [2, 3])
    t[1].append(4)       # ...but a mutable element can still change internally

    return {"cost": grid_costs[(1, 2)], "seen": (0, 0) in visited,
            "list_hashable": list_hashable,
            "nested_list_hashable": nested_list_hashable,
            "mutable_inside": t}


# --- 4. Comparing and sorting ----------------------------------------------

def comparing() -> dict[str, object]:
    # Tuples compare element by element, left to right (lexicographic).
    people = [("bob", 90), ("amy", 90), ("cal", 80)]
    return {
        "lt": (1, 2) < (1, 3),           # True   the first difference decides
        "shorter_first": (1, 2) < (1, 2, 0),   # True   a prefix is smaller
        "sorted_pairs": sorted(people),         # by name, then score
        # Sort by score DESC then name ASC: negate the numeric key.
        "ranked": sorted(people, key=lambda p: (-p[1], p[0])),
        "max_by_score": max(people, key=lambda p: p[1]),
        # min/max over tuples with no key compares element by element
        "min_pair": min([(2, "a"), (1, "z")]),  # (1, 'z')
    }


# --- 5. Methods and conversion ---------------------------------------------

def methods() -> dict[str, object]:
    t = (3, 1, 3, 2)
    return {
        "count": t.count(3),         # 2
        "index": t.index(3),         # 0
        "contains": 2 in t,          # True
        "slice": t[1:3],             # (1, 3)
        "concat": t + (9,),          # (3, 1, 3, 2, 9)   a NEW tuple
        "repeat": (0,) * 3,          # (0, 0, 0)
        "to_list": list(t),          # [3, 1, 3, 2]   mutate here, then re-tuple
        "sorted_list": sorted(t),    # [1, 2, 3, 3]   a LIST, not a tuple
        "sorted_tuple": tuple(sorted(t)),   # (1, 2, 3, 3)
    }


# --- 6. namedtuple: a tuple with field names -------------------------------

Point = namedtuple("Point", ["x", "y"])


def named() -> dict[str, object]:
    p = Point(3, 4)
    return {
        "by_name": p.x,              # 3   readable
        "by_index": p[1],            # 4   still a tuple
        "unpacks": tuple(p),         # (3, 4)
        "is_tuple": isinstance(p, tuple),   # True
        "as_dict": p._asdict(),      # {'x': 3, 'y': 4}
        "replaced": p._replace(x=9),  # Point(x=9, y=4)  a new one
    }


# --- 7. Interview idioms ---------------------------------------------------

def memo_key_demo() -> int:
    """Tuples as memo keys: the standard way to cache on several parameters."""
    cache: dict[tuple[int, int], int] = {}

    def paths(r: int, c: int) -> int:
        if r == 0 or c == 0:
            return 1
        key = (r, c)
        if key not in cache:
            cache[key] = paths(r - 1, c) + paths(r, c - 1)
        return cache[key]

    return paths(3, 3)   # 20


def group_by_signature(words: list[str]) -> dict[tuple, list[str]]:
    """Anagram grouping: a tuple of sorted letters is a hashable signature."""
    groups: dict[tuple, list[str]] = {}
    for w in words:
        key = tuple(sorted(w))
        groups.setdefault(key, []).append(w)
    return groups


if __name__ == "__main__":
    for name, fn in [("creating", creating), ("unpacking", unpacking),
                     ("hashability", hashability), ("comparing", comparing),
                     ("methods", methods), ("named", named)]:
        print(f"--- {name}")
        for k, v in fn().items():
            print(f"  {k:<22} {v!r}")
    print("--- idioms")
    print(f"  divide_with_remainder  {divide_with_remainder(7, 2)}")
    print(f"  memo_key_demo          {memo_key_demo()}")
    print(f"  group_by_signature     {group_by_signature(['eat', 'tea', 'tan'])}")
