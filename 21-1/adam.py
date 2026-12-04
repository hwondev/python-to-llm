import numpy as np

from bowl2 import grad, loss


def adam(grad, p, lr, steps, b1=0.9, b2=0.999, eps=1e-8):
    m = np.zeros_like(p)                         # 기울기의 이동 평균 — 모멘텀처럼 방향을 기억해요
    v = np.zeros_like(p)                         # 기울기 제곱의 이동 평균 — 방향마다 크기를 기억해요
    path = [p]
    for t in range(1, steps + 1):
        g = grad(p)
        m = b1 * m + (1 - b1) * g
        v = b2 * v + (1 - b2) * g * g
        m_hat = m / (1 - b1 ** t)                # 0에서 출발한 치우침을 바로잡아요
        v_hat = v / (1 - b2 ** t)
        p = p - lr * m_hat / (np.sqrt(v_hat) + eps)
        path.append(p)
    return np.array(path)


if __name__ == "__main__":
    path = adam(grad, np.array([10.0, 1.0]), 0.3, 200)
    for step in (0, 1, 2, 3, 10, 50, 100, 200):
        x, y = path[step]
        print(f"{step:>3}걸음  x = {x:7.4f}  y = {y:7.4f}  손실 {loss(path[step]):8.4f}")
