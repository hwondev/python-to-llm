import numpy as np

from grid import draw
from kernels import rbf
from ksvm import poly
from ring import R, Ry
from shapes import Q, Qy


def test_rbf_near_far():                         # 같은 점은 1 · 멀수록 0에 가까워요
    k = rbf(np.zeros((1, 2)), np.array([[0, 0], [1, 0], [3, 0]]))[0]
    assert k[0] == 1 and k[0] > k[1] > k[2] > 0


def test_xor_corners():                          # 엇갈린 네 무리 — 같은 부호 칸만 +
    a, s = draw(poly, Q, Qy)
    assert s[0, -1] > 0 and s[-1, 0] > 0 and s[0, 0] < 0 and s[-1, -1] < 0


def test_big_g_more_street():                    # g가 크면 길 안(모르는 칸)이 늘어요
    a1, s1 = draw(lambda A, B: rbf(A, B, 0.2), R, Ry)
    a2, s2 = draw(lambda A, B: rbf(A, B, 2), R, Ry)
    assert np.sum(abs(s2) < 1) > np.sum(abs(s1) < 1)
