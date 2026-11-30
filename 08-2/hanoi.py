def hanoi(n, start, goal, spare):
    if n == 0:                                  # 옮길 원반이 없으면 끝
        return 0
    a = hanoi(n - 1, start, spare, goal)        # ① 위의 n-1개를 빈 기둥으로
    print(f"{n}번 원반: {start} → {goal}")       # ② 가장 큰 원반을 목표로
    b = hanoi(n - 1, spare, goal, start)        # ③ n-1개를 그 위로
    return a + 1 + b


if __name__ == "__main__":
    print("옮긴 횟수:", hanoi(3, "A", "C", "B"))
