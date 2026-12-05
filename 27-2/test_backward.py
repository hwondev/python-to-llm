from value import Value, topo


def chain():
    x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(10.0)
    d = x * w + b - t
    return x, w, b, d * d


def test_parents_first():                        # 줄에서 부모는 언제나 자식보다 앞
    order = topo(chain()[3])
    for i, v in enumerate(order):
        assert all(order.index(p) < i for p in v.prev)


def test_each_once():                            # 두 번 쓰인 값도 줄에는 한 번만
    a = Value(3.0)
    y = a * a + a
    assert len(topo(y)) == 3


def test_same_as_by_hand():                      # 27-1 손으로 순서 = 24 · 8 · 32
    x, w, b, L = chain()
    L.backward()
    assert (w.grad, b.grad, x.grad) == (24.0, 8.0, 32.0)


def test_twice_same():                           # 두 번 눌러도 쌓이지 않아요
    x, w, b, L = chain()
    L.backward()
    L.backward()
    assert w.grad == 24.0
