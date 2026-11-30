def reverse(s):
    if s == "":                         # 바닥 조건 — 빈 문자열
        return ""
    return reverse(s[1:]) + s[0]        # 나머지를 뒤집고 + 첫 글자


if __name__ == "__main__":
    print(reverse("고양이"))
    print(reverse("파이썬부터 LLM까지"))
