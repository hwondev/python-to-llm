from compare import rmse
from evaluate import accuracy, cross_val
from hw import Mean, at_half
from models import Line, Logistic, Pipe, Scaler
from report import load
from xy import make_xy

X, cups = make_xy(load()[0], "americano")
busy = (cups >= 45).astype(float)


def test_mean_is_worst():                        # 평균만 답하면 직선보다 훨씬 커요
    mean = cross_val(Mean, X, cups, rmse).mean()
    line = cross_val(Line, X, cups, rmse).mean()
    assert round(mean, 2) == 9.35 and mean > 3 * line


def test_line_pipe_close_to_logistic():          # 직선 파이프 90% · 로지스틱 92% · 찍기 62%
    line = cross_val(lambda: Pipe(Scaler(), Line()), X, busy, at_half).mean()
    logit = cross_val(lambda: Pipe(Scaler(), Logistic()), X, busy, accuracy).mean()
    assert round(line, 2) == 0.90 and line < logit
