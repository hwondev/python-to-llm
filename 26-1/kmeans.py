import numpy as np


def assign(X, C):                                # 점마다 가장 가까운 중심의 번호
    d2 = ((X[:, None] - C[None]) ** 2).sum(axis=2)
    return d2.argmin(axis=1)


def update(X, lab, k):                           # 무리마다 평균 = 새 중심
    return np.array([X[lab == j].mean(axis=0) for j in range(k)])


def cost(X, C, lab):                             # 자기 중심까지 거리²의 합
    return float(((X - C[lab]) ** 2).sum())


def kmeans(X, k, seed=0, show=False):
    rng = np.random.default_rng(seed)
    C = X[rng.choice(len(X), k, replace=False)]  # 점 k개를 뽑아 첫 중심으로
    lab = assign(X, C)
    for step in range(1, 100):
        C = update(X, lab, k)
        new = assign(X, C)
        if show:
            print(f"{step}번째 · 비용 {cost(X, C, new):.1f} · 바뀐 점 {sum(new != lab)}개")
        if np.all(new == lab):
            break
        lab = new
    return C, lab
