import timeit
import numpy as np

rng = np.random.default_rng(0)
W = rng.standard_normal((64, 128))               # 입력 128개 → 출력 64개
b = rng.standard_normal(64)
X = rng.standard_normal((10_000, 128))           # 입력 만 개를 한 배열에


def loop():                                      # 09-4처럼 입력을 하나씩
    return np.array([W @ x + b for x in X])


def batch():                                     # 한꺼번에 — b는 브로드캐스팅
    return X @ W.T + b


print(np.allclose(loop(), batch()))              # 두 답이 같은지 먼저
t1 = min(timeit.repeat(loop, number=1, repeat=5))
t2 = min(timeit.repeat(batch, number=1, repeat=5))
print(f"하나씩    {t1 * 1000:8.2f}밀리초")
print(f"한꺼번에  {t2 * 1000:8.2f}밀리초   {t1 / t2:,.0f}배")
