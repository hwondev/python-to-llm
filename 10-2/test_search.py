from search import linear_search, binary_search
from dup import has_dup_slow, has_dup_fast

nums = list(range(0, 2000, 2))                   # 0, 2, 4, … 1998 — 정렬된 천 개


def test_same_answer():
    for t in [0, 998, 1998, 7]:                  # 7은 없는 값
        assert linear_search(nums, t)[0] == binary_search(nums, t)[0]


def test_binary_steps():
    assert binary_search(nums, 1998)[1] <= 10    # 천 개라도 열 걸음 안쪽


def test_dup():
    for case in [[1, 2, 3], [1, 2, 1], []]:
        assert has_dup_slow(case) == has_dup_fast(case)
