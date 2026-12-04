import math

from rv import die
from spread import means, sigma
from var import Var
from why import mean2


def test_var_of_mean():                          # 두 번 평균의 분산 = 한 번 분산 ÷ 2
    assert Var(mean2) == Var(die) / 2


def test_spread_shrinks():                       # 100번 평균의 흔들림 ≈ σ/10
    s = means(100).std()
    assert math.isclose(s, sigma / 10, rel_tol=0.1)
