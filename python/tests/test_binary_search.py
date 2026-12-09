from dsa.algorithms.binary_search import find_min


def test_find_min_rotated():
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0


def test_find_min_not_rotated():
    assert find_min([1, 2, 3]) == 1
