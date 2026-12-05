"""
Rank 03 · Level 4 · py_string_permutation_checker.py
Assignment: are the two strings permutations? Case-sensitive; spaces and punctuation count.
Signature:  def string_permutation_checker(s1: str, s2: str) -> bool:

MEMORY: same +1 / -1 dict trick as `anagram`, but clean NOTHING (case and spaces count).
"""


def string_permutation_checker(s1: str, s2: str) -> bool:
    counts = {}
    for s, sign in ((s1, 1), (s2, -1)):
        for c in s:
            counts[c] = counts.get(c, 0) + sign
    for n in counts.values():
        if n != 0:
            return False
    return True


if __name__ == "__main__":
    assert string_permutation_checker("abc", "bca") is True
    assert string_permutation_checker("abc", "def") is False
    assert string_permutation_checker("listen", "silent") is True
    assert string_permutation_checker("hello", "bello") is False
    assert string_permutation_checker("", "") is True
    assert string_permutation_checker("a", "") is False
    assert string_permutation_checker("Abc", "abc") is False
    assert string_permutation_checker("a gentleman", "elegant man") is True
    print("py_string_permutation_checker: all examples OK")
