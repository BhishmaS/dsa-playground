# Data structures in Python: roadmap

One lesson per data structure, in this order. Each lesson has:

- `dsa/data_structures/<name>.py`: the walkthrough. Read it top to bottom and run it (`python -m dsa.data_structures.<name>`).
- `dsa/data_structures/exercises/<name>_ex.py`: **operation drills**, one function per API call, each starting as `raise NotImplementedError`. One-liners, for muscle memory — not algorithm puzzles.
- `tests/test_<name>.py`: checks the walkthrough and your drills. Unsolved drills show as **skipped**; solved ones must pass.

Tick a lesson off when all its drills pass.

**Algorithm practice happens on LeetCode, not here.** These lessons build the vocabulary: the operations, their Big-O, and the traps. The "Patterns to drill" column below says what to then go practice on LeetCode once the lesson's drills pass.

The order is dependency order: no lesson needs a concept from a later one. Part 1 comes before Part 2 on purpose — in an interview you reach for `dict`, `deque` and `heapq`, and you only implement a structure when the question is explicitly about it.

## Part 1: built-ins (what you use in interviews)

| # | Structure | Python | Key idea | Patterns to drill | Done |
|---|---|---|---|---|---|
| 0 | Numbers and primitives | `int`, `float`, `bool`, `None` | everything is an object; `int` has **no overflow**; `//` floors | overflow-free math, bit manipulation, `inf` sentinels | **ready** |
| 1 | Dynamic array | `list` | O(1) index and append, O(n) insert/delete in the middle | two pointers, prefix sums, in-place swaps | **ready** |
| 2 | String | `str` | immutable; build with `"".join(parts)`, never `+=` in a loop | sliding window, char counts | **ready** |
| 3 | Tuple | `tuple` | immutable, hashable: use as dict keys and set members | grouping by a composite key, multi-key sorting | **ready** |
| 4 | Hash map | `dict` | O(1) average lookup; counting and "seen before" | complement lookup (two-sum), index maps, memoization | **ready** |
| 5 | Hash set | `set` | O(1) membership; dedupe; set algebra | cycle/duplicate detection, set intersection | **ready** |
| 6 | Stack | `list` (`append` / `pop` / `a[-1]`) | LIFO; the cheap end is the right end | matching and nesting, **monotonic stack**, postfix evaluation, recursion replaced by a stack | [ ] |
| 7 | Queue and deque | `collections.deque` | FIFO in O(1) at both ends; never `list.pop(0)` | BFS, **monotonic deque** (sliding window maximum), rotation | [ ] |
| 8 | Counting helpers | `Counter`, `defaultdict` | frequency maps and grouping in one line | anagram grouping, top-K by frequency | [ ] |
| 9 | Heap / priority queue | `heapq` | min-heap; negate for a max-heap | top-K, merge k sorted lists, running median | [ ] |
| 10 | Sorted array search | `bisect` | binary search on a sorted list | insert position, search on the answer | [ ] |

### Why numbers are lesson 0

Python has no primitives in the C# sense: `int`, `float` and `bool` are objects, and `bool` is a subclass of `int`. Two differences from C# cause real bugs:

- **`int` never overflows.** No `long`, no overflow guards. But `%  (10**9 + 7)` still appears in problems because they were written for languages that do overflow.
- **`//` floors toward negative infinity** and `%` takes the sign of the divisor. `-7 // 2` is `-4` in Python but `-3` in C#; `-7 % 3` is `2` in Python but `-1` in C#.

It's numbered 0 rather than renumbering the rest: lessons keep the numbers they already have.

### Why stack and queue are separate lessons

The containers are nearly the same; the patterns are not. A stack's job is "what am I still waiting to close," and a monotonic stack turns O(n²) scans into O(n) (Daily Temperatures, Largest Rectangle in Histogram). A queue's job is "what do I visit next," which is BFS, and a monotonic deque is what makes sliding-window maximum O(n).

The contrast is also where a real trap lives: `a.pop()` is O(1) but `a.pop(0)` is O(n) — which is exactly why queues need `deque` and stacks do not.

Two problems in lesson 6 make you *build* the abstraction instead of using it: **Min Stack** (O(1) `getMin`, which a bare list cannot do) and **Implement Queue using Stacks**.

## Part 2: build your own (what interviews ask you to implement)

| # | Structure | Key idea | Done |
|---|---|---|---|
| 11 | Linked list | `ListNode`; reverse, fast/slow pointers, dummy head | [ ] |
| 12 | Binary tree | traversals (recursive and iterative), BFS by level | [ ] |
| 13 | Binary search tree | insert, search, delete, in-order is sorted | [ ] |
| 14 | Heap from scratch | sift up / sift down on an array | [ ] |
| 15 | Trie | prefix tree for word and prefix search | [ ] |
| 16 | Graph | adjacency list; BFS, DFS, topological sort | [ ] |
| 17 | Union-Find | path compression and union by rank | [ ] |
| 18 | LRU cache | hash map plus doubly linked list (`OrderedDict` shortcut) | [ ] |
| 19 | Segment tree / Fenwick tree | range queries with updates (advanced) | [ ] |

Lesson 13 is worth a note: a balanced BST is what C#'s `SortedSet` and `SortedDictionary` actually are. Python's standard library has no equivalent, so this lesson is where that gap gets filled properly, and lesson 10 (`bisect`) is the practical stand-in until then.
