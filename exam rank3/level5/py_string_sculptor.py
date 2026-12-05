"""
Rank 03 · Level 5 · py_string_sculptor.py
Assignment: alternate the case of LETTERS only, starting lowercase; other chars unchanged.
Signature:  def string_sculptor(text: str) -> str:

MEMORY: a counter that ticks only on isalpha(): even → lower, odd → upper.
"""


def string_sculptor(text: str) -> str:
    out = []
    n = 0
    for c in text:
        if c.isalpha():
            out.append(c.lower() if n % 2 == 0 else c.upper())
            n += 1
        else:
            out.append(c)
    return "".join(out)


if __name__ == "__main__":
    assert string_sculptor("hello") == "hElLo"
    assert string_sculptor("Hello World") == "hElLo WoRlD"
    assert string_sculptor("   hello   ") == "   hElLo   "
    assert string_sculptor("abc123def") == "aBc123DeF"
    assert string_sculptor("Python3.9!") == "pYtHoN3.9!"
    assert string_sculptor("") == ""
    print("py_string_sculptor: all examples OK")
