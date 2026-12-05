import numpy as np
from value import Value


def fit(xs, ys, lr):                             # 27-2 fit.py를 함수로 묶었어요
    w, b = Value(1.0), Value(0.0)
    seen = {}                                    # 걸음 번호 → (L, w, b)
    for step in range(1, 201):
        L = Value(0.0)
        for x, y in zip(xs, ys):
            d = Value(x) * w + b - Value(y)
            L = L + d * d
        L.backward()
        seen[step] = (L.data, w.data, b.data)    # fit.py가 찍던 때와 같은 값
        w.data -= lr * w.grad
        b.data -= lr * b.grad
    return seen


if __name__ == "__main__":
    for lr in (0.02, 0.05, 0.07):                    # ① 걸음 크기 셋
        s = fit([1.0, 2.0, 3.0], [3.0, 5.0, 8.0], lr)
        print(f"① {lr} → L 2번 {s[2][0]:.3g} · 50번 {s[50][0]:.3g} · 200번 {s[200][0]:.3g}"
              f" · w {s[200][1]:.4g}")

    s = fit([1.0, 2.0, 3.0, 4.0], [3.0, 5.0, 8.0, 9.0], 0.02)   # ② 점 하나 더
    print(f"② 200번 w {s[200][1]:.3f} · b {s[200][2]:.3f}")
    print("② polyfit", np.polyfit([1, 2, 3, 4], [3, 5, 8, 9], 1).round(3))
