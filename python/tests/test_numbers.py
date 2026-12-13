import math

from dsa.data_structures import numbers as N
from dsa.data_structures.exercises import numbers_ex as ex
from tests.drills import run


# ===========================================================================
# Walkthrough
# ===========================================================================

def test_unbounded():
    r = N.unbounded()
    assert r["digits"] == 31
    assert r["big"] == 1267650600228229401496703205376


def test_division_signs():
    r = N.division()
    assert r["true_div"] == 3.5
    assert r["true_div_exact"] == 2.0
    assert r["floor_div"] == 3
    assert r["divmod"] == (3, 1)
    assert r["neg_floor"] == -4, "Python floors; C# would give -3"
    assert r["neg_mod"] == 2, "Python's % takes the sign of the divisor"
    assert r["neg_trunc"] == -3, "int() truncates toward zero"
    assert r["wrap_back"] == 4


def test_booleans():
    r = N.booleans()
    assert r["is_int"] is True
    assert r["true_value"] == 2
    assert r["sum_of_flags"] == 2
    assert r["count_matching"] == 2


def test_floats():
    r = N.floats()
    assert r["not_equal"] is False
    assert r["close_enough"] is True
    assert r["precision_loss"] is True, "floats cannot separate 2**53 and 2**53+1"
    assert r["nan_self"] is False
    assert r["is_nan"] is True
    assert r["inf_beats_int"] is True


def test_rounding():
    r = N.rounding()
    assert r["truncate_neg"] == -3
    assert r["floor_neg"] == -4
    assert r["round_half_down"] == 2, "banker's rounding: ties go to even"
    assert r["round_half_up"] == 4
    assert r["isqrt"] == 10 ** 9
    assert r["from_binary"] == 10
    assert r["from_hex"] == 255


def test_bits():
    r = N.bits()
    assert r["and"] == 2
    assert r["or"] == 15
    assert r["xor"] == 4
    assert r["binary_digits"] == "1011"
    assert r["bit_count"] == 3
    assert r["not_five"] == -6
    assert r["neg_shift"] == -4
    assert r["masked"] == 4294967295
    assert r["lowest_set_bit"] == 1


def test_helpers():
    r = N.helpers()
    assert r["gcd"] == 6
    assert r["lcm"] == 12
    assert r["comb"] == 10
    assert r["pow_mod"] == 376
    assert r["clamp"] == 10


# ===========================================================================
# Drills
# ===========================================================================

def test_halve_and_divide():
    assert run(ex.halve, 7) == 3
    assert run(ex.halve, -7) == -4, "// floors"
    assert run(ex.exact_divide, 7, 2) == 3.5
    assert run(ex.remainder, 7, 2) == 1
    assert run(ex.quotient_and_remainder, 7, 2) == (3, 1)


def test_is_even():
    assert run(ex.is_even, 4) is True
    assert run(ex.is_even, 7) is False


def test_wrap_index():
    assert run(ex.wrap_index, -1, 5) == 4
    assert run(ex.wrap_index, 6, 5) == 1


def test_truncate_and_floor():
    assert run(ex.truncate_toward_zero, -3.9) == -3
    assert run(ex.truncate_toward_zero, 3.9) == 3
    assert run(ex.floor_of, -3.9) == -4
    assert run(ex.ceil_of, 3.1) == 4


def test_ceil_divide():
    assert run(ex.ceil_divide, 7, 2) == 4
    assert run(ex.ceil_divide, 6, 2) == 3
    assert run(ex.ceil_divide, 1, 5) == 1


def test_round_and_parse():
    assert run(ex.round_to, 3.14159, 2) == 3.14
    assert run(ex.to_int, "42") == 42
    assert run(ex.from_binary, "1010") == 10
    assert run(ex.from_hex, "ff") == 255
    assert run(ex.to_binary, 11) == "1011"


def test_exact_sqrt():
    assert run(ex.exact_sqrt, 16) == 4
    assert run(ex.exact_sqrt, 10 ** 18) == 10 ** 9


def test_compare_and_clamp():
    assert run(ex.smaller, 3, 5) == 3
    assert run(ex.larger, 3, 5) == 5
    assert run(ex.absolute, -7) == 7
    assert run(ex.clamp, 15, 0, 10) == 10
    assert run(ex.clamp, -5, 0, 10) == 0
    assert run(ex.clamp, 5, 0, 10) == 5


def test_float_comparison():
    assert run(ex.floats_close, 0.1 + 0.2, 0.3) is True
    assert run(ex.floats_close, 0.1, 0.2) is False
    assert run(ex.is_nan, math.nan) is True
    assert run(ex.is_nan, 1.0) is False
    assert run(ex.biggest_possible) == math.inf


def test_bit_basics():
    assert run(ex.bit_and, 0b1011, 0b0110) == 2
    assert run(ex.bit_or, 0b1011, 0b0100) == 15
    assert run(ex.bit_xor, 0b1011, 0b1111) == 4
    assert run(ex.shift_left, 11, 1) == 22
    assert run(ex.shift_right, 11, 1) == 5


def test_bit_manipulation():
    assert run(ex.get_bit, 0b1011, 0) == 1
    assert run(ex.get_bit, 0b1011, 2) == 0
    assert run(ex.set_bit, 0b1011, 2) == 0b1111
    assert run(ex.clear_bit, 0b1011, 0) == 0b1010
    assert run(ex.toggle_bit, 0b1011, 0) == 0b1010
    assert run(ex.toggle_bit, 0b1010, 0) == 0b1011


def test_bit_counts():
    assert run(ex.count_bits, 0b1011) == 3
    assert run(ex.count_bits, 0) == 0
    assert run(ex.bit_width, 0b1011) == 4
    assert run(ex.lowest_set_bit, 12) == 4
    assert run(ex.to_unsigned_32, -1) == 4294967295


def test_is_power_of_two():
    assert run(ex.is_power_of_two, 1) is True
    assert run(ex.is_power_of_two, 8) is True
    assert run(ex.is_power_of_two, 12) is False
    assert run(ex.is_power_of_two, 0) is False, "zero is not a power of two"


def test_math_helpers():
    assert run(ex.greatest_common_divisor, 12, 18) == 6
    assert run(ex.least_common_multiple, 4, 6) == 12
    assert run(ex.factorial_of, 5) == 120
    assert run(ex.choose, 5, 2) == 10
    assert run(ex.power_mod, 2, 100, 1000) == 376


def test_digit_work():
    assert run(ex.digit_count, 405) == 3
    assert run(ex.digit_count, 0) == 1
    assert run(ex.digits_of, 405) == [4, 0, 5]
    assert run(ex.digit_sum, 405) == 9
    assert run(ex.reverse_number, 1230) == 321
    assert run(ex.last_digit, 123) == 3
    assert run(ex.drop_last_digit, 123) == 12
