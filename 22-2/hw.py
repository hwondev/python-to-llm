import numpy as np

from linreg import fit, predict
from report import load
from xy import make_xy

if __name__ == "__main__":
    t, _ = load()
    for m in np.unique(t["menu"]):                          # ① 금요일 열 붙이기
        X, y = make_xy(t, m)
        fri = t[t["menu"] == m]["weekday"] == "fri"
        w_temp, w_end, w_fri, b = fit(np.column_stack([X, fri]), y)
        print(f"① {m:>9}  기온 {w_temp:+.2f}  주말 {w_end:+.2f}  금요일 {w_fri:+.2f}")
    coef = fit(*make_xy(t, "tea"))                          # ② 차 모델로 두 날 예측
    hot_end, cold_day = predict(coef, np.array([[30.0, 1.0], [15.0, 0.0]]))
    print(f"② tea  30도 주말 {hot_end:.1f}잔 · 15도 평일 {cold_day:.1f}잔")
