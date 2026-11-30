memo = {}                               # n → fib(n), 이미 구한 답


def fib(n):
    if n in memo:                       # 구한 적 있으면 바로 꺼내기
        return memo[n]
    if n <= 1:
        result = n
    else:
        result = fib(n - 1) + fib(n - 2)
    memo[n] = result                    # 답을 기억해 두기
    return result


if __name__ == "__main__":
    print(fib(20))
    print(fib(100))
    print(f"{len(memo)}개 기억")
