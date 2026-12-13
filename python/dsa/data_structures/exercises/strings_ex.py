"""Lesson 2 drills: every string operation, one function each.

API drills, not algorithm puzzles. Each one is a one-liner or close to it.
Algorithm practice happens on LeetCode; this file is the vocabulary.

How to use it:
  1. Replace each `raise NotImplementedError` with the operation named in the docstring.
  2. Run: pytest tests/test_strings.py -v
  3. Unsolved drills show as skipped. Solved ones must pass.

Where a docstring names an operation ("use rfind", "use an f-string"), use that
one even if another would work. The drill is the operation.

Remember: str is immutable. Every one of these returns a NEW string.
"""

# ===========================================================================
# 1. Creating and formatting
# ===========================================================================


def repeat(s: str, n: int) -> str:
    """s repeated n times. Use the * operator. repeat("ab", 3) -> 'ababab'"""
    raise NotImplementedError


def from_chars(chars: list[str]) -> str:
    """The characters joined into one string. Use "".join.
    from_chars(['a', 'b']) -> 'ab'"""
    raise NotImplementedError


def greet(name: str) -> str:
    """Use an f-string. greet("Amy") -> 'Hello, Amy!'"""
    raise NotImplementedError


def two_decimals(x: float) -> str:
    """x with exactly two decimal places. Use an f-string format spec.
    two_decimals(0.5678) -> '0.57'"""
    raise NotImplementedError


def zero_padded(n: int, width: int) -> str:
    """n padded with leading zeros to width, via an f-string.
    zero_padded(7, 3) -> '007'"""
    raise NotImplementedError


def with_thousands(n: int) -> str:
    """n with comma thousand separators, via an f-string.
    with_thousands(1234567) -> '1,234,567'"""
    raise NotImplementedError


def right_aligned(s: str, width: int) -> str:
    """s right-aligned in width, via an f-string spec (not rjust).
    right_aligned("Amy", 6) -> '   Amy'"""
    raise NotImplementedError


# ===========================================================================
# 2. Indexing and slicing
# ===========================================================================


def first_char(s: str) -> str:
    """The first character."""
    raise NotImplementedError


def last_char(s: str) -> str:
    """The last character. Use a negative index."""
    raise NotImplementedError


def first_n_chars(s: str, n: int) -> str:
    """The first n characters."""
    raise NotImplementedError


def last_n_chars(s: str, n: int) -> str:
    """The last n characters. Use a negative start."""
    raise NotImplementedError


def substring(s: str, i: int, j: int) -> str:
    """Characters from i up to but excluding j."""
    raise NotImplementedError


def every_other_char(s: str) -> str:
    """Every second character. Use a step.
    every_other_char("abcdef") -> 'ace'"""
    raise NotImplementedError


def reverse(s: str) -> str:
    """s reversed. Use a slice with a negative step."""
    raise NotImplementedError


def set_char(s: str, i: int, ch: str) -> str:
    """A new string with position i replaced by ch.
    Strings are immutable, so slice around it or go via a list.
    set_char("cat", 0, "b") -> 'bat'"""
    raise NotImplementedError


# ===========================================================================
# 3. Searching
# ===========================================================================


def contains(s: str, sub: str) -> bool:
    """Whether sub appears in s. Use the in operator."""
    raise NotImplementedError


def find_index(s: str, sub: str) -> int:
    """Index of the first sub, or -1 if absent. Use find, which never raises."""
    raise NotImplementedError


def find_last_index(s: str, sub: str) -> int:
    """Index of the LAST sub, or -1. Use rfind.
    find_last_index("banana", "na") -> 4"""
    raise NotImplementedError


def find_from(s: str, sub: str, start: int) -> int:
    """Index of the first sub at or after start, or -1. Use find's second argument."""
    raise NotImplementedError


def count_sub(s: str, sub: str) -> int:
    """How many NON-overlapping times sub appears. Use count."""
    raise NotImplementedError


def starts_with(s: str, prefix: str) -> bool:
    """Use startswith."""
    raise NotImplementedError


def ends_with(s: str, suffix: str) -> bool:
    """Use endswith."""
    raise NotImplementedError


def starts_with_any(s: str, prefixes: tuple[str, ...]) -> bool:
    """Whether s starts with ANY of the prefixes.
    startswith accepts a tuple directly: no loop needed."""
    raise NotImplementedError


# ===========================================================================
# 4. Case and whitespace
# ===========================================================================


def to_upper(s: str) -> str:
    """Use upper."""
    raise NotImplementedError


def to_lower(s: str) -> str:
    """Use lower."""
    raise NotImplementedError


def to_title(s: str) -> str:
    """Every word capitalized. Use title.
    to_title("hello world") -> 'Hello World'"""
    raise NotImplementedError


def capitalize_first(s: str) -> str:
    """Only the first letter capitalized, the rest lowered. Use capitalize.
    capitalize_first("hello WORLD") -> 'Hello world'"""
    raise NotImplementedError


def swap_case(s: str) -> str:
    """Use swapcase. swap_case("Hello") -> 'hELLO'"""
    raise NotImplementedError


def trim(s: str) -> str:
    """Whitespace removed from both ends. Use strip."""
    raise NotImplementedError


def trim_left(s: str) -> str:
    """Use lstrip."""
    raise NotImplementedError


def trim_right(s: str) -> str:
    """Use rstrip."""
    raise NotImplementedError


def strip_chars(s: str, chars: str) -> str:
    """Remove any of the characters in `chars` from both ends. Use strip(chars).
    strip_chars("xxyhixyx", "xy") -> 'hi'"""
    raise NotImplementedError


def drop_prefix(s: str, prefix: str) -> str:
    """Remove prefix if present, else return s unchanged. Use removeprefix.
    drop_prefix("unhappy", "un") -> 'happy'"""
    raise NotImplementedError


def drop_suffix(s: str, suffix: str) -> str:
    """Remove suffix if present, else return s unchanged. Use removesuffix."""
    raise NotImplementedError


# ===========================================================================
# 5. Splitting and joining
# ===========================================================================


def split_on(s: str, sep: str) -> list[str]:
    """Split on every sep, keeping empty fields.
    split_on("a,b,,c", ",") -> ['a', 'b', '', 'c']"""
    raise NotImplementedError


def split_words(s: str) -> list[str]:
    """Split on runs of whitespace, dropping blanks. Use split with NO argument.
    split_words("  a   b  ") -> ['a', 'b']"""
    raise NotImplementedError


def split_once(s: str, sep: str) -> list[str]:
    """Split at the FIRST sep only. Use maxsplit.
    split_once("a=b=c", "=") -> ['a', 'b=c']"""
    raise NotImplementedError


def split_once_from_right(s: str, sep: str) -> list[str]:
    """Split at the LAST sep only. Use rsplit with maxsplit.
    split_once_from_right("a=b=c", "=") -> ['a=b', 'c']"""
    raise NotImplementedError


def split_lines(s: str) -> list[str]:
    """Split into lines, with no trailing empty entry. Use splitlines.
    split_lines("x\\ny\\n") -> ['x', 'y']"""
    raise NotImplementedError


def partition_on(s: str, sep: str) -> tuple[str, str, str]:
    """(before, sep, after) at the first sep. Use partition.
    partition_on("key=val=ue", "=") -> ('key', '=', 'val=ue')"""
    raise NotImplementedError


def join_with(parts: list[str], sep: str) -> str:
    """parts joined by sep. Use sep.join."""
    raise NotImplementedError


def join_numbers(nums: list[int], sep: str) -> str:
    """Numbers joined by sep. join needs strings, so convert first.
    join_numbers([1, 2, 3], ",") -> '1,2,3'"""
    raise NotImplementedError


# ===========================================================================
# 6. Replacing and padding
# ===========================================================================


def replace_all(s: str, old: str, new: str) -> str:
    """Use replace."""
    raise NotImplementedError


def replace_first(s: str, old: str, new: str) -> str:
    """Replace only the first occurrence. Use replace's count argument."""
    raise NotImplementedError


def remove_substring(s: str, sub: str) -> str:
    """Delete every sub. Use replace with an empty string."""
    raise NotImplementedError


def pad_zeros(s: str, width: int) -> str:
    """Leading zeros to width. Use zfill. pad_zeros("42", 5) -> '00042'"""
    raise NotImplementedError


def pad_right(s: str, width: int, fill: str) -> str:
    """s padded on the right to width. Use ljust.
    pad_right("ab", 5, ".") -> 'ab...'"""
    raise NotImplementedError


def pad_left(s: str, width: int, fill: str) -> str:
    """s padded on the left to width. Use rjust."""
    raise NotImplementedError


def center_text(s: str, width: int, fill: str) -> str:
    """s centered in width. Use center.
    center_text("ab", 6, "*") -> '**ab**'"""
    raise NotImplementedError


# ===========================================================================
# 7. Classification and character codes
# ===========================================================================


def is_all_letters(s: str) -> bool:
    """Use isalpha."""
    raise NotImplementedError


def is_all_digits(s: str) -> bool:
    """Use isdigit."""
    raise NotImplementedError


def is_all_alnum(s: str) -> bool:
    """Use isalnum."""
    raise NotImplementedError


def is_blank(s: str) -> bool:
    """Whether s is non-empty and only whitespace. Use isspace."""
    raise NotImplementedError


def char_code(ch: str) -> int:
    """The code point of ch. Use ord. char_code("a") -> 97"""
    raise NotImplementedError


def code_to_char(code: int) -> str:
    """The character for a code point. Use chr. code_to_char(98) -> 'b'"""
    raise NotImplementedError


def letter_index(ch: str) -> int:
    """0 for 'a', 1 for 'b', ... Use ord arithmetic.
    letter_index("c") -> 2"""
    raise NotImplementedError


def shift_letter(ch: str, by: int) -> str:
    """Shift a lowercase letter by `by`, wrapping z -> a. Use ord, chr and % 26.
    shift_letter("y", 3) -> 'b'"""
    raise NotImplementedError


# ===========================================================================
# 8. Building and transforming
# ===========================================================================


def build_digits(n: int) -> str:
    """'0123...' up to n-1, each digit modulo 10.
    Collect in a list and join ONCE: never += in the loop.
    build_digits(12) -> '012345678901'"""
    raise NotImplementedError


def sorted_chars(s: str) -> str:
    """Characters sorted, as a STRING. sorted() gives a list, so join it.
    sorted_chars("cba") -> 'abc'"""
    raise NotImplementedError


def char_list(s: str) -> list[str]:
    """The characters as a list. Use list()."""
    raise NotImplementedError


def unique_chars_in_order(s: str) -> str:
    """Duplicates removed, first-seen order kept, as a string.
    A set loses order: use dict.fromkeys.
    unique_chars_in_order("banana") -> 'ban'"""
    raise NotImplementedError


def reverse_words(s: str) -> str:
    """Word order reversed, single-spaced. Combine split, reversed (or a slice), join.
    reverse_words("the sky is blue") -> 'blue is sky the'"""
    raise NotImplementedError


def count_vowels(s: str) -> int:
    """How many characters are aeiou (lowercase only).
    Use sum over a generator."""
    raise NotImplementedError


def remove_spaces(s: str) -> str:
    """Every space deleted."""
    raise NotImplementedError


def digits_only(s: str) -> str:
    """Only the digit characters, in order. Use a comprehension with isdigit.
    digits_only("a1b22") -> '122'"""
    raise NotImplementedError
