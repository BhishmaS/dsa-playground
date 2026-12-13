"""Lesson 0: int, float, bool — Python's numbers.

Run it:  python -m dsa.data_structures.numbers

Python has no primitives. int, float and bool are objects, and bool is a
SUBCLASS of int. Two differences from C#/Java cause real bugs:

    1. int never overflows. No long, no BigInteger, no overflow guards.
    2. // floors toward negative infinity, and % takes the sign of the divisor.

COMPLEXITY
    Arithmetic on small ints              O(1)
    Arithmetic on huge ints               grows with digit count
    x ** y, math.factorial                expensive; mind the size
    Bit operations                        O(1) for machine-sized ints
"""
import math


# --- 1. int: exact and unbounded -------------------------------------------

def unbounded() -> dict[str, object]:
    return {
        "big": 2 ** 100,                 # exact, no overflow
        "digits": len(str(2 ** 100)),    # 31
        # mid can never overflow, unlike in C#/Java
        "safe_mid": (2 ** 62 + 2 ** 62) // 2,
        # Problems still ask for a modulus because OTHER languages overflow.
        "modulus": (2 ** 100) % (10 ** 9 + 7),
    }


# --- 2. Division: the three operators --------------------------------------

def division() -> dict[str, object]:
    return {
        "true_div": 7 / 2,          # 3.5   ALWAYS a float
        "true_div_exact": 4 / 2,    # 2.0   still a float
        "floor_div": 7 // 2,        # 3     int when both are ints
        "floor_div_float": 7.0 // 2,  # 3.0 float if either is a float
        "modulo": 7 % 2,            # 1
        "divmod": divmod(7, 2),     # (3, 1)  both at once
        # NEGATIVES: Python floors, C# truncates toward zero.
        "neg_floor": -7 // 2,       # -4   (C#: -3)
        "neg_mod": -7 % 3,          # 2    (C#: -1)
        "neg_trunc": int(-7 / 2),   # -3   int() truncates toward zero
        # A non-negative % is handy: circular indexing just works.
        "wrap_back": (0 - 1) % 5,   # 4
    }


# --- 3. bool is an int -----------------------------------------------------

def booleans() -> dict[str, object]:
    flags = [True, False, True]
    return {
        "is_int": isinstance(True, int),   # True
        "true_value": True + True,         # 2
        "sum_of_flags": sum(flags),        # 2   counting without a loop
        "count_matching": sum(x > 2 for x in [1, 3, 5]),   # 2
        # Falsy values: 0, 0.0, "", [], {}, set(), None, False
        "zero_falsy": bool(0),             # False
        "empty_falsy": bool([]),           # False
    }


# --- 4. float: approximate and fixed-width ---------------------------------

def floats() -> dict[str, object]:
    return {
        "sum_error": 0.1 + 0.2,                  # 0.30000000000000004
        "not_equal": (0.1 + 0.2) == 0.3,         # False
        "close_enough": abs((0.1 + 0.2) - 0.3) < 1e-9,   # True  <- compare this way
        # Above 2**53 floats cannot tell consecutive integers apart.
        "precision_loss": float(2 ** 53) == float(2 ** 53 + 1),   # True
        # Sentinels for min/max problems.
        "inf": math.inf,
        "neg_inf": -math.inf,
        "inf_beats_int": math.inf > 10 ** 100,   # True
        # nan is not equal to itself: never use == on it.
        "nan_self": math.nan == math.nan,        # False
        "is_nan": math.isnan(math.nan),          # True
        "is_integer": (4.0).is_integer(),        # True
    }


# --- 5. Converting and rounding --------------------------------------------

def rounding() -> dict[str, object]:
    return {
        "truncate_pos": int(3.9),        # 3    toward zero
        "truncate_neg": int(-3.9),       # -3   toward zero, unlike //
        "floor_neg": math.floor(-3.9),   # -4
        "ceil": math.ceil(3.1),          # 4
        # round() uses banker's rounding: ties go to the EVEN number.
        "round_half_down": round(2.5),   # 2
        "round_half_up": round(3.5),     # 4
        "round_places": round(3.14159, 2),   # 3.14
        # Exact integer sqrt: int(n ** 0.5) is off by one for large n.
        "isqrt": math.isqrt(10 ** 18),   # 1000000000
        "from_binary": int("1010", 2),   # 10
        "from_hex": int("ff", 16),       # 255
    }


# --- 6. Bit operations -----------------------------------------------------

def bits() -> dict[str, object]:
    n = 0b1011   # 11
    return {
        "and": n & 0b0110,       # 2
        "or": n | 0b0100,        # 15
        "xor": n ^ 0b1111,       # 4
        "left": n << 1,          # 22
        "right": n >> 1,         # 5
        "to_binary": bin(n),             # '0b1011'
        "binary_digits": bin(n)[2:],     # '1011'
        "bit_length": n.bit_length(),    # 4
        "bit_count": n.bit_count(),      # 3   (Python 3.10+)
        # Integers act as INFINITE two's complement:
        "not_five": ~5,                  # -6
        "neg_shift": -8 >> 1,            # -4  arithmetic shift; there is no >>>
        # To emulate 32-bit unsigned behaviour, mask explicitly:
        "masked": (-1) & 0xFFFFFFFF,     # 4294967295
        # Classic tricks:
        "is_power_of_two": n & (n - 1),      # non-zero -> 11 is not a power of two
        "lowest_set_bit": n & -n,            # 1
        "clear_lowest": n & (n - 1),         # 10
    }


# --- 7. math helpers worth knowing -----------------------------------------

def helpers() -> dict[str, object]:
    return {
        "gcd": math.gcd(12, 18),           # 6
        "lcm": math.lcm(4, 6),             # 12
        "factorial": math.factorial(5),    # 120
        "comb": math.comb(5, 2),           # 10   n choose k
        "perm": math.perm(5, 2),           # 20
        "log2": math.log2(1024),           # 10.0
        "abs": abs(-7),                    # 7
        "pow_mod": pow(2, 100, 1000),      # 376  fast modular exponentiation
        "clamp": max(0, min(10, 15)),      # 10   idiomatic clamp
    }


if __name__ == "__main__":
    for name, fn in [("unbounded", unbounded), ("division", division),
                     ("booleans", booleans), ("floats", floats),
                     ("rounding", rounding), ("bits", bits), ("helpers", helpers)]:
        print(f"--- {name}")
        for k, v in fn().items():
            print(f"  {k:<18} {v!r}")
