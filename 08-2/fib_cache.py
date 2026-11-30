from functools import cache


@cache                                  # 답을 기억하는 일을 맡기기
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    print(fib(100))
    print(fib.cache_info())
