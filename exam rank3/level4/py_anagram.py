"""
Rank 03 · Level 4 · py_anagram.py
Assignment: same letters with same counts, ignoring case and spaces.
Signature:  def anagram(s1: str, s2: str) -> bool:

MEMORY: one dict, +1 for s1 letters and -1 for s2 letters; all counts must end at 0.
        Hand-written counting with a plain dict.
"""


def anagram(s1: str, s2: str) -> bool:
    counts = {}
    for s, sign in ((s1, 1), (s2, -1)):
        for c in s:
            if not c.isspace():
                c = c.lower()
                counts[c] = counts.get(c, 0) + sign
    for n in counts.values():
        if n != 0:
            return False
    return True


if __name__ == "__main__":
    assert anagram("listen", "silent") is True
    assert anagram("Triangle", "Integral") is True
    assert anagram("Dormitory", "Dirty Room") is True
    assert anagram("hello", "world") is False
    assert anagram("", "") is True
    assert anagram("abc", "abcc") is False
    print("py_anagram: all examples OK")
