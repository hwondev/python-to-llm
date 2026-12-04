import numpy as np

from linreg import add_ones, fit
from logit import fit_logit, grad, log_loss, proba, sigmoid
from report import load
from scale import standardize, unscale
from xy import make_xy

X, cups = make_xy(load()[0], "americano")
y = (cups >= 45).astype(float)
Z, mu, sd = standardize(X)


def test_sigmoid_middle_and_mirror():            # 0이면 절반, 부호를 바꾸면 1에서 뺀 값
    z = np.array([-3.0, -1.0, 2.0])
    assert sigmoid(0) == 0.5
    assert np.allclose(sigmoid(-z), 1 - sigmoid(z))


def test_grad_matches_central_difference():      # 15-2의 중심 차분으로 기울기 확인
    A, c, h = add_ones(Z), np.array([0.3, -0.2, 0.1]), 1e-6
    loss = lambda c: log_loss(sigmoid(A @ c), y)
    num = [(loss(c + h * e) - loss(c - h * e)) / (2 * h) for e in np.eye(3)]
    assert np.allclose(grad(c, A, y), num, atol=1e-6)


def test_loss_goes_down():                       # 0걸음은 log 2, 걸을수록 작아져요
    losses = [log_loss(proba(fit_logit(Z, y, 0.5, s), Z), y) for s in (0, 100, 1000)]
    assert np.isclose(losses[0], np.log(2))
    assert losses[0] > losses[1] > losses[2]


def test_boundary_close_to_line():               # 평일 50% 경계가 직선의 45잔 기온과 1도 안쪽
    w_temp, _, b = unscale(fit_logit(Z, y), mu, sd)
    lw_temp, _, lb = fit(X, cups)
    assert abs(-b / w_temp - (45 - lb) / lw_temp) < 1
