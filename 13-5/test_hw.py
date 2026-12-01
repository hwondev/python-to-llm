from hw import scores, t, y


def test_best_degree_is_2():
    rows = scores(t, y, range(1, 8))
    best = min(rows, key=lambda r: r[2])         # 잰 쪽 제곱의 합이 가장 작은 차수
    assert best[0] == 2
