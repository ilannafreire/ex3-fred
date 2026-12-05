"""
Rank 03 · Level 1 · py_cryptic_sorter.py
Assignment: sort by (length, case-insensitive ASCII, vowel count), stable.
           Built-in sorting is FORBIDDEN in this subject.
Signature:  def cryptic_sorter(strings: list[str]) -> list[str]:

MEMORY: insertion sort (stable) on the key (len, lower, #vowels) — written by hand.
"""

VOWELS = "aeiouAEIOU"


def cryptic_sorter(strings: list[str]) -> list[str]:
    def key(s: str):
        return (len(s), s.lower(), sum(c in VOWELS for c in s))

    out = []
    for s in strings:
        i = len(out)
        while i and key(out[i - 1]) > key(s):   # shift bigger items right → stable
            i -= 1
        out.insert(i, s)                        # hand-written insertion sort
    return out


if __name__ == "__main__":
    assert cryptic_sorter(["apple", "cat", "banana", "dog", "elephant"]) == [
        "cat", "dog", "apple", "banana", "elephant"
    ]
    assert cryptic_sorter(["aaa", "bbb", "AAA", "BBB"]) == ["aaa", "AAA", "bbb", "BBB"]
    assert cryptic_sorter(["hello", "world", "hi", "test"]) == ["hi", "test", "hello", "world"]
    assert cryptic_sorter([]) == []
    assert cryptic_sorter([""]) == [""]
    print("py_cryptic_sorter: all examples OK")



VOWELS = "aeiouAEIOU"

def cryptic_sorter(strings: list[str]) -> list[str]:
    def key(s: str):
        return (len(s), s.lower(), sum(c in VOWELS for c in s))

    out = []
    for s in strings:
        i = len(out)
        while i and key(out[i - 1]) > key(s):
            i -= 1
        out.insert(i, s)
    return out