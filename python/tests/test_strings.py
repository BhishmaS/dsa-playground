import pytest

from dsa.data_structures import strings as S
from dsa.data_structures.exercises import strings_ex as ex


# ===========================================================================
# Walkthrough: documents the lesson, always runs
# ===========================================================================

def test_creating_and_fstrings():
    r = S.creating()
    assert r["repeated"] == "ababab"
    assert r["joined"] == "abc"
    assert r["two_decimals"] == "0.57"
    assert r["zero_padded"] == "007"
    assert r["thousands"] == "1,234,567"
    assert r["right_aligned"] == "   Amy"
    assert r["centered"] == "  Amy  |"
    assert r["binary"] == "111"
    assert r["debug"] == "score=7"
    assert r["raw"] == "C:\\Projects\\no\\escapes"


def test_indexing():
    r = S.indexing()
    assert r["middle"] == "bcd"
    assert r["every_other"] == "ace"
    assert r["reversed"] == "fedcba"


def test_searching():
    r = S.searching()
    assert r["find"] == 2
    assert r["find_missing"] == -1
    assert r["rfind"] == 4
    assert r["find_from"] == 4
    assert r["count"] == 3
    assert r["count_overlap"] == 1, "count does not count overlaps"
    assert r["starts_any"] is True


def test_case_and_whitespace():
    r = S.case_and_whitespace()
    assert r["title"] == "Hello World"
    assert r["capitalize"] == "Hello world"
    assert r["swapcase"] == "hELLO"
    assert r["casefold"] == "strasse"
    assert r["lstrip"] == "hello world  "
    assert r["strip_chars"] == "hi"
    assert r["strip_not_prefix"] == "hi", "strip takes a character set, not a prefix"
    assert r["removeprefix"] == "happy"
    assert r["removesuffix"] == "file"


def test_splitting():
    r = S.splitting()
    assert r["split_empty_fields"] == ["a", "b", "", "c"]
    assert r["split_ws"] == ["a", "b"]
    assert r["split_ws_explicit"] == ["", "", "a", "", "", "b", "", ""]
    assert r["maxsplit"] == ["a", "b=c"]
    assert r["rsplit"] == ["a=b", "c"]
    assert r["splitlines"] == ["x", "y"]
    assert r["partition"] == ("key", "=", "val=ue")
    assert r["join_numbers"] == "1,2,3"


def test_replacing_and_padding():
    r = S.replacing_and_padding()
    assert r["replace_once"] == "a+b-c"
    assert r["zfill"] == "00042"
    assert r["zfill_signed"] == "-0042"
    assert r["ljust"] == "ab..."
    assert r["rjust"] == "...ab"
    assert r["center"] == "**ab**"


def test_classification_walkthrough():
    r = S.classification()
    assert r["empty_isalpha"] is False, "every is* method is False for ''"
    assert r["ord"] == 97
    assert r["chr"] == "b"
    assert r["letter_index"] == 2


def test_idioms():
    assert S.build_well(12) == "012345678901"
    assert S.build_badly(12) == S.build_well(12)
    counts = S.char_counts("aba")
    assert counts[0] == 2 and counts[1] == 1 and counts[2] == 0
    assert S.is_palindrome("A man, a plan, a canal: Panama") is True
    assert S.is_palindrome("race a car") is False
    assert S.is_palindrome("") is True
    assert S.edit_via_list("cat", 0, "b") == "bat"


# ===========================================================================
# Drills: skipped until implemented
# ===========================================================================

def run(fn, *args):
    try:
        return fn(*args)
    except NotImplementedError:
        pytest.skip(f"{fn.__name__} not solved yet")


# --- 1. Creating and formatting -------------------------------------------

def test_repeat():
    assert run(ex.repeat, "ab", 3) == "ababab"
    assert run(ex.repeat, "a", 0) == ""


def test_from_chars():
    assert run(ex.from_chars, ["a", "b"]) == "ab"
    assert run(ex.from_chars, []) == ""


def test_greet():
    assert run(ex.greet, "Amy") == "Hello, Amy!"


def test_two_decimals():
    assert run(ex.two_decimals, 0.5678) == "0.57"
    assert run(ex.two_decimals, 3.0) == "3.00"


def test_zero_padded():
    assert run(ex.zero_padded, 7, 3) == "007"
    assert run(ex.zero_padded, 1234, 3) == "1234"


def test_with_thousands():
    assert run(ex.with_thousands, 1234567) == "1,234,567"
    assert run(ex.with_thousands, 999) == "999"


def test_right_aligned():
    assert run(ex.right_aligned, "Amy", 6) == "   Amy"


# --- 2. Indexing and slicing ----------------------------------------------

def test_first_and_last_char():
    assert run(ex.first_char, "abc") == "a"
    assert run(ex.last_char, "abc") == "c"


def test_first_n_chars():
    assert run(ex.first_n_chars, "abcdef", 3) == "abc"


def test_last_n_chars():
    assert run(ex.last_n_chars, "abcdef", 2) == "ef"


def test_substring():
    assert run(ex.substring, "abcdef", 1, 4) == "bcd"


def test_every_other_char():
    assert run(ex.every_other_char, "abcdef") == "ace"


def test_reverse():
    assert run(ex.reverse, "abc") == "cba"
    assert run(ex.reverse, "") == ""


def test_set_char():
    assert run(ex.set_char, "cat", 0, "b") == "bat"
    assert run(ex.set_char, "cat", 2, "n") == "can"


# --- 3. Searching ----------------------------------------------------------

def test_contains():
    assert run(ex.contains, "banana", "nan") is True
    assert run(ex.contains, "banana", "z") is False


def test_find_index():
    assert run(ex.find_index, "banana", "na") == 2
    assert run(ex.find_index, "banana", "z") == -1


def test_find_last_index():
    assert run(ex.find_last_index, "banana", "na") == 4
    assert run(ex.find_last_index, "banana", "z") == -1


def test_find_from():
    assert run(ex.find_from, "banana", "na", 3) == 4
    assert run(ex.find_from, "banana", "na", 5) == -1


def test_count_sub():
    assert run(ex.count_sub, "banana", "a") == 3
    assert run(ex.count_sub, "banana", "ana") == 1


def test_starts_and_ends():
    assert run(ex.starts_with, "banana", "ban") is True
    assert run(ex.starts_with, "banana", "nan") is False
    assert run(ex.ends_with, "banana", "na") is True
    assert run(ex.ends_with, "banana", "ba") is False


def test_starts_with_any():
    assert run(ex.starts_with_any, "banana", ("x", "ba")) is True
    assert run(ex.starts_with_any, "banana", ("x", "y")) is False


# --- 4. Case and whitespace ------------------------------------------------

def test_case():
    assert run(ex.to_upper, "abc") == "ABC"
    assert run(ex.to_lower, "ABC") == "abc"
    assert run(ex.to_title, "hello world") == "Hello World"
    assert run(ex.capitalize_first, "hello WORLD") == "Hello world"
    assert run(ex.swap_case, "Hello") == "hELLO"


def test_trim():
    assert run(ex.trim, "  hi  ") == "hi"
    assert run(ex.trim_left, "  hi  ") == "hi  "
    assert run(ex.trim_right, "  hi  ") == "  hi"


def test_strip_chars():
    assert run(ex.strip_chars, "xxyhixyx", "xy") == "hi"
    assert run(ex.strip_chars, "ababhiab", "ab") == "hi"


def test_drop_prefix_and_suffix():
    assert run(ex.drop_prefix, "unhappy", "un") == "happy"
    assert run(ex.drop_prefix, "happy", "un") == "happy"
    assert run(ex.drop_suffix, "file.txt", ".txt") == "file"
    assert run(ex.drop_suffix, "file.md", ".txt") == "file.md"


# --- 5. Splitting and joining ---------------------------------------------

def test_split_on():
    assert run(ex.split_on, "a,b,,c", ",") == ["a", "b", "", "c"]


def test_split_words():
    assert run(ex.split_words, "  a   b  ") == ["a", "b"]
    assert run(ex.split_words, "") == []


def test_split_once():
    assert run(ex.split_once, "a=b=c", "=") == ["a", "b=c"]


def test_split_once_from_right():
    assert run(ex.split_once_from_right, "a=b=c", "=") == ["a=b", "c"]


def test_split_lines():
    assert run(ex.split_lines, "x\ny\n") == ["x", "y"]


def test_partition_on():
    assert run(ex.partition_on, "key=val=ue", "=") == ("key", "=", "val=ue")


def test_join_with():
    assert run(ex.join_with, ["a", "b", "c"], "-") == "a-b-c"


def test_join_numbers():
    assert run(ex.join_numbers, [1, 2, 3], ",") == "1,2,3"


# --- 6. Replacing and padding ---------------------------------------------

def test_replace():
    assert run(ex.replace_all, "a-b-c", "-", "+") == "a+b+c"
    assert run(ex.replace_first, "a-b-c", "-", "+") == "a+b-c"
    assert run(ex.remove_substring, "a-b-c", "-") == "abc"


def test_padding():
    assert run(ex.pad_zeros, "42", 5) == "00042"
    assert run(ex.pad_right, "ab", 5, ".") == "ab..."
    assert run(ex.pad_left, "ab", 5, ".") == "...ab"
    assert run(ex.center_text, "ab", 6, "*") == "**ab**"


# --- 7. Classification and character codes --------------------------------

def test_classification():
    assert run(ex.is_all_letters, "abc") is True
    assert run(ex.is_all_letters, "ab1") is False
    assert run(ex.is_all_digits, "123") is True
    assert run(ex.is_all_digits, "12a") is False
    assert run(ex.is_all_alnum, "a1") is True
    assert run(ex.is_all_alnum, "a-1") is False
    assert run(ex.is_blank, "   ") is True
    assert run(ex.is_blank, " a ") is False
    assert run(ex.is_blank, "") is False


def test_char_codes():
    assert run(ex.char_code, "a") == 97
    assert run(ex.code_to_char, 98) == "b"
    assert run(ex.letter_index, "c") == 2
    assert run(ex.letter_index, "a") == 0


def test_shift_letter():
    assert run(ex.shift_letter, "a", 1) == "b"
    assert run(ex.shift_letter, "y", 3) == "b", "must wrap past z"
    assert run(ex.shift_letter, "z", 1) == "a"


# --- 8. Building and transforming -----------------------------------------

def test_build_digits():
    assert run(ex.build_digits, 12) == "012345678901"
    assert run(ex.build_digits, 0) == ""


def test_sorted_chars():
    assert run(ex.sorted_chars, "cba") == "abc"
    assert run(ex.sorted_chars, "banana") == "aaabnn"


def test_char_list():
    assert run(ex.char_list, "abc") == ["a", "b", "c"]


def test_unique_chars_in_order():
    assert run(ex.unique_chars_in_order, "banana") == "ban"
    assert run(ex.unique_chars_in_order, "") == ""


def test_reverse_words():
    assert run(ex.reverse_words, "the sky is blue") == "blue is sky the"
    assert run(ex.reverse_words, "one") == "one"


def test_count_vowels():
    assert run(ex.count_vowels, "banana") == 3
    assert run(ex.count_vowels, "xyz") == 0


def test_remove_spaces():
    assert run(ex.remove_spaces, "a b c") == "abc"


def test_digits_only():
    assert run(ex.digits_only, "a1b22") == "122"
    assert run(ex.digits_only, "abc") == ""
