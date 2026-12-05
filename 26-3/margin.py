import numpy as np

X = np.array([[1.0, 1], [2, 1], [1, 2], [0, 2],          # −1 무리
              [3, 3], [4, 2], [5, 4], [3, 5]])           # +1 무리
Y = np.array([-1, -1, -1, -1, 1, 1, 1, 1])


def dist(w, b, X):                               # 선 w·x + b = 0까지의 거리 (부호 있음)
    return (X @ w + b) / np.linalg.norm(w)


def margin(w, b, X, y):                          # 가장 가까운 점까지 (틀린 점 있으면 음수)
    return np.min(y * dist(w, b, X))


if __name__ == "__main__":
    lines = {"세로 x₁ = 2.5": ([1, 0], -2.5), "가로 x₂ = 2.5": ([0, 1], -2.5),
             "대각선 x₁ + x₂ = 4": ([1, 1], -4), "대각선 x₁ + x₂ = 4.5": ([1, 1], -4.5)}
    for name, (w, b) in lines.items():
        print(f"{name} · 마진 {margin(np.array(w, float), b, X, Y):+.2f}")
