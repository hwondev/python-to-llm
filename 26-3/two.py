import numpy as np

if __name__ == "__main__":
    xm, xp = np.array([1.0, 1.0]), np.array([3.0, 3.0])   # −1 점 · +1 점
    d = xp - xm
    a = 2 / (d @ d)                                       # 라그랑주 조건에서 나온 승수
    w = a * d                                             # w = α (x₊ − x₋)
    b = -w @ (xp + xm) / 2                                # 두 점의 한가운데에서 0
    print(f"승수 α = {a} · w = {w} · b = {b}")
    print(f"+1 점 {w @ xp + b:+.1f} · −1 점 {w @ xm + b:+.1f}")
    print(f"마진 1 / ‖w‖ = {1 / np.linalg.norm(w):.3f} · "
          f"두 점 거리의 절반 = {np.linalg.norm(d) / 2:.3f}")
