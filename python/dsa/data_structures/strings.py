"""Lesson 2: str, Python's immutable text sequence.

Run it:  python -m dsa.data_structures.strings

WHAT IT IS
    A str is an immutable sequence of Unicode code points. Everything you learned
    about list indexing and slicing applies. What changes is that NOTHING can be
    modified in place: every "change" returns a new string.

    s[0] = "x"        -> TypeError
    s.sort()          -> no such method; use sorted(s), which returns a LIST

COMPLEXITY CHEAT SHEET (n = len(s), m = len(sub))
    s[i], len(s)                    O(1)
    s + t                           O(n + m)      builds a whole new string
    s += t  inside a loop           O(n^2)        <- THE classic mistake
    "".join(parts)                  O(total)      <- always do this instead
    sub in s, s.find, s.count       O(n * m) worst, near O(n) in practice
    s[i:j]                          O(j - i)      slicing copies
    s.lower(), s.strip(), s.split() O(n)          each returns a new object
    s[::-1]                         O(n)
    sorted(s)                       O(n log n)    returns list[str], not str

WHY IMMUTABILITY MATTERS IN INTERVIEWS
    To edit a string, convert to a list, mutate, then join:
        chars = list(s); chars[0] = "x"; s = "".join(chars)
"""


# --- 1. Creating and formatting --------------------------------------------

def creating() -> dict[str, object]:
    single = 'quotes are interchangeable'
    double = "use whichever avoids escaping: it's easier"
    triple = """spans
lines"""
    raw = r"C:\Projects\no\escapes"      # backslashes stay literal
    repeated = "ab" * 3                   # 'ababab'
    joined = "".join(["a", "b", "c"])     # 'abc'
    concatenated = "a" + "b"              # fine for a couple; never in a loop

    name, score, ratio, big = "Amy", 7, 0.5678, 1234567
    return {
        "single": single, "double": double, "triple": triple, "raw": raw,
        "repeated": repeated, "joined": joined, "concatenated": concatenated,
        # f-strings: the only formatting you need
        "plain": f"{name} scored {score}",
        "expression": f"{score * 2} points",          # any expression works
        "two_decimals": f"{ratio:.2f}",               # '0.57'  rounds
        "percent": f"{ratio:.1%}",                    # '56.8%'
        "zero_padded": f"{score:03d}",                # '007'
        "thousands": f"{big:,}",                      # '1,234,567'
        "right_aligned": f"{name:>6}",                # '   Amy'
        "left_aligned": f"{name:<6}|",                # 'Amy   |'
        "centered": f"{name:^7}|",                    # '  Amy  |'
        "binary": f"{score:b}",                       # '111'
        "hex": f"{255:x}",                            # 'ff'
        "debug": f"{score=}",                         # 'score=7'  handy when printing
    }


# --- 2. Indexing and slicing (identical to list) ---------------------------

def indexing() -> dict[str, object]:
    s = "abcdef"
    return {
        "first": s[0],            # 'a'
        "last": s[-1],            # 'f'
        "middle": s[1:4],         # 'bcd'
        "first_three": s[:3],     # 'abc'
        "from_three": s[3:],      # 'def'
        "every_other": s[::2],    # 'ace'
        "reversed": s[::-1],      # 'fedcba'
        "length": len(s),         # 6
    }


# --- 3. Searching ----------------------------------------------------------

def searching() -> dict[str, object]:
    s = "banana"
    return {
        "contains": "nan" in s,            # True   <- use this for a yes/no
        "find": s.find("na"),              # 2      -1 when absent
        "find_missing": s.find("z"),       # -1     NEVER raises
        "index": s.index("na"),            # 2      raises ValueError when absent
        "rfind": s.rfind("na"),            # 4      searches from the right
        "find_from": s.find("na", 3),      # 4      start the search at index 3
        "count": s.count("a"),             # 3
        "count_overlap": s.count("ana"),   # 1      <- NON-overlapping: not 2
        "starts": s.startswith("ban"),     # True
        "ends": s.endswith("na"),          # True
        "starts_any": s.startswith(("x", "ba")),   # True: a tuple means "any of"
    }


# --- 4. Case and whitespace ------------------------------------------------

def case_and_whitespace() -> dict[str, object]:
    s = "  hello world  "
    return {
        "upper": s.upper().strip(),            # 'HELLO WORLD'
        "lower": "ABC".lower(),                # 'abc'
        "title": "hello world".title(),        # 'Hello World'  every word
        "capitalize": "hello world".capitalize(),  # 'Hello world'  first only
        "swapcase": "Hello".swapcase(),        # 'hELLO'
        "casefold": "Straße".casefold(),       # 'strasse'  aggressive, for comparing
        "strip": s.strip(),                    # 'hello world'
        "lstrip": s.lstrip(),                  # 'hello world  '
        "rstrip": s.rstrip(),                  # '  hello world'
        # TRAP: strip's argument is a SET OF CHARACTERS, not a prefix.
        "strip_chars": "xxyhixyx".strip("xy"),     # 'hi'
        "strip_not_prefix": "ababhiab".strip("ab"),  # 'hi'  (not 'hiab')
        # To remove an actual prefix/suffix, say so (Python 3.9+):
        "removeprefix": "unhappy".removeprefix("un"),   # 'happy'
        "removesuffix": "file.txt".removesuffix(".txt"),  # 'file'
    }


# --- 5. Splitting and joining ----------------------------------------------

def splitting() -> dict[str, object]:
    return {
        "split_sep": "a,b,c".split(","),             # ['a', 'b', 'c']
        "split_empty_fields": "a,b,,c".split(","),   # ['a', 'b', '', 'c']  keeps blanks
        # No argument splits on RUNS of whitespace and drops leading/trailing.
        "split_ws": "  a   b  ".split(),             # ['a', 'b']
        "split_ws_explicit": "  a   b  ".split(" "), # ['', '', 'a', '', '', 'b', '', '']
        "maxsplit": "a=b=c".split("=", 1),           # ['a', 'b=c']
        "rsplit": "a=b=c".rsplit("=", 1),            # ['a=b', 'c']
        "splitlines": "x\ny\n".splitlines(),         # ['x', 'y']  no trailing ''
        "partition": "key=val=ue".partition("="),    # ('key', '=', 'val=ue')
        "join": "-".join(["a", "b", "c"]),           # 'a-b-c'
        # join needs strings: convert numbers first.
        "join_numbers": ",".join(str(n) for n in [1, 2, 3]),   # '1,2,3'
    }


# --- 6. Replacing and padding ----------------------------------------------

def replacing_and_padding() -> dict[str, object]:
    return {
        "replace": "a-b-c".replace("-", "+"),        # 'a+b+c'
        "replace_once": "a-b-c".replace("-", "+", 1),  # 'a+b-c'
        "delete": "a-b-c".replace("-", ""),          # 'abc'
        "zfill": "42".zfill(5),                      # '00042'
        "zfill_signed": "-42".zfill(5),              # '-0042'  keeps the sign in front
        "ljust": "ab".ljust(5, "."),                 # 'ab...'
        "rjust": "ab".rjust(5, "."),                 # '...ab'
        "center": "ab".center(6, "*"),               # '**ab**'
    }


# --- 7. Classification and character codes ---------------------------------

def classification() -> dict[str, object]:
    return {
        "isalpha": "abc".isalpha(),        # True
        "isdigit": "123".isdigit(),        # True
        "isalnum": "a1".isalnum(),         # True
        "isspace": "  ".isspace(),         # True
        "isupper": "AB".isupper(),         # True
        "islower": "ab".islower(),         # True
        # TRAP: every is* method is False for the empty string.
        "empty_isalpha": "".isalpha(),     # False
        "ord": ord("a"),                   # 97
        "chr": chr(98),                    # 'b'
        # The 26-letter index trick: the backbone of char-count problems.
        "letter_index": ord("c") - ord("a"),   # 2
    }


# --- 8. Common interview idioms --------------------------------------------

def build_badly(n: int) -> str:
    """O(n^2): every += copies the whole string. Shown so you recognize it."""
    s = ""
    for i in range(n):
        s += str(i % 10)
    return s


def build_well(n: int) -> str:
    """O(n): collect in a list, join once. This is the idiom to use."""
    parts = []
    for i in range(n):
        parts.append(str(i % 10))
    return "".join(parts)


def char_counts(s: str) -> list[int]:
    """Frequency of 'a'..'z' in a fixed 26-slot list. O(n) time, O(1) space."""
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - ord("a")] += 1
    return counts


def is_palindrome(s: str) -> bool:
    """Two pointers over letters only, case-insensitive. O(n) time, O(1) space."""
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


def edit_via_list(s: str, i: int, ch: str) -> str:
    """Strings are immutable: convert, mutate, join."""
    chars = list(s)
    chars[i] = ch
    return "".join(chars)


if __name__ == "__main__":
    for name, fn in [("creating", creating), ("indexing", indexing),
                     ("searching", searching),
                     ("case_and_whitespace", case_and_whitespace),
                     ("splitting", splitting),
                     ("replacing_and_padding", replacing_and_padding),
                     ("classification", classification)]:
        print(f"--- {name}")
        for k, v in fn().items():
            print(f"  {k:<20} {v!r}")
    print("--- idioms")
    print(f"  build_well(5)        {build_well(5)!r}")
    print(f"  char_counts('aba')   {char_counts('aba')[:3]}")
    print(f"  is_palindrome        {is_palindrome('A man, a plan, a canal: Panama')}")
    print(f"  edit_via_list        {edit_via_list('cat', 0, 'b')!r}")
