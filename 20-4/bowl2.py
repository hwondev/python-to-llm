import numpy as np

H = np.array([[2.0, 0.0], [0.0, 20.0]])          # x 쪽 굽은 정도 2 · y 쪽 20


def loss(p):                                     # x² + 10y² = ½ pᵀ H p
    return 0.5 * p @ H @ p


def grad(p):                                     # 기울기 (2x, 20y) = H @ p
    return H @ p


def descend(grad, p, lr, steps):                 # 20-1과 같아요 · 이제 p는 점 (x, y)
    path = [p]
    for _ in range(steps):
        p = p - lr * grad(p)
        path.append(p)
    return np.array(path)


if __name__ == "__main__":
    path = descend(grad, np.array([10.0, 1.0]), 0.09, 30)
    for step in (0, 1, 2, 3, 4, 10, 20, 30):
        x, y = path[step]
        print(f"{step:>2}걸음  x = {x:7.4f}  y = {y:7.4f}  손실 {loss(path[step]):8.4f}")
