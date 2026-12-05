from hw import fit

XS, YS = [1.0, 2.0, 3.0], [3.0, 5.0, 8.0]


def test_step_size():                            # 0.05 → w 2.5 · 0.07 → 손실이 터져요
    assert round(fit(XS, YS, 0.05)[200][1], 3) == 2.5
    assert fit(XS, YS, 0.07)[200][0] > 1e40


def test_four_points():                          # (4, 9) 더하기 → polyfit 2.1 · 1.0 근처
    L, w, b = fit(XS + [4.0], YS + [9.0], 0.02)[200]
    assert abs(w - 2.1) < 0.01 and abs(b - 1.0) < 0.01
