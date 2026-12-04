import math

import numpy as np


def ci(x, k=2):                                  # 데이터만으로 평균 ± k 표준오차 (18-3 과제로 k를 더했어요)
    m = float(np.mean(x))
    se = float(np.std(x, ddof=1)) / math.sqrt(len(x))   # σ 대신 데이터의 표준편차
    return m - k * se, m + k * se
