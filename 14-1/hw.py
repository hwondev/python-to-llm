import numpy as np


def orth_basis(A, tol=1e-10):                    # 13-5 과제 답 — 쓸모 있는 방향만 모으기
    A = np.asarray(A, float)
    kept = []
    for j in range(A.shape[1]):
        v = A[:, j].copy()
        for _ in range(2):                       # 두 번 빼기 (13-5)
            for q in kept:
                v -= (q @ v) * q
        if np.linalg.norm(v) > tol:              # 남은 길이가 있을 때만
            kept.append(v / np.linalg.norm(v))
    return np.array(kept).reshape(-1, A.shape[0]).T   # 방향들을 열로


if __name__ == "__main__":
    for A in (np.arange(1, 10).reshape(3, 3),
              [[1, 2, 3, 0], [2, 4, 6, 1], [3, 6, 9, 1]]):   # 13-2의 B
        Q = orth_basis(A)
        ok = np.allclose(Q.T @ Q, np.eye(Q.shape[1]))
        print(f"방향 {Q.shape[1]}개 · 랭크 {np.linalg.matrix_rank(A)} · Q.T @ Q == I {ok}")
