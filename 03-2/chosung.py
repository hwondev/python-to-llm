# 03-2 · 03-1 과제 답 — 초성 퀴즈
CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"

word = input("문장을 넣어 주세요: ")
result = ""
for ch in word:
    n = ord(ch) - ord("가")
    if 0 <= n < 11172:
        result = result + CHO[n // 588]
    else:
        result = result + ch
print(result)
