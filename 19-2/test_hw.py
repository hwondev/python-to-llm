from hw import best, even, loglike, mle


def test_quarter():                              # 5 / 20 = 0.25
    assert best == 0.25


def test_counts_win():
    assert loglike(mle) > loglike(even)
