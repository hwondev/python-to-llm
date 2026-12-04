import numpy as np

from line import grad, loss, make_points


def sgd(x, y, lr, batch, steps, seed=1):
    rng = np.random.default_rng(seed)
    w, b = 0.0, 0.0
    for _ in range(steps):
        idx = rng.integers(0, len(x), batch)     # 점 batch개를 무작위로 뽑아요
        gw, gb = grad(w, b, x[idx], y[idx])      # 뽑은 점으로만 기울기를 어림해요
        w, b = w - lr * gw, b - lr * gb
    return w, b


if __name__ == "__main__":
    x, y = make_points(1000)
    for steps in (10, 50, 100, 200, 500):
        w, b = sgd(x, y, 0.1, 10, steps)
        print(f"묶음 10  {steps:>3}걸음  w = {w:.4f}  b = {b:.4f}  손실 {loss(w, b, x, y):.4f}  본 점 {steps * 10:>4}개")
