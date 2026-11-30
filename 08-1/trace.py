def fact(n, depth=0):
    pad = "    " * depth               # 깊이만큼 들여쓰기
    print(f"{pad}fact({n}) 시작")
    if n == 1:
        result = 1
    else:
        result = n * fact(n - 1, depth + 1)
    print(f"{pad}fact({n}) = {result}")
    return result


fact(4)
