import numpy as np


def test_reshape_keeps_numbers():
    a = np.arange(12)
    m = a.reshape(3, 4)
    assert m.shape == (3, 4)
    assert m.reshape(12).tolist() == a.tolist()  # 다시 한 줄로 펴면 그대로


def test_strides():
    m = np.arange(12).reshape(3, 4)
    assert m.strides == (4 * 8, 8)               # 한 줄 아래 = 칸 4개 × 8바이트


def test_int8_wraps():
    b = np.array([120], dtype=np.int8)
    assert (b + 10)[0] == -126                   # 127을 넘으면 거꾸로 돌아가요
