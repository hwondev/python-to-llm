import numpy as np

from kkt import fit
from margin import X, Y

xm, xp = np.array([0.0, 0.0]), np.array([4.0, 2.0])     # ① two.py의 두 점 바꾸기
d = xp - xm
a = 2 / (d @ d)
w = a * d
b = -w @ (xp + xm) / 2
print(f"① 승수 α = {a:.2f} · w = {w} · b = {b:.1f} · 마진 {1 / np.linalg.norm(w):.3f}")
print(f"① 두 점 거리의 절반 = {np.linalg.norm(d) / 2:.3f}")

w, b, a = fit(np.delete(X, 4, axis=0), np.delete(Y, 4))  # ② 점 (3, 3) 지우기
print(f"② 승수 α = {a.round(3)}")
print(f"② w = {w.round(3)} · b = {b:.3f} · 마진 {1 / np.linalg.norm(w):.3f}")
