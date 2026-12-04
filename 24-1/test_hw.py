import numpy as np

from cvpred import cv_proba
from models import Logistic, Pipe, Scaler
from report import load
from roc import auc, pair_auc, roc_points
from xy import make_xy


def test_order_kept():                           # ① 55잔에서도 넓이 순서 그대로
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 55).astype(float)
    a = [auc(roc_points(cv_proba(lambda: Pipe(Scaler(), Logistic()), Z, y), y))
         for Z in (X, X[:, :1], X[:, 1:])]
    assert a[0] > a[1] > a[2]


def test_by_hand():                              # ② 여섯 쌍 중 네 쌍
    p = np.array([0.9, 0.7, 0.3, 0.6, 0.4])
    assert np.isclose(pair_auc(p, np.array([1.0, 1, 1, 0, 0])), 4 / 6)
