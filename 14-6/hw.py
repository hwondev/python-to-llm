import numpy as np


def top_direction(X):                            # 14-5 과제 답 — 점들이 가장 넓게 퍼진 방향
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)                      # 칸마다 평균 빼기 → 가운데로
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    return Vt[0]                                 # 맨 위 줄 = 가장 큰 특잇값의 방향


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    t = rng.normal(size=200)
    X = np.outer(t, [1, 2]) + rng.normal(scale=0.1, size=(200, 2)) + [3, -1]
    d = top_direction(X)
    print("점", X.shape, "  평균", X.mean(axis=0).round(2))
    print("방향", d.round(4), "  길이", round(float(np.linalg.norm(d)), 4))
    print("(1, 2)/√5와 내적의 크기", f"{abs(d @ [1, 2]) / np.sqrt(5):.5f}")
