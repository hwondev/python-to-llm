from value import Value


def f(a, b):                                     # 여러 계산을 섞은 식 하나
    return (a * b + a ** 2 / b - 1).tanh()


def central(g, x, h=1e-5):                       # 27-1의 중심 차분
    return (g(x + h) - g(x - h)) / (2 * h)


a, b = Value(0.5), Value(2.0)
out = f(a, b)
out.backward()
na = central(lambda x: f(Value(x), Value(2.0)).data, 0.5)
nb = central(lambda x: f(Value(0.5), Value(x)).data, 2.0)
print(f"f = {out.data:.6f}")
print(f"a.grad  역전파 {a.grad:.6f} · 수치 {na:.6f} · 차이 {abs(a.grad - na):.0e}")
print(f"b.grad  역전파 {b.grad:.6f} · 수치 {nb:.6f} · 차이 {abs(b.grad - nb):.0e}")
