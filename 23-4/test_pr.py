import numpy as np

from cvpred import cv_proba
from models import Majority
from pr import counts, precision, recall


def test_counts():                               # 다섯 날로 네 칸 세기
    h = np.array([1, 1, 0, 0, 1.0])
    y = np.array([1, 0, 1, 0, 1.0])
    assert counts(h, y) == (2, 1, 1, 1)


def test_precision_recall():                     # 부른 4일 중 3일 바쁨 · 바쁜 날은 6일
    assert precision(3, 1) == 0.75
    assert recall(3, 3) == 0.5


def test_never_call():                           # 한 번도 안 부르면 둘 다 0
    assert precision(0, 0) == 0 and recall(0, 13) == 0


def test_cv_proba_majority():                    # 많은 쪽 찍기는 날마다 확률 0
    X = np.zeros((10, 2))
    y = np.array([1.0, 0, 0, 0, 0, 0, 0, 1, 0, 0])
    assert np.all(cv_proba(Majority, X, y) == 0)
