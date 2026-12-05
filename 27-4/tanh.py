from value import Value

for x in [-3.0, -1.0, 0.0, 1.0, 3.0]:
    v = Value(x)
    t = v.tanh()
    t.backward()
    print(f"x {x:4.1f} → tanh {t.data:7.4f} · grad {v.grad:.4f}")
