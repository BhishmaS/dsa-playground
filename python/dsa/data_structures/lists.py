"""Lesson 1: list, Python's dynamic array.

Run it:  python -m dsa.data_structures.lists

WHAT IT IS
    A list is a contiguous block of references to objects (like C#'s List<T>).
    It grows by over-allocating, so append is O(1) amortized.

COMPLEXITY CHEAT SHEET (n = len(a))
    a[i], a[i] = x, len(a)          O(1)
    a.append(x), a.pop()            O(1) amortized   <- end of the list is cheap
    a.insert(i, x), a.pop(i)        O(n)             <- shifts everything after i
    a.pop(0), a.insert(0, x)        O(n)             <- use collections.deque instead
    x in a, a.index(x), a.count(x)  O(n)             <- use a set/dict for lookups
    a[i:j] (slice)                  O(j - i)         <- slicing COPIES
    a.sort(), sorted(a)             O(n log n)       <- Timsort, stable
    a.reverse(), a[::-1]            O(n)
    min(a), max(a), sum(a)          O(n)
"""


# --- 1. Creating lists -----------------------------------------------------

def creating() -> dict[str, list]:
    empty = []
    nums = [3, 1, 4, 1, 5]
    zeros = [0] * 5                       # [0, 0, 0, 0, 0]
    squares = [i * i for i in range(5)]   # list comprehension: [0, 1, 4, 9, 16]
    evens = [i for i in range(10) if i % 2 == 0]
    chars = list("abc")                   # ['a', 'b', 'c']

    # 2D grid: ALWAYS use a comprehension.
    grid = [[0] * 3 for _ in range(2)]    # 2 rows, 3 cols, independent rows

    # TRAP: [[0] * 3] * 2 repeats the SAME inner list twice.
    bad = [[0] * 3] * 2
    bad[0][0] = 9                         # changes BOTH rows: [[9,0,0],[9,0,0]]

    return {"empty": empty, "nums": nums, "zeros": zeros, "squares": squares,
            "evens": evens, "chars": chars, "grid": grid, "bad": bad}


# --- 2. Indexing and slicing -----------------------------------------------

def indexing() -> dict[str, object]:
    a = [10, 20, 30, 40, 50]
    return {
        "first": a[0],          # 10
        "last": a[-1],          # 50  (negative index counts from the end)
        "middle": a[1:4],       # [20, 30, 40]   start inclusive, stop exclusive
        "first_two": a[:2],     # [10, 20]
        "from_three": a[3:],    # [40, 50]
        "every_other": a[::2],  # [10, 30, 50]
        "reversed": a[::-1],    # [50, 40, 30, 20, 10]  (a new list)
        "copy": a[:],           # shallow copy, same as a.copy() or list(a)
    }


# --- 3. Adding and removing ------------------------------------------------

def mutating() -> list[int]:
    a = [1, 2, 3]
    a.append(4)          # [1, 2, 3, 4]        O(1)
    a.extend([5, 6])     # [1, 2, 3, 4, 5, 6]  O(k)
    a.insert(0, 0)       # [0, 1, ..., 6]      O(n)
    a.pop()              # removes 6           O(1)
    a.pop(0)             # removes 0           O(n)
    a.remove(3)          # removes FIRST 3     O(n), ValueError if missing
    del a[0]             # removes index 0     O(n)
    return a             # [2, 4, 5]


# --- 4. Searching and sorting ----------------------------------------------

def searching_and_sorting() -> dict[str, object]:
    a = [5, 2, 8, 2, 9]
    by_len = sorted(["ccc", "a", "bb"], key=len)
    # Sort by several keys: by score descending, then name ascending.
    people = [("bob", 90), ("amy", 90), ("cal", 80)]
    ranked = sorted(people, key=lambda p: (-p[1], p[0]))
    return {
        "contains": 8 in a,                   # True, O(n)
        "index": a.index(2),                  # 1 (first match)
        "count": a.count(2),                  # 2
        "sorted_copy": sorted(a),             # [2, 2, 5, 8, 9], a unchanged
        "sorted_desc": sorted(a, reverse=True),
        "by_len": by_len,                     # ['a', 'bb', 'ccc']
        "ranked": ranked,                     # amy, bob, cal
        "original": a,                        # still [5, 2, 8, 2, 9]
    }


# --- 5. Iterating like an interviewer expects ------------------------------

def iterating() -> dict[str, list]:
    a = ["x", "y", "z"]
    b = [1, 2, 3]
    with_index = [(i, v) for i, v in enumerate(a)]   # index and value together
    paired = list(zip(a, b))                          # [('x',1), ('y',2), ('z',3)]
    backwards = [v for v in reversed(a)]              # no copy, just an iterator
    adjacent = [(a[i], a[i + 1]) for i in range(len(a) - 1)]
    return {"with_index": with_index, "paired": paired,
            "backwards": backwards, "adjacent": adjacent}


# --- 6. Copy traps -----------------------------------------------------------

def copy_traps() -> dict[str, list]:
    original = [[1, 2], [3, 4]]
    alias = original                 # NOT a copy: same list
    shallow = original[:]            # new outer list, SAME inner lists
    import copy
    deep = copy.deepcopy(original)   # fully independent

    original[0][0] = 99
    return {"alias": alias, "shallow": shallow, "deep": deep}
    # alias   -> [[99, 2], [3, 4]]
    # shallow -> [[99, 2], [3, 4]]   inner list was shared
    # deep    -> [[1, 2], [3, 4]]


# --- 7. Common interview idioms ----------------------------------------------

def prefix_sums(a: list[int]) -> list[int]:
    """prefix[i] = sum(a[:i]); then sum(a[i:j]) = prefix[j] - prefix[i] in O(1)."""
    prefix = [0] * (len(a) + 1)
    for i, x in enumerate(a):
        prefix[i + 1] = prefix[i] + x
    return prefix


def reverse_in_place(a: list) -> None:
    """Two pointers swapping toward the middle. O(n) time, O(1) extra space."""
    left, right = 0, len(a) - 1
    while left < right:
        a[left], a[right] = a[right], a[left]   # tuple swap, no temp variable
        left += 1
        right -= 1


if __name__ == "__main__":
    for name, fn in [("creating", creating), ("indexing", indexing),
                     ("mutating", mutating), ("searching_and_sorting", searching_and_sorting),
                     ("iterating", iterating), ("copy_traps", copy_traps)]:
        print(f"--- {name}")
        result = fn()
        if isinstance(result, dict):
            for k, v in result.items():
                print(f"  {k:<14} {v}")
        else:
            print(f"  {result}")
    print("--- prefix_sums([2, 4, 6])", prefix_sums([2, 4, 6]))
