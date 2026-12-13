"""Lesson 4: dict — the hash map, and the most useful structure in interviews.

Run it:  python -m dsa.data_structures.dicts

A dict maps hashable keys to values. Keys must be hashable: str, int, tuple of
hashables — never a list. Since Python 3.7 a dict KEEPS INSERTION ORDER, which
is why C#'s OrderedDictionary has no Python counterpart.

COMPLEXITY (average; worst case is O(n) with adversarial hash collisions)
    d[k], d[k] = v, k in d, del d[k]    O(1)
    len(d)                               O(1)
    d.get(k), d.setdefault(k, v)         O(1)
    iterating keys/values/items          O(n)
    sorted(d), sorted(d.items())         O(n log n)

WHY IT MATTERS
    Any time a problem says "have I seen this", "how many of each", "look up by
    id", or "remember the result for these arguments", the answer is a dict.
"""
from collections import defaultdict


# --- 1. Creating -----------------------------------------------------------

def creating() -> dict[str, object]:
    empty = {}
    literal = {"a": 1, "b": 2}
    from_pairs = dict([("a", 1), ("b", 2)])
    from_kwargs = dict(a=1, b=2)
    from_zip = dict(zip(["a", "b"], [1, 2]))
    # Every key gets the SAME default value object: careful with mutable ones.
    defaults = dict.fromkeys(["a", "b"], 0)
    comprehension = {c: ord(c) for c in "abc"}
    filtered = {k: v for k, v in literal.items() if v > 1}
    inverted = {v: k for k, v in literal.items()}
    return {"empty": empty, "literal": literal, "from_pairs": from_pairs,
            "from_kwargs": from_kwargs, "from_zip": from_zip,
            "defaults": defaults, "comprehension": comprehension,
            "filtered": filtered, "inverted": inverted}


# --- 2. Reading, and the missing-key question ------------------------------

def reading() -> dict[str, object]:
    d = {"a": 1, "b": 2}
    # d["z"] raises KeyError. These three handle absence instead:
    missing_raises = True
    try:
        d["z"]
    except KeyError:
        missing_raises = False

    return {
        "direct": d["a"],                 # 1
        "missing_raises": missing_raises,  # False: it did raise
        "get": d.get("z"),                # None   never raises
        "get_default": d.get("z", 0),     # 0      the usual counting pattern
        "contains": "a" in d,             # True   checks KEYS, not values
        "not_in": "z" not in d,           # True
        "len": len(d),                    # 2
        # setdefault reads AND inserts when missing: handy for grouping.
        "setdefault_existing": d.setdefault("a", 99),   # 1  (unchanged)
        "setdefault_new": d.setdefault("c", 3),         # 3  (inserted)
        "after_setdefault": dict(d),
    }


# --- 3. Writing and removing -----------------------------------------------

def writing() -> dict[str, object]:
    d = {"a": 1}
    d["b"] = 2            # insert
    d["a"] = 10           # overwrite
    d.update({"c": 3})    # merge another dict in
    d.update(e=5)         # keyword form
    merged = d | {"f": 6}        # 3.9+: a NEW dict; right side wins on conflict
    popped = d.pop("e")          # 5, and removes it
    pop_missing = d.pop("zz", -1)  # -1 instead of KeyError
    last = d.popitem()           # removes and returns the LAST inserted pair ('c')
    d["tmp"] = 0
    del d["tmp"]                 # del raises KeyError when the key is absent
    return {"d": d, "merged": merged, "popped": popped,
            "pop_missing": pop_missing, "last": last}


# --- 4. Iterating ----------------------------------------------------------

def iterating() -> dict[str, object]:
    d = {"a": 1, "b": 2, "c": 3}
    return {
        # Iterating a dict gives KEYS.
        "keys": list(d),
        "keys_explicit": list(d.keys()),
        "values": list(d.values()),
        "items": list(d.items()),             # [('a',1), ('b',2), ('c',3)]
        "order_kept": list(d) == ["a", "b", "c"],   # insertion order, guaranteed
        "sum_values": sum(d.values()),        # 6
        "max_key": max(d),                    # 'c'
        "max_by_value": max(d, key=d.get),    # 'c'   key with the largest value
        "sorted_by_key": sorted(d.items()),
        "sorted_by_value_desc": sorted(d.items(), key=lambda kv: -kv[1]),
        # views are LIVE and support set algebra
        "common_keys": d.keys() & {"a", "z"},   # {'a'}
    }


# --- 5. Nesting and defaultdict --------------------------------------------

def nesting() -> dict[str, object]:
    # Plain dict: you must create the inner container yourself.
    plain: dict[str, list[int]] = {}
    for name, n in [("a", 1), ("a", 2), ("b", 3)]:
        plain.setdefault(name, []).append(n)

    # defaultdict builds it for you on first touch.
    auto: defaultdict[str, list[int]] = defaultdict(list)
    for name, n in [("a", 1), ("a", 2), ("b", 3)]:
        auto[name].append(n)

    counts: defaultdict[str, int] = defaultdict(int)
    for ch in "banana":
        counts[ch] += 1    # no "if key in" needed

    # TRAP: merely READING a missing key inserts it in a defaultdict.
    probe = defaultdict(int)
    _ = probe["ghost"]

    return {"plain": plain, "auto": dict(auto), "counts": dict(counts),
            "probe_len": len(probe)}   # 1, not 0


# --- 6. Interview idioms ---------------------------------------------------

def char_counts(s: str) -> dict[str, int]:
    """The counting pattern, written out. O(n) time, O(k) space."""
    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """The complement-lookup pattern: a dict turns O(n^2) into O(n)."""
    seen: dict[int, int] = {}       # value -> index
    for i, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None


def first_duplicate(nums: list[int]) -> int | None:
    """"Have I seen this" with a dict (a set would also do)."""
    seen: dict[int, bool] = {}
    for n in nums:
        if n in seen:
            return n
        seen[n] = True
    return None


def memoized_fib(n: int) -> int:
    """Memoization: a dict cache turns exponential recursion into linear."""
    cache: dict[int, int] = {}

    def fib(k: int) -> int:
        if k < 2:
            return k
        if k not in cache:
            cache[k] = fib(k - 1) + fib(k - 2)
        return cache[k]

    return fib(n)


if __name__ == "__main__":
    for name, fn in [("creating", creating), ("reading", reading),
                     ("writing", writing), ("iterating", iterating),
                     ("nesting", nesting)]:
        print(f"--- {name}")
        for k, v in fn().items():
            print(f"  {k:<22} {v!r}")
    print("--- idioms")
    print(f"  char_counts('banana')  {char_counts('banana')}")
    print(f"  two_sum                {two_sum([2, 7, 11], 9)}")
    print(f"  memoized_fib(30)       {memoized_fib(30)}")
