import timeit
from vector import Vector
from square import square

prev = None
for n in [200, 400, 800, 1600]:
    M = square(n)
    v = Vector(range(n))                             # 0, 1, 2, … n-1
    t = min(timeit.repeat(lambda: M @ v, number=1, repeat=3))
    ratio = f"{t / prev:.1f}배" if prev else ""
    print(f"n = {n:>4}   {t:.4f}초   {ratio}")
    prev = t
