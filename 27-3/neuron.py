from value import Value

x1, x2 = Value(1.5), Value(0.0)                  # 입력 두 개
w1, w2 = Value(0.8), Value(-1.2)                 # 무게 두 개
b = Value(-0.4)                                  # 편향
o = (x1 * w1 + x2 * w2 + b).tanh()               # 뉴런 하나
o.backward()
print(f"o = {o.data:.4f}")
for name, v in [("w1", w1), ("w2", w2), ("b", b), ("x1", x1), ("x2", x2)]:
    print(f"{name:>2}.grad = {v.grad:7.4f}")
