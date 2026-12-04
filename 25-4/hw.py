import numpy as np

from kkt import fit
from ksvm import fit as kfit, poly, score
from ring import R, Ry

x = np.array([-3.0, -2, -1, 0, 1, 2, 3, 4])            # ① x가 2인 점을 −1로 더하기
y = np.array([1, 1, -1, -1, -1, -1, 1, 1])
w, b, a = fit(np.column_stack([x, x ** 2]), y)
print(f"① w = {w.round(3)} · b = {b:.3f} · 마진 {1 / np.linalg.norm(w):.3f}")
print("① 승수 있는 점", x[a > 1e-9].tolist())
print("① 경계 두 곳", np.sort(np.roots([w[1], w[0], b])).round(2).tolist())

a, b = kfit(poly(R, R, p=3), Ry)                         # ② 삼차 커널
new = np.array([[0.3, 0.3], [1.5, 1.5], [3.0, 3.0], [-1.5, 0.0]])
print(f"② 승수 있는 점 {np.sum(a > 1e-9)}개 · b = {b:.3f}")
print("② 새 점 점수", score(poly(new, R, p=3), a, Ry, b).round(2).tolist())
