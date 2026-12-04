import numpy as np

flips = np.array([1] * 7_000 + [0] * 3_000)      # 동전 10,000번 — 앞면 7,000 · 뒷면 3,000
probs = np.where(flips == 1, 0.7, 0.3)           # 던질 때마다 그 결과가 나올 확률

if __name__ == "__main__":
    print(f"곱하기      {np.prod(probs)}")
    print(f"로그 더하기 {np.sum(np.log(probs)):.1f}")
