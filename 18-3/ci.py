import math

import numpy as np


def ci(x):                                       # 데이터만으로 평균 ± 2 표준오차
    m = float(np.mean(x))
    se = float(np.std(x, ddof=1)) / math.sqrt(len(x))   # σ 대신 데이터의 표준편차
    return m - 2 * se, m + 2 * se
