import random
from selection import selection_sort
from merge import merge, merge_sort


def test_merge():
    assert merge([1, 4, 9], [2, 3, 10]) == [1, 2, 3, 4, 9, 10]


def test_same_as_sorted():
    random.seed(7)
    for n in [0, 1, 2, 9, 100]:
        nums = [random.randint(0, 20) for i in range(n)]   # 같은 값도 섞여요
        assert selection_sort(nums) == sorted(nums)
        assert merge_sort(nums) == sorted(nums)


def test_keeps_original():
    nums = [3, 1, 2]
    selection_sort(nums)
    merge_sort(nums)
    assert nums == [3, 1, 2]                     # 원본은 그대로예요
