import numpy as np

from linreg import fit, predict
from report import load
from xy import make_xy

t, _ = load()


def test_friday_weight_is_near_zero():           # 숨긴 규칙에 금요일은 없어요
    for m in np.unique(t["menu"]):
        X, y = make_xy(t, m)
        fri = t[t["menu"] == m]["weekday"] == "fri"
        assert abs(fit(np.column_stack([X, fri]), y)[2]) < 1


def test_cold_weekday_beats_hot_weekend():       # 차는 15도 평일이 30도 주말보다 많이 팔려요
    coef = fit(*make_xy(t, "tea"))
    hot_end, cold_day = predict(coef, np.array([[30.0, 1.0], [15.0, 0.0]]))
    assert cold_day > hot_end
