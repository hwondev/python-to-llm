import math
from value import Value


def central(g, x, h=1e-5):                       # 27-1의 중심 차분
    return (g(x + h) - g(x - h)) / (2 * h)


x1, x2 = Value(1.5), Value(2.0)                  # ① x2를 0에서 2로
w1, w2 = Value(0.8), Value(-1.2)
b = Value(-0.4)
o = (x1 * w1 + x2 * w2 + b).tanh()
o.backward()
print(f"① o = {o.data:.4f} · 1 - o² = {1 - o.data ** 2:.4f}")
for name, v in [("w1", w1), ("w2", w2), ("b", b), ("x1", x1), ("x2", x2)]:
    print(f"   {name:>2}.grad = {v.grad:7.4f}")

a = Value(1.0)                                   # ② value.py에 더한 exp
y = a.exp()
y.backward()
print(f"② exp(1) = {y.data:.6f} · 역전파 {a.grad:.6f} · 수치 {central(math.exp, 1.0):.6f}")
