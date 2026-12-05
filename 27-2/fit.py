from value import Value

xs, ys = [1.0, 2.0, 3.0], [3.0, 5.0, 8.0]       # 점 세 개
w, b = Value(1.0), Value(0.0)
for step in range(1, 201):
    L = Value(0.0)
    for x, y in zip(xs, ys):
        d = Value(x) * w + b - Value(y)
        L = L + d * d                            # 제곱 오차를 모두 더해요
    L.backward()
    if step in (1, 2, 50, 100, 200):
        print(f"{step:>3}번 · L {L.data:7.3f} · w {w.data:.3f} · b {b.data:.3f}"
              f" · w.grad {w.grad:7.3f}")
    w.data -= 0.02 * w.grad                      # 20단원 경사 하강 한 걸음
    b.data -= 0.02 * b.grad
