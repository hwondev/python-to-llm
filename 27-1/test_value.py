from value import Value


def test_forward():                              # 값 계산은 보통 숫자와 같아요
    a, b = Value(2.0), Value(-3.0)
    assert (a * b + a - b).data == -1.0


def test_mul_back():                             # 곱하기는 상대 값을 곱해서 넘겨요
    a, b = Value(2.0), Value(-3.0)
    c = a * b
    c.grad = 1.0
    c.back()
    assert (a.grad, b.grad) == (-3.0, 2.0)


def test_used_twice():                           # d * d → grad가 두 번 쌓여 2d
    d = Value(4.0)
    L = d * d
    L.grad = 1.0
    L.back()
    assert d.grad == 8.0


def test_chain_matches_numbers():                # 거꾸로 전한 grad = 수치 미분 24 · 8 · 32
    x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(10.0)
    xw = x * w
    y = xw + b
    d = y - t
    L = d * d
    L.grad = 1.0
    for v in [L, d, y, xw]:
        v.back()
    assert (w.grad, b.grad, x.grad) == (24.0, 8.0, 32.0)
