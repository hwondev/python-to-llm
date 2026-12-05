from value import Value


def central(g, x, h=1e-5):                       # 27-1의 중심 차분
    return (g(x + h) - g(x - h)) / (2 * h)


def same(f, x):                                  # 역전파 grad와 수치 미분이 같나요?
    v = Value(x)
    f(v).backward()
    return abs(v.grad - central(lambda t: f(Value(t)).data, x)) < 1e-6


def test_mix_numbers():                          # 숫자가 앞에 와도 · 숫자로 나눠도
    assert same(lambda a: 2 * a + 1, 3.0)
    assert same(lambda a: 10 - a / 2, 3.0)


def test_pow_div():                              # 거듭제곱 · 나누기
    assert same(lambda x: x ** 3, 2.0)
    assert same(lambda x: 1 / x, 4.0)


def test_tanh():                                 # tanh
    assert same(lambda x: x.tanh(), 0.7)


def test_sum():                                  # sum은 0 + a부터 → __radd__
    a = Value(3.0)
    s = sum([a, a, a])
    s.backward()
    assert (s.data, a.grad) == (9.0, 3.0)
