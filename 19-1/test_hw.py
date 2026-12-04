from hw import wins


def test_ten_points():                           # 10%p 차이도 100문제면 반쯤만 가려내요
    assert 0.4 < wins(0.80, 0.90, 100, 300) / 300 < 0.6


def test_one_point():                            # 1%p 차이는 45,000문제면 거의 늘 가려내요
    assert wins(0.80, 0.81, 45_000, 100) >= 85
