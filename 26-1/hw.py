import numpy as np

from grid import XS, YS, draw
from kernels import rbf
from ksvm import fit, score
from ring import R, Ry
from shapes import Q, Qy

gx, gy = np.meshgrid(XS, YS)
G = np.column_stack([gx.ravel(), gy.ravel()])
for g in (0.5, 1.0):                                     # ① 지도 없이 숫자만
    a, b = fit(rbf(R, R, g), Ry)
    s = score(rbf(G, R, g), a, Ry, b)
    k, street = np.sum(a > 1e-9), np.sum(abs(s) < 1)
    print(f"① g = {g} · 서포트 벡터 {k}개 · 길 안 칸 {street} / {s.size}")

a, s = draw(lambda A, B: rbf(A, B, 0.5), Q, Qy)          # ② 엇갈린 네 무리 · 가우스 커널
print(f"② xor · g = 0.5 · 서포트 벡터 {np.sum(a > 1e-9)}개 · 길 안 칸 {np.sum(abs(s) < 1)}")
