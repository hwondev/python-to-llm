import numpy as np


def entropy(y):                                  # 섞인 정도 — 한쪽뿐이면 0 · 반반이면 1
    p = y.mean()                                 # 바쁜 날의 비율
    if p in (0.0, 1.0):
        return 0.0
    return float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))


def gain(y, yes):                                # 질문 하나로 줄어든 섞임 — 정보 이득
    w = yes.mean()                               # 예라고 답한 날의 비율
    after = w * entropy(y[yes]) + (1 - w) * entropy(y[~yes])
    return float(entropy(y) - after)
