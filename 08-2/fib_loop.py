def fib_loop(n):
    a, b = 0, 1                         # fib(0) · fib(1)
    for _ in range(n):
        a, b = b, a + b                 # 한 칸씩 앞으로
    return a


if __name__ == "__main__":
    print(fib_loop(20))
    print(fib_loop(100))
    print(len(str(fib_loop(1500))))
