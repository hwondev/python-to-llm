import numpy as np

from cvpred import cv_proba
from models import Logistic, Pipe, Scaler
from pr import counts, precision, recall
from report import load
from xy import make_xy


def test_rarer_days():                           # ① 55잔 이상 → TP 5 · FP 1 · FN 2 · TN 52
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 55).astype(float)
    p = cv_proba(lambda: Pipe(Scaler(), Logistic()), X, y)
    assert counts((p >= 0.5).astype(float), y) == (5, 1, 2, 52)


def test_by_hand():                              # ② 8 ÷ 10 = 0.8 · 8 ÷ 12
    assert precision(8, 2) == 0.8 and np.isclose(recall(8, 4), 2 / 3)
