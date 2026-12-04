import numpy as np

from margin import X, Y


def solve(X, y, S):                              # 가장자리라고 본 점 S로 라그랑주 조건 풀기
    k = len(S)
    A = np.zeros((k + 1, k + 1))
    A[:k, :k] = (X[S] @ X[S].T) * y[S]           # Σⱼ αⱼ yⱼ (xⱼ·xᵢ) + b = yᵢ
    A[:k, k] = 1
    A[k, :k] = y[S]                              # Σⱼ αⱼ yⱼ = 0
    sol = np.linalg.solve(A, np.append(y[S], 0.0))
    a = np.zeros(len(y))
    a[S] = sol[:k]
    return a, sol[k]


def fit(X, y, show=False):
    pos, neg = np.where(y == 1)[0], np.where(y == -1)[0]
    D = ((X[pos][:, None] - X[neg][None]) ** 2).sum(axis=2)   # 두 무리 사이 거리²
    i, j = np.unravel_index(D.argmin(), D.shape)
    S = [int(neg[j]), int(pos[i])]               # 맨 처음: 가장 가까운 한 쌍
    while True:
        a, b = solve(X, y, S)
        w = (a * y) @ X                          # w = Σ αᵢ yᵢ xᵢ
        m = y * (X @ w + b)                      # 모든 점이 1 이상이어야 해요
        if show:
            print(f"S = {X[S].tolist()} · 가장 작은 값 {m.min():.2f}")
        if a.min() < -1e-9:                      # 승수가 음수면 그 점은 빼요
            S.remove(int(a.argmin()))
        elif m.min() < 1 - 1e-9:                 # 1보다 작은 점을 가장자리에 더해요
            S.append(int(m.argmin()))
        else:
            return w, b, a


if __name__ == "__main__":
    w, b, a = fit(X, Y, show=True)
    print(f"승수 α = {a.round(3)}")
    print(f"w = {w.round(3)} · b = {b:.3f} · 마진 1 / ‖w‖ = {1 / np.linalg.norm(w):.3f}")
    print(f"길이 1로 맞추면 w = {(w / np.linalg.norm(w)).round(3)} · "
          f"b = {b / np.linalg.norm(w):.3f}")
