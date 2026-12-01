import random
from insertion import insertion_sort


def test_same_as_sorted():
    random.seed(7)
    for n in [0, 1, 2, 9, 100]:
        nums = [random.randint(0, 20) for i in range(n)]
        assert insertion_sort(nums) == sorted(nums)


def test_keeps_original():
    nums = [3, 1, 2]
    insertion_sort(nums)
    assert nums == [3, 1, 2]
