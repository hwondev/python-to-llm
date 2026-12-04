import numpy as np

from compare import rmse
from cv import cv_rmse
from evaluate import accuracy, cross_val
from linreg import fit
from logit import fit_logit
from models import Line, Logistic, Majority, Pipe, Scaler
from report import load
from scale import standardize
from xy import make_xy

X, cups = make_xy(load()[0], "americano")
busy = (cups >= 45).astype(float)


def test_line_same_as_lstsq():                   # 클래스로 감싸도 22-1의 답 그대로
    assert np.allclose(Line().fit(X, cups).coef, fit(X, cups))


def test_pipe_same_as_22_4():                    # 표준화 → 로지스틱도 22-4의 답 그대로
    p = Pipe(Scaler(), Logistic()).fit(X, busy)
    assert np.allclose(p.model.coef, fit_logit(standardize(X)[0], busy))


def test_cross_val_same_as_cv_rmse():            # 22-3의 교차 검증과 같은 숫자
    assert np.allclose(cross_val(Line, X, cups, rmse), cv_rmse(X, cups))


def test_logistic_beats_majority():              # 많은 쪽 찍기보다 잘 맞혀요
    make = lambda: Pipe(Scaler(), Logistic())
    smart = cross_val(make, X, busy, accuracy).mean()
    guess = cross_val(Majority, X, busy, accuracy).mean()
    assert smart > guess
