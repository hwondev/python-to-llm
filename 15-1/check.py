import math

from diff import forward

tests = [
    ("x²", lambda x: x**2, lambda x: 2 * x),
    ("x³", lambda x: x**3, lambda x: 3 * x**2),
    ("sin", math.sin, math.cos),
    ("exp", math.exp, math.exp),
]
for name, f, df in tests:
    got, true = forward(f, 1.0), df(1.0)
    print(f"{name:<4} 재 본 값 {got:.6f}   공식 {true:.6f}   차이 {abs(got - true):.1e}")
