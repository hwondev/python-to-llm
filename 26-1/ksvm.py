import numpy as np


def poly(A, B, p=2):                             # (x·z + 1)ᵖ — 점끼리 내적 대신 쓰는 커널
    return (A @ B.T + 1) ** p


def solve(K, y, S):                              # kkt.py의 solve에서 X[S] @ X[S].T만 K로
    k = len(S)
    A = np.zeros((k + 1, k + 1))
    A[:k, :k] = K[S][:, S] * y[S]
    A[:k, k] = 1
    A[k, :k] = y[S]
    sol = np.linalg.solve(A, np.append(y[S], 0.0))
    a = np.zeros(len(y))
    a[S] = sol[:k]
    return a, sol[k]


def fit(K, y):                                   # K = 학습 점끼리의 커널 표
    pos, neg = np.where(y == 1)[0], np.where(y == -1)[0]
    d = np.diag(K)
    D = d[pos][:, None] + d[neg][None] - 2 * K[pos][:, neg]   # 새 공간에서 거리²
    i, j = np.unravel_index(D.argmin(), D.shape)
    S = [int(neg[j]), int(pos[i])]
    while True:
        a, b = solve(K, y, S)
        m = y * (K @ (a * y) + b)                # w 없이 점수 내기
        if a.min() < -1e-9:
            S.remove(int(a.argmin()))
        elif m.min() < 1 - 1e-9:
            S.append(int(m.argmin()))
        else:
            return a, b


def score(Kx, a, y, b):                          # Kx = 새 점과 학습 점 사이의 커널 표
    return Kx @ (a * y) + b


if __name__ == "__main__":
    from lift import Z, x, y
    K = np.outer(x, x) + np.outer(x ** 2, x ** 2)  # k(s, t) = s·t + s²·t² — Z 없이 x만으로
    print("Z @ Z.T와 같은 표?", np.allclose(K, Z @ Z.T))
    a, b = fit(K, y)
    print(f"승수 α = {a.round(3)} · b = {b:.3f}")
    for t in (0.5, 2.5):
        Kx = (t * x + t ** 2 * x ** 2)[None]     # 새 점 t와 학습 점 사이의 커널
        print(f"새 점 {t} → 점수 {score(Kx, a, y, b)[0]:+.2f}")
