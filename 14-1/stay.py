import numpy as np

A = np.array([[2, 1], [1, 2]])
for v in ([1, 0], [0, 1], [1, 2], [1, 1], [1, -1]):
    v = np.array(v)
    w = A @ v
    lam = (w @ v) / (v @ v)                      # v 방향으로 몇 배인지 (13-3 사영의 비율)
    same = np.allclose(w, lam * v)               # 그 배수만큼 늘인 v와 같으면 방향 그대로
    print(f"v = {v}   A @ v = {w}   ", f"방향 그대로 · {lam:g}배" if same else "방향이 바뀜")
