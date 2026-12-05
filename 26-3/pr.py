import numpy as np


def counts(h, y):                                # 예측 h · 정답 y (1 = 바쁨) → 네 칸
    tp = int(np.sum((h == 1) & (y == 1)))        # 바쁘다 했고 진짜 바쁨
    fp = int(np.sum((h == 1) & (y == 0)))        # 바쁘다 했는데 한가함
    fn = int(np.sum((h == 0) & (y == 1)))        # 한가하다 했는데 바쁨
    tn = int(np.sum((h == 0) & (y == 0)))        # 한가하다 했고 진짜 한가함
    return tp, fp, fn, tn


def precision(tp, fp):                           # 바쁘다 한 날 중 진짜 바쁜 날
    return tp / (tp + fp) if tp + fp else 0.0    # 한 번도 안 불렀으면 0


def recall(tp, fn):                              # 진짜 바쁜 날 중 맞힌 날
    return tp / (tp + fn) if tp + fn else 0.0
