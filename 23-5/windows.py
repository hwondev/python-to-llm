import numpy as np

from report import load
from split import choose
from xy import make_xy

if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    X, y = X[:48], y[:48]                        # 뒤 12일은 테스트로 남겨 둬요
    for w in range(4):                           # 검증 12일을 네 자리로 옮겨 가며
        va = np.arange(48) // 12 == w
        best, val = choose(X, y, ~va, va)
        print(f"검증 {12 * w + 1:>2} ~ {12 * w + 12}일  →  {best}차 ({val[best]:.2f}잔)")
