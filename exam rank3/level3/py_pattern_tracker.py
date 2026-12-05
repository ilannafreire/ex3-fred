"""
Rank 03 · Level 3 · py_pattern_tracker.py
Assignment: count adjacent digit pairs where the 2nd is exactly 1 greater than the 1st.
           A 9 followed by 0 is NOT valid.
Signature:  def pattern_tracker(text: str) -> int:

MEMORY: plain index loop; ord(b) == ord(a) + 1 (9→0 fails automatically).
"""


def pattern_tracker(text: str) -> int:
    count = 0
    for i in range(len(text) - 1):
        a, b = text[i], text[i + 1]
        if a.isdigit() and b.isdigit() and ord(b) == ord(a) + 1:
            count += 1
    return count


if __name__ == "__main__":
    assert pattern_tracker("123") == 2
    assert pattern_tracker("12a34") == 2
    assert pattern_tracker("987654321") == 0
    assert pattern_tracker("01234567") == 7
    assert pattern_tracker("abc") == 0
    assert pattern_tracker("1a2b3c4") == 0
    assert pattern_tracker("112233") == 2
    print("py_pattern_tracker: all examples OK")
