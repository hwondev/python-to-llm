import time


def work():                                      # 백만 번 곱하고 더하기
    total = 0
    for i in range(1_000_000):
        total += i * i
    return total


if __name__ == "__main__":
    for k in range(5):                           # 같은 일을 다섯 번 재 봐요
        start = time.perf_counter()
        work()
        print(f"{time.perf_counter() - start:.4f}초")
