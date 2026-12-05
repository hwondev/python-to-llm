import numpy as np

from grid import XS, YS
from kernels import rbf
from ksvm import fit, score
from ring import R, Ry
from shapes import Q, Qy


def test_gamma_half():                           # ① g 0.5 → 서포트 벡터 10개 · 길 안 365칸
    gx, gy = np.meshgrid(XS, YS)
    G = np.column_stack([gx.ravel(), gy.ravel()])
    a, b = fit(rbf(R, R, 0.5), Ry)
    s = score(rbf(G, R, 0.5), a, Ry, b)
    assert np.sum(a > 1e-9) == 10 and np.sum(abs(s) < 1) == 365


def test_xor_rbf():                              # ② 엇갈린 네 무리 · 가우스 커널 → 12개
    a, b = fit(rbf(Q, Q, 0.5), Qy)
    assert np.sum(a > 1e-9) == 12
