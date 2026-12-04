import numpy as np

from report import load
from table import group
from xy import make_xy

t, blank = load()


def test_band_edges():                           # 경계값은 오른쪽 구간으로
    assert list(np.digitize([19.9, 20, 24.9, 25], [20, 25])) == [0, 1, 1, 2]


def test_sales_total():                          # 메뉴마다 매출의 합 = 두 달 매출
    assert sum(group(t, "menu", "sales", np.sum).values()) == 20_876_500


def test_make_xy_shape():                        # 60일 × 특징 2개 · 주말은 16일
    X, y = make_xy(t, "americano")
    assert X.shape == (60, 2) and y.shape == (60,) and X[:, 1].sum() == 16
