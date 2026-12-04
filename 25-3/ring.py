import numpy as np

from ksvm import fit, poly, score

inner = [(0, 0), (1, 0.5), (-0.5, 1), (-1, -0.5), (0.5, -1)]               # −1 · 가운데
outer = [(2.5, 0.5), (1, 2.5), (-2, 2), (-2.5, -1), (0.5, -2.5), (2, -2)]  # +1 · 바깥
R = np.array(inner + outer, dtype=float)
Ry = np.array([-1] * 5 + [1] * 6)

if __name__ == "__main__":
    K = poly(R, R)
    a, b = fit(K, Ry)
    print(f"승수 있는 점 {np.sum(a > 1e-9)}개 · b = {b:.3f}")
    print("모든 점이 1 이상?", bool(np.all(Ry * score(K, a, Ry, b) > 1 - 1e-9)))
    new = np.array([[0.3, 0.3], [1.5, 1.5], [3.0, 3.0], [-1.5, 0.0]])
    for p, s in zip(new.tolist(), score(poly(new, R), a, Ry, b)):
        print(f"새 점 {p} → 점수 {s:+.2f} → {'바깥 +1' if s > 0 else '가운데 −1'}")
