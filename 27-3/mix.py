from value import Value

a = Value(3.0)
y = 2 * a + 1                                    # 숫자가 앞에 와도 돼요
y.backward()
print("2 * a + 1      =", y.data, "· a.grad =", a.grad)
z = 10 - a / 2
z.backward()
print("10 - a / 2     =", z.data, "· a.grad =", a.grad)
s = sum([a, a, a])                               # sum은 0 + a부터 시작해요
s.backward()
print("sum([a, a, a]) =", s.data, "· a.grad =", a.grad)
