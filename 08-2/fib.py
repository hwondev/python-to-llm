count = {}                              # n마다 fib(n)이 불린 횟수


def fib(n):
    count[n] = count.get(n, 0) + 1
    if n <= 1:                          # 바닥 조건 — fib(0) = 0 · fib(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    print(fib(20))
    print(count[20], count[10], count[2])
    print(f"모두 {sum(count.values()):,}번")
