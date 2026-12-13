"""Lesson 0 drills: numbers. One operation each.

Run: pytest tests/test_numbers.py -v
Where a docstring names an operation, use that one.
"""
import math  # noqa: F401  (available for the drills that need it)

# ===========================================================================
# 1. Division and modulo
# ===========================================================================


def halve(n: int) -> int:
    """n divided by two as an INT. Use //, not /. halve(7) -> 3"""
    raise NotImplementedError


def exact_divide(a: int, b: int) -> float:
    """a / b as a float. Use /."""
    raise NotImplementedError


def remainder(a: int, b: int) -> int:
    """a modulo b. Use %."""
    raise NotImplementedError


def quotient_and_remainder(a: int, b: int) -> tuple[int, int]:
    """Both at once. Use divmod. quotient_and_remainder(7, 2) -> (3, 1)"""
    raise NotImplementedError


def is_even(n: int) -> bool:
    """Whether n is even. Use % 2."""
    raise NotImplementedError


def wrap_index(i: int, n: int) -> int:
    """i wrapped into 0..n-1, working for negative i too. Use %.
    wrap_index(-1, 5) -> 4"""
    raise NotImplementedError


def truncate_toward_zero(x: float) -> int:
    """Drop the fraction, toward zero. Use int().
    truncate_toward_zero(-3.9) -> -3"""
    raise NotImplementedError


def floor_of(x: float) -> int:
    """Round down, toward negative infinity. Use math.floor.
    floor_of(-3.9) -> -4"""
    raise NotImplementedError


def ceil_of(x: float) -> int:
    """Round up. Use math.ceil."""
    raise NotImplementedError


def ceil_divide(a: int, b: int) -> int:
    """a / b rounded UP, using integers only (no float, no math.ceil).
    The idiom is -(-a // b). ceil_divide(7, 2) -> 4"""
    raise NotImplementedError


# ===========================================================================
# 2. Rounding and conversion
# ===========================================================================


def round_to(x: float, places: int) -> float:
    """x rounded to `places` decimals. Use round."""
    raise NotImplementedError


def to_int(s: str) -> int:
    """Parse a decimal string. Use int()."""
    raise NotImplementedError


def from_binary(s: str) -> int:
    """Parse a binary string. Use int() with a base. from_binary("1010") -> 10"""
    raise NotImplementedError


def from_hex(s: str) -> int:
    """Parse a hex string. Use int() with a base."""
    raise NotImplementedError


def to_binary(n: int) -> str:
    """Binary digits WITHOUT the '0b' prefix. Use bin() and slice.
    to_binary(11) -> '1011'"""
    raise NotImplementedError


def exact_sqrt(n: int) -> int:
    """Integer square root, exactly. Use math.isqrt, not n ** 0.5."""
    raise NotImplementedError


# ===========================================================================
# 3. Comparing and clamping
# ===========================================================================


def smaller(a, b):
    """The smaller of two values. Use min."""
    raise NotImplementedError


def larger(a, b):
    """The larger of two values. Use max."""
    raise NotImplementedError


def absolute(n):
    """Absolute value. Use abs."""
    raise NotImplementedError


def clamp(x: int, low: int, high: int) -> int:
    """x confined to low..high. Combine min and max.
    clamp(15, 0, 10) -> 10"""
    raise NotImplementedError


def floats_close(a: float, b: float) -> bool:
    """Whether a and b are equal within 1e-9. Never use ==."""
    raise NotImplementedError


def is_nan(x: float) -> bool:
    """Whether x is nan. Use math.isnan."""
    raise NotImplementedError


def biggest_possible() -> float:
    """A value larger than any number, for initializing a minimum search.
    Use math.inf."""
    raise NotImplementedError


# ===========================================================================
# 4. Bit operations
# ===========================================================================


def bit_and(a: int, b: int) -> int:
    """Use &."""
    raise NotImplementedError


def bit_or(a: int, b: int) -> int:
    """Use |."""
    raise NotImplementedError


def bit_xor(a: int, b: int) -> int:
    """Use ^."""
    raise NotImplementedError


def shift_left(n: int, k: int) -> int:
    """n << k."""
    raise NotImplementedError


def shift_right(n: int, k: int) -> int:
    """n >> k."""
    raise NotImplementedError


def get_bit(n: int, i: int) -> int:
    """Bit i of n, as 0 or 1. Shift then mask with 1.
    get_bit(0b1011, 1) -> 1"""
    raise NotImplementedError


def set_bit(n: int, i: int) -> int:
    """n with bit i turned on. Use | and a shifted 1."""
    raise NotImplementedError


def clear_bit(n: int, i: int) -> int:
    """n with bit i turned off. Use & with an inverted mask."""
    raise NotImplementedError


def toggle_bit(n: int, i: int) -> int:
    """n with bit i flipped. Use ^."""
    raise NotImplementedError


def count_bits(n: int) -> int:
    """How many 1 bits. Use int.bit_count()."""
    raise NotImplementedError


def bit_width(n: int) -> int:
    """How many bits n needs. Use int.bit_length()."""
    raise NotImplementedError


def is_power_of_two(n: int) -> bool:
    """True for 1, 2, 4, 8, ... and False for 0 and non-powers.
    Use the n & (n - 1) trick, and guard n > 0."""
    raise NotImplementedError


def lowest_set_bit(n: int) -> int:
    """The value of the lowest set bit. Use n & -n.
    lowest_set_bit(12) -> 4"""
    raise NotImplementedError


def to_unsigned_32(n: int) -> int:
    """n as an unsigned 32-bit value. Mask with 0xFFFFFFFF.
    to_unsigned_32(-1) -> 4294967295"""
    raise NotImplementedError


# ===========================================================================
# 5. math helpers
# ===========================================================================


def greatest_common_divisor(a: int, b: int) -> int:
    """Use math.gcd."""
    raise NotImplementedError


def least_common_multiple(a: int, b: int) -> int:
    """Use math.lcm."""
    raise NotImplementedError


def factorial_of(n: int) -> int:
    """Use math.factorial."""
    raise NotImplementedError


def choose(n: int, k: int) -> int:
    """n choose k. Use math.comb."""
    raise NotImplementedError


def power_mod(base: int, exp: int, mod: int) -> int:
    """(base ** exp) % mod, computed fast. Use pow with THREE arguments."""
    raise NotImplementedError


# ===========================================================================
# 6. Digit work (comes up constantly)
# ===========================================================================


def digit_count(n: int) -> int:
    """How many decimal digits a non-negative n has. Use str()."""
    raise NotImplementedError


def digits_of(n: int) -> list[int]:
    """The decimal digits of a non-negative n, most significant first.
    digits_of(405) -> [4, 0, 5]"""
    raise NotImplementedError


def digit_sum(n: int) -> int:
    """Sum of the decimal digits of a non-negative n."""
    raise NotImplementedError


def reverse_number(n: int) -> int:
    """A non-negative n with its digits reversed.
    reverse_number(1230) -> 321"""
    raise NotImplementedError


def last_digit(n: int) -> int:
    """The final decimal digit of a non-negative n. Use % 10."""
    raise NotImplementedError


def drop_last_digit(n: int) -> int:
    """n without its final digit. Use // 10. drop_last_digit(123) -> 12"""
    raise NotImplementedError
