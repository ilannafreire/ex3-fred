"""
Rank 03 · Level 4 · py_shadow_merge.py
Assignment: merge two already sorted lists into one sorted list.
Signature:  def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:

MEMORY: two pointers, take the smaller (<= keeps stability), then glue the leftovers.
"""


def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    i = j = 0
    out = []
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            out.append(list1[i])
            i += 1
        else:
            out.append(list2[j])
            j += 1
    return out + list1[i:] + list2[j:]


if __name__ == "__main__":
    assert shadow_merge([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert shadow_merge([1, 2, 3], [4, 5, 6]) == [1, 2, 3, 4, 5, 6]
    assert shadow_merge([1], [2, 3, 4]) == [1, 2, 3, 4]
    assert shadow_merge([], [1, 2, 3]) == [1, 2, 3]
    assert shadow_merge([1, 1, 2], [1, 3, 3]) == [1, 1, 1, 2, 3, 3]
    print("py_shadow_merge: all examples OK")
