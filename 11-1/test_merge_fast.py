import random
from merge_fast import merge, merge_sort


def test_merge():
    assert merge([1, 4, 9], [2, 3, 10]) == [1, 2, 3, 4, 9, 10]


def test_same_as_sorted():
    random.seed(7)
    for n in [0, 1, 2, 9, 100]:
        nums = [random.randint(0, 20) for i in range(n)]
        assert merge_sort(nums) == sorted(nums)
