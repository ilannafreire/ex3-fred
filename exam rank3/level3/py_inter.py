"""
Rank 03 · Level 3 · py_inter.py
Assignment: characters present in BOTH strings, no repeats, in s1 order.
Signature:  def inter(s1: str, s2: str) -> str:

MEMORY: walk s1; keep c the first time it appears, and only if it is in s2.
"""


def inter(s1: str, s2: str) -> str:
    out = ""
    for c in s1:
        if c in s2 and c not in out:
            out += c
    return out


if __name__ == "__main__":
    assert inter("hello", "world") == "lo"
    assert inter("banana", "band") == "ban"
    assert inter("abcabc", "bc") == "bc"
    assert inter("abc", "xyz") == ""
    assert inter("", "abc") == ""
    print("py_inter: all examples OK")

def inter(s1: str, s2: str) -> str:
    out = ""
    for c in s1:
        if c in s2 and c not in out:
            out += c
    return out