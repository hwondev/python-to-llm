import numpy as np

from like import likelihood

ps = np.linspace(0, 1, 101)                      # p = 0.00, 0.01, …, 1.00
L = np.array([likelihood(p) for p in ps])
best = round(float(ps[np.argmax(L)]), 2)         # 가능도가 가장 큰 p

if __name__ == "__main__":
    for p, l in zip(ps[::10], L[::10]):
        print(f"{p:.1f} {'█' * round(l / L.max() * 40):<40} {l:.6f}")
    print(f"가장 그럴듯한 p = {best:.2f}  (앞면 7 / 10)")
