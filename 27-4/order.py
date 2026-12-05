from value import Value

x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(10.0)
xw = x * w
y = xw + b
d = y - t
L = d * d
L.grad = 1.0
for v in [L, xw, d, y]:                          # 순서를 섞으면?
    v.back()
print("w.grad =", w.grad, "· b.grad =", b.grad)
