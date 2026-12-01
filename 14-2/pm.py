import numpy as np


def with_eigs(a, b):                             # 고유값 a는 (1, 1) 방향 · b는 (1, −1) 방향
    return np.array([[a + b, a - b], [a - b, a + b]]) / 2


def steps_needed(A, tol=1e-6, limit=10_000):     # 방향이 거의 안 바뀔 때까지 몇 번 곱하나
    v = np.zeros(len(A))
    v[0] = 1.0                                   # (1, 0, …)에서 시작
    for k in range(1, limit + 1):
        w = A @ v
        w /= np.linalg.norm(w)
        if np.linalg.norm(w - v) < tol:
            return k
        v = w
    return limit


def link_matrix(links):                          # L[j, i] = i에서 j로 가는 링크 하나의 몫
    n = len(links)
    L = np.zeros((n, n))
    for i, outs in links.items():
        for j in outs:
            L[j, i] = 1 / len(outs)
    return L


def pagerank(links, d=0.85, steps=50):           # d = 링크를 따라갈 확률
    n = len(links)
    G = d * link_matrix(links) + (1 - d) / n     # 가끔은 아무 페이지로 건너뛰기
    r = np.ones(n) / n                           # 처음엔 모두 같은 점수
    for _ in range(steps):
        r = G @ r                                # 거듭제곱법 — 합은 늘 1
    return r
