import math

from diff import central, forward


def digits(err):                                 # 맞는 자릿수 ≈ −log10(오차)
    return round(-math.log10(err))


x = 1.0
true = math.cos(x)
for k in range(1, 16):
    h = 10.0**-k
    f = digits(abs(forward(math.sin, x, h) - true))
    c = digits(abs(central(math.sin, x, h) - true))
    print(f"1e-{k:02d}  forward {'#' * f:11}  central {'#' * c}")
