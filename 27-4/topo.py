from value import Value, topo

x, w = Value(3.0, name="x"), Value(4.0, name="w")
b, t = Value(2.0, name="b"), Value(10.0, name="t")
xw = x * w; xw.name = "xw"
y = xw + b; y.name = "y"
d = y - t; d.name = "d"
L = d * d; L.name = "L"
print("줄:", " → ".join(v.name for v in topo(L)))
print("거꾸로:", " → ".join(v.name for v in reversed(topo(L))))
