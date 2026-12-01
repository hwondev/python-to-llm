from diff import forward


def f(x):
    return x**3


for h in (0.1, 0.01, 0.001):
    got = forward(f, 2.0, h)                     # 참값은 3 × 2² = 12
    print(f"h = {h:<6}  기울기 {got:.6f}   차이 {got - 12:.6f}")
