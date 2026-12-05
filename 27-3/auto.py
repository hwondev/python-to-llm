from value import Value

x, w, b, t = Value(3.0), Value(4.0), Value(2.0), Value(10.0)
d = x * w + b - t
L = d * d
L.backward()                                     # 버튼 하나
print("L =", L.data, "· w.grad =", w.grad, "· b.grad =", b.grad, "· x.grad =", x.grad)
L.backward()                                     # 한 번 더 눌러도
print("다시 →", "w.grad =", w.grad, "· b.grad =", b.grad, "· x.grad =", x.grad)
