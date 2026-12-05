from value import Value

xs, ys = [1.0, 2.0, 3.0], [3.0, 5.0, 8.0]
w, b = Value(1.0), Value(0.0)
for step in range(1, 201):
    L = sum((w * x + b - y) ** 2 for x, y in zip(xs, ys))   # 숫자와 바로 섞어요
    L.backward()
    if step in (1, 200):
        print(f"{step:>3}번 · L {L.data:7.3f} · w {w.data:.3f} · b {b.data:.3f}")
    w.data -= 0.02 * w.grad
    b.data -= 0.02 * b.grad
