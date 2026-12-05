"""
Rank 03 · Level 3 · py_hidenp.py
Assignment: is 'small' a subsequence of 'big'? Case-sensitive, order preserved.
Signature:  def hidenp(small: str, big: str) -> bool:

MEMORY: two pointers — walk `big`, advance `small`'s index only on a match.
        Valid iff the small pointer reached the end.
"""


def hidenp(small: str, big: str) -> bool:
    j = 0
    for c in big:
        if j < len(small) and c == small[j]:
            j += 1
    return j == len(small)


if __name__ == "__main__":
    assert hidenp("abc", "a1b2c3") is True
    assert hidenp("ace", "abcde") is True
    assert hidenp("aec", "abcde") is False
    assert hidenp("", "abc") is True
    assert hidenp("abc", "ab") is False
    assert hidenp("aaaa", "aaa") is False
    assert hidenp("sing", "subsequence testing") is True
    print("py_hidenp: all examples OK")

def hidenp(small: str, big: str) -> bool:
    j = 0
    for c in big:
        if j < len(small) and c == small[j]:
            j += 1
    return j == len(small)
