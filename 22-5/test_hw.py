from hw import boundary
from report import load
from xy import make_xy

t, _ = load()


def test_higher_bar_hotter_boundary():           # 기준을 올리면 바쁜 날이 줄고 경계가 더워져요
    X, cups = make_xy(t, "americano")
    _, wd45, we45 = boundary(X, (cups >= 45).astype(float))
    _, wd50, we50 = boundary(X, (cups >= 50).astype(float))
    assert (cups >= 50).sum() < (cups >= 45).sum()
    assert wd50 > wd45 and we50 > we45


def test_tea_busy_when_cold():                   # 차는 기온 계수 마이너스 · 주말 계수 플러스
    X, cups = make_xy(t, "tea")
    coef, wd, we = boundary(X, (cups >= 22).astype(float))
    assert coef[0] < 0 < coef[1]
    assert wd < we
