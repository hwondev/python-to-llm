import timeit
from square import square

prev = None
for n in [25, 50, 100, 200]:
    M = square(n)
    t = min(timeit.repeat(lambda: M @ M, number=1, repeat=3))
    ratio = f"{t / prev:.1f}배" if prev else ""
    print(f"n = {n:>3}   {t:.4f}초   {ratio}")
    prev = t
