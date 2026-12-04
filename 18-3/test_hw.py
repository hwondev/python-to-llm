import math

from hw import share, sigma


def test_sigma():
    assert math.isclose(sigma, 1.4925, abs_tol=1e-4)


def test_thirty():                               # 30개 평균은 68 · 95%에 가까워요
    a, b = share(30)
    assert abs(a - 0.68) < 0.03 and abs(b - 0.95) < 0.01
