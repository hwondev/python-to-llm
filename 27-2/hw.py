from value import Value

x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(12.0)   # ① 정답 12
xw = x * w
y = xw + b
d = y - t
L = d * d
L.grad = 1.0
for v in [L, d, y, xw]:
    v.back()
print("① d =", d.data, "· w.grad =", w.grad, "· b.grad =", b.grad, "· x.grad =", x.grad)

a, b = Value(2.0), Value(5.0)                    # ② (a + b) * a
s = a + b
f = s * a
f.grad = 1.0
f.back()                                         # 끝 f 먼저
s.back()                                         # 그다음 s
print("② f =", f.data, "· a.grad =", a.grad, "· b.grad =", b.grad)
