import math


def taylor_sin(x, n):                            # 15-2 과제 답 — 사인의 테일러 급수, 항 n개
    return sum((-1)**k * x**(2 * k + 1) / math.factorial(2 * k + 1) for k in range(n))


if __name__ == "__main__":
    for n in range(5, 10):
        err = abs(taylor_sin(3.0, n) - math.sin(3.0))
        print(f"x = 3   항 {n}개   차이 {err:.1e}")
    print(f"x = 0.5   항 3개   차이 {abs(taylor_sin(0.5, 3) - math.sin(0.5)):.1e}")
