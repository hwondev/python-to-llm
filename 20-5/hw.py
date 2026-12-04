import numpy as np

from line import grad, loss, make_points
from sgd import sgd

if __name__ == "__main__":
    x, y = make_points(1000)
    for lr in (0.1, 0.01):
        w, b = sgd(x, y, lr, 10, 2000)
        print(f"① 학습률 {lr:<4}  2000걸음  w = {w:.4f}  b = {b:.4f}  손실 {loss(w, b, x, y):.4f}")
    rng = np.random.default_rng(2)
    est = []
    for _ in range(2000):
        idx = rng.integers(0, 1000, 400)
        est.append(grad(0.0, 0.0, x[idx], y[idx])[0])
    print(f"② 묶음 400  흔들림 {np.std(est):.3f}  (예상 1.665 ÷ √400 = {1.665 / 20:.3f})")
