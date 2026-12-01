import numpy as np
from flip import flip, crop


def test_flip_is_view():
    img = np.arange(6, dtype=np.uint8).reshape(2, 3)
    f = flip(img)
    assert f.tolist() == [[2, 1, 0], [5, 4, 3]]  # 줄마다 거꾸로
    assert np.shares_memory(img, f)              # 숫자를 옮기지 않은 뷰


def test_crop_is_copy():
    img = np.arange(6, dtype=np.uint8).reshape(2, 3)
    c = crop(img, 0, 1, 2, 2)
    c[:] = 0
    assert img.tolist() == [[0, 1, 2], [3, 4, 5]]  # 조각을 고쳐도 원본은 그대로
