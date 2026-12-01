import numpy as np


def test_slice_is_view():
    a = np.arange(10)
    s = a[2:5]
    s[0] = 100
    assert a[2] == 100                           # 자른 배열을 고치면 원래 배열도 바뀌어요
    assert np.shares_memory(a, s)


def test_fancy_index_is_copy():
    a = np.arange(10)
    c = a[[2, 3, 4]]                             # 번호 목록으로 꺼내면 복사
    c[0] = 100
    assert a[2] == 2
    assert not np.shares_memory(a, c)


def test_transpose_swaps_strides():
    m = np.arange(12).reshape(3, 4)
    assert m.T.shape == (4, 3)
    assert m.T.strides == (8, 32)                # 보폭만 서로 바꿔요
    assert np.shares_memory(m, m.T)


def test_copy_is_independent():
    a = np.arange(10)
    c = a[2:5].copy()
    c[0] = 100
    assert a[2] == 2                             # copy()로 만들면 원래 배열은 그대로
    assert c.base is None
