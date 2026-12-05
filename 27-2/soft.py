import numpy as np

from em import e_step, em
from stay import x

w, m, s = em(x, m=[20, 30], s=[10, 10])
r = e_step(x, w, m, s)                           # (30, 2) 책임 표
for v in (14, 18, 25):
    i = list(x).index(v)
    print(f"{v}분 손님 → 잠깐 {r[i, 0]:.2f} · 앉음 {r[i, 1]:.2f}")
print("책임 합:", r.sum(axis=0).round(1), "· 줄마다 합:", np.unique(r.sum(axis=1).round(6)))
