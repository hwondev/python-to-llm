import numpy as np


def gauss(x, m, s):                              # 평균 m · 표준편차 s인 종 모양의 높이
    return np.exp(-(x - m) ** 2 / (2 * s ** 2)) / (s * np.sqrt(2 * np.pi))


def e_step(x, w, m, s):                          # 점마다 무리별 책임 = 베이즈 정리
    p = w * gauss(x[:, None], m, s)              # (n, k) 표: 비율 × 높이
    return p / p.sum(axis=1, keepdims=True)


def m_step(x, r):                                # 책임을 무게로 쓴 비율 · 평균 · 표준편차
    n = r.sum(axis=0)                            # 무리마다 책임의 합 = 몫
    w = n / len(x)
    m = (r * x[:, None]).sum(axis=0) / n
    s = np.sqrt((r * (x[:, None] - m) ** 2).sum(axis=0) / n)
    return w, m, s


def loglik(x, w, m, s):                          # 이 데이터가 나올 가능도의 로그
    return float(np.log((w * gauss(x[:, None], m, s)).sum(axis=1)).sum())


def em(x, m, s, show=False):
    m, s = np.array(m, float), np.array(s, float)
    w = np.full(len(m), 1 / len(m))              # 처음 비율은 똑같이
    old = loglik(x, w, m, s)
    for step in range(1, 200):
        r = e_step(x, w, m, s)
        w, m, s = m_step(x, r)
        new = loglik(x, w, m, s)
        if show:
            print(f"{step}번째 · 로그 가능도 {new:7.2f} · 평균 {m.round(1)}")
        if new - old < 0.001:                    # 거의 안 늘면 멈춰요
            break
        old = new
    return w, m, s
