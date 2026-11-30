# 06-2 · 정수를 받을 때까지 다시 묻기 — try · except
def ask_int(prompt):
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("정수로 넣어 주세요.")


age = ask_int("나이: ")
print("내년에는", age + 1, "살")
