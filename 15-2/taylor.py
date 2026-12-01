import math


def taylor_exp(x, n):                            # 1 + x + x²/2! + x³/3! + … (항 n개)
    return sum(x**k / math.factorial(k) for k in range(n))


for n in range(1, 9):
    approx = taylor_exp(1.0, n)
    print(f"항 {n}개   {approx:.6f}   차이 {math.e - approx:.6f}")
