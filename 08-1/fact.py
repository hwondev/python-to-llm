def fact(n):
    if n == 1:                  # 바닥 조건
        return 1
    return n * fact(n - 1)      # 한 단계 작은 문제


def fact_loop(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result


if __name__ == "__main__":
    print(fact(5))
    print(fact(10))
    print(fact_loop(10))
