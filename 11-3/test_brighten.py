import numpy as np
from brighten import brighten


def test_stops_at_255():
    img = np.array([[200, 10]], dtype=np.uint8)
    out = brighten(img, 100)
    assert out.tolist() == [[255, 110]]          # 200 + 100은 255에서 멈춰요
    assert out.dtype == np.uint8                 # 종류는 그대로 uint8


def test_original_kept():
    img = np.array([[200, 10]], dtype=np.uint8)
    brighten(img, 100)
    assert img.tolist() == [[200, 10]]           # 원래 사진은 그대로예요
