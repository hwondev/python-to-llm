import math

from diff import central, forward

x = 1.0
true = math.cos(x)                               # sin의 진짜 기울기
print("h        forward   central")
for k in range(1, 16):
    h = 10.0**-k
    ef = abs(forward(math.sin, x, h) - true)
    ec = abs(central(math.sin, x, h) - true)
    print(f"1e-{k:02d}    {ef:.0e}     {ec:.0e}")
