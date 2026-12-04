import numpy as np

from compare import compare
from models import answers


def test_verdicts():                             # 40문제 A만 맞힘 · 10문제 B만 맞힘
    a = np.array([1] * 40 + [0] * 10)
    b = 1 - a
    assert compare(a, b)[3] == "A가 나아요"
    assert compare(b, a)[3] == "B가 나아요"
    assert compare(a, a)[3] == "아직 몰라요"


def test_same_models():                          # 똑같은 두 모델 → 대부분 아직 몰라요
    c = sum(compare(answers(0.8, 1_000), answers(0.8, 1_000))[3] == "아직 몰라요" for _ in range(300))
    assert 0.9 < c / 300 < 0.99
