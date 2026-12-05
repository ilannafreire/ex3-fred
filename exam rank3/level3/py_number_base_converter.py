"""
Rank 03 · Level 3 · py_number_base_converter.py
Assignment: convert a number between bases 2..36 using digits 0-9A-Z; "ERROR" if invalid.
Signature:  def number_base_converter(number: str, from_base: int, to_base: int) -> str:

MEMORY: DIGITS alphabet; parse with n = n*b + v, emit with divmod(n, to_base).
"""

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36) or not number:
        return "ERROR"

    n = 0
    for ch in number.upper():
        v = DIGITS.find(ch)
        if v < 0 or v >= from_base:               # bad digit for this base
            return "ERROR"
        n = n * from_base + v

    out = ""
    while n:
        n, r = divmod(n, to_base)
        out = DIGITS[r] + out
    return out or "0"


if __name__ == "__main__":
    assert number_base_converter("1010", 2, 10) == "10"
    assert number_base_converter("FF", 16, 10) == "255"
    assert number_base_converter("255", 10, 16) == "FF"
    assert number_base_converter("123", 10, 2) == "1111011"
    assert number_base_converter("Z", 36, 10) == "35"
    assert number_base_converter("35", 10, 36) == "Z"
    assert number_base_converter("123", 1, 10) == "ERROR"
    assert number_base_converter("G", 16, 10) == "ERROR"
    print("py_number_base_converter: all examples OK")
