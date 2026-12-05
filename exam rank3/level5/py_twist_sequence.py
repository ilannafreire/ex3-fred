"""
Rank 03 · Level 5 · py_twist_sequence.py
Assignment: rotate an array right by k; the last k elements move to the front.
Signature:  def twist_sequence(arr: list[int], k: int) -> list[int]:

MEMORY: k %= len(arr); answer = arr[-k:] + arr[:-k].
"""


def twist_sequence(arr: list[int], k: int) -> list[int]:
    if not arr:
        return []
    k %= len(arr)
    return arr[-k:] + arr[:-k] if k else list(arr)


if __name__ == "__main__":
    assert twist_sequence([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert twist_sequence([1, 2, 3], 1) == [3, 1, 2]
    assert twist_sequence([1, 2, 3, 4], 0) == [1, 2, 3, 4]
    assert twist_sequence([1, 2, 3], 5) == [2, 3, 1]
    assert twist_sequence([], 3) == []
    print("py_twist_sequence: all examples OK")
