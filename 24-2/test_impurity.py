import numpy as np

from impurity import entropy, gain
from question import best_cut


def test_entropy_ends():                         # 한쪽뿐이면 0 · 반반이면 1
    assert entropy(np.array([1.0, 1, 1])) == 0.0
    assert entropy(np.array([1.0, 0, 1, 0])) == 1.0


def test_perfect_question():                     # 완벽히 가르면 섞임이 모두 사라져요
    y = np.array([1.0, 1, 0, 0])
    assert gain(y, y == 1) == 1.0


def test_best_cut_middle():                      # 이웃한 두 값의 한가운데에서 잘라요
    c, g = best_cut(np.array([10.0, 20, 30, 40]), np.array([0.0, 0, 1, 1]))
    assert c == 25.0 and g == 1.0
