from value import Value

x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(10.0)
xw = x * w
y = xw + b
d = y - t
L = d * d
L.grad = 1.0                                     # L을 L로 미분하면 1
for v in [L, d, y, xw]:                          # 끝에서 앞으로
    v.back()
names = {"L": L, "d": d, "y": y, "xw": xw, "w": w, "b": b, "x": x, "t": t}
for name, v in names.items():
    print(f"{name:>2}: {v}")
