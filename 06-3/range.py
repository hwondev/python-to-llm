# 06-3 · 06-2 과제 답 — 범위까지 확인하는 ask_range
def ask_range(prompt, low, high):
    """low부터 high까지의 정수가 들어올 때까지 다시 물어요."""
    while True:
        text = input(prompt)
        try:
            n = int(text)
        except ValueError:
            print("정수로 넣어 주세요.")
        else:
            if low <= n <= high:
                return n
            print(f"{low}부터 {high}까지 넣어 주세요.")


dice = ask_range("주사위: ", 1, 6)
print("주사위 눈", dice)
