def countdown(n):           # 바닥 조건을 빼먹었어요
    print(n)
    countdown(n - 1)


countdown(3)
