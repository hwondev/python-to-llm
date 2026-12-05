from value import Value

x = Value(2.0)
y = x ** 3
y.backward()
print("x ** 3 →", y.data, "· x.grad =", x.grad, " 손으로 3 × 2 × 2 = 12")
x = Value(4.0)
y = 1 / x
y.backward()
print("1 / x  →", y.data, "· x.grad =", x.grad, " 손으로 -1 / 16 = -0.0625")
