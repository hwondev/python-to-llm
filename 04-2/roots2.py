# 04-2 · 기본값 · 키워드 인자 — 자주 쓰는 값은 미리 정해 두기
def bisect_root(x, power=2, epsilon=1e-12):
    """x의 power제곱근을 이분법으로 찾아요. power를 안 주면 제곱근."""
    low = 0.0
    high = max(1.0, x)
    for count in range(1, 101):
        guess = (low + high) / 2
        if abs(guess ** power - x) < epsilon:
            return guess
        if guess ** power < x:
            low = guess
        else:
            high = guess
    return guess


print(bisect_root(2))                # power · epsilon은 기본값
print(bisect_root(27, 3))            # power만 바꾸기
print(bisect_root(2, epsilon=0.01))  # 이름을 붙여 epsilon만 바꾸기
print(bisect_root(power=3, x=10))    # 이름을 붙이면 순서는 자유
