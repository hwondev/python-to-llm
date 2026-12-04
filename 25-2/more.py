import numpy as np

from overfit import errors
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    day = np.arange(len(y))
    te = day >= 40                               # 시험은 늘 뒤 20일
    print("배운 날   직선(1차)        7차")
    for n in (10, 15, 20, 30, 40):
        _, one = errors(1, X, y, day < n, te)
        _, seven = errors(7, X, y, day < n, te)
        print(f"{n:>5}일   {one:6.1f}잔  {seven:10,.1f}잔")
