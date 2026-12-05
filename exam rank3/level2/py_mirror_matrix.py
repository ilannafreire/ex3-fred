"""
Rank 03 · Level 2 · py_mirror_matrix.py
Assignment: return a new matrix with every row reversed (row order preserved).
Signature:  def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:

MEMORY: one comprehension — reverse each row with [::-1].
"""


def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    return [row[::-1] for row in matrix]


if __name__ == "__main__":
    assert mirror_matrix([[1, 2, 3], [4, 5, 6]]) == [[3, 2, 1], [6, 5, 4]]
    assert mirror_matrix([[1, 2], [3, 4], [5, 6]]) == [[2, 1], [4, 3], [6, 5]]
    assert mirror_matrix([[7]]) == [[7]]
    assert mirror_matrix([[1, 2, 3, 4]]) == [[4, 3, 2, 1]]
    assert mirror_matrix([[-1, -2], [-3, -4]]) == [[-2, -1], [-4, -3]]
    print("py_mirror_matrix: all examples OK")

def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    return [row[::-1] for row in matrix]  