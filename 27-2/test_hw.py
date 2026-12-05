from value import Value


def test_target_12():                            # 정답 12 → d 2 → grad가 절반
    x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(12.0)
    xw = x * w
    y = xw + b
    d = y - t
    L = d * d
    L.grad = 1.0
    for v in [L, d, y, xw]:
        v.back()
    assert (w.grad, b.grad, x.grad) == (12.0, 4.0, 16.0)


def test_sum_times_a():                          # (a + b) * a → a.grad 9 · b.grad 2
    a, b = Value(2.0), Value(5.0)
    s = a + b
    f = s * a
    f.grad = 1.0
    f.back()
    s.back()
    assert (a.grad, b.grad) == (9.0, 2.0)
