import numpy as np

from report import load
from table import group
from xy import make_xy

if __name__ == "__main__":
    t, _ = load()
    t.cols["band"] = np.digitize(t["temp"], [18, 22, 26])   # ① 경계 셋 → 구간 넷
    g = group(t[t["menu"] == "americano"], "band", "cups")
    print("① americano " + " · ".join(f"{g[k]:.1f}" for k in g))
    X, y = make_xy(t, "americano")                          # ② 가격 열 붙이기
    a = t[t["menu"] == "americano"]
    X3 = np.column_stack([X, a["price"]])
    print("② X 모양", X3.shape, "· price 열의 값", np.unique(X3[:, 2]))
