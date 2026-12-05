import numpy as np

from kkt import fit

x = np.array([-3.0, -2, -1, 0, 1, 3, 4])            # 줄 위의 점 일곱 개
y = np.array([1, 1, -1, -1, -1, 1, 1])               # 가운데 −1 · 양쪽 끝 +1
Z = np.column_stack([x, x ** 2])                     # 새 특징 (x, x²)

if __name__ == "__main__":
    for c in (x[:-1] + x[1:]) / 2:                   # 자리 하나로 가르기
        wrong = min(np.sum((x > c) != (y == 1)), np.sum((x < c) != (y == 1)))
        print(f"자리 {c:+.1f} → 틀린 점 {wrong}개")
    w, b, a = fit(Z, y)
    print(f"w = {w.round(3)} · b = {b:.3f} · 마진 {1 / np.linalg.norm(w):.3f}")
    print("승수 있는 점", x[a > 1e-9].tolist())
    print("경계 두 곳", np.sort(np.roots([w[1], w[0], b])).round(2).tolist())
