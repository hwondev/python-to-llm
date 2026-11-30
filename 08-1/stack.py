def fact(n):
    if n == 1:
        return 1 / 0            # 일부러 에러 — 가장 깊은 곳에서
    return n * fact(n - 1)


fact(4)
