from dup import has_dup_fast
from dup_sorted import has_dup_sorted


def test_same_as_fast():
    for case in [[3, 1, 2], [3, 1, 3], [], [7]]:
        assert has_dup_sorted(case) == has_dup_fast(case)


def test_far_apart():
    assert has_dup_sorted([5, 1, 9, 2, 5])       # 멀리 떨어진 같은 값도 찾아요
