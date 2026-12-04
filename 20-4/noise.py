import numpy as np

from line import grad, make_points

x, y = make_points(1000)
print(f"점 1000개 모두   w 쪽 기울기 {grad(0.0, 0.0, x, y)[0]:.3f}")
rng = np.random.default_rng(2)
for batch in (1, 10, 100, 1000):                 # 같은 자리 (0, 0)에서 2000번 어림해 봐요
    est = []
    for _ in range(2000):
        idx = rng.integers(0, 1000, batch)
        est.append(grad(0.0, 0.0, x[idx], y[idx])[0])
    print(f"묶음 {batch:>4}  어림 평균 {np.mean(est):.3f}  흔들림 {np.std(est):.3f}")
