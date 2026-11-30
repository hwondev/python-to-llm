def countdown(n):
    if n == 0:              # 바닥 조건 — 여기서 멈춰요
        print("발사!")
        return
    print(n)
    countdown(n - 1)        # 자기 자신을, 더 작은 수로


countdown(3)
