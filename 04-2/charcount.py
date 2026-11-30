# 04-2 · 글자 세기 함수 셋 — 셋 다 count라는 이름을 써도 서로 부딪히지 않아요
def count_hangul(text):
    """한글 음절(가~힣) 수"""
    count = 0
    for ch in text:
        if "가" <= ch <= "힣":
            count += 1
    return count


def count_digit(text):
    """숫자 글자 수"""
    count = 0
    for ch in text:
        if ch.isdigit():
            count += 1
    return count


def count_space(text):
    """띄어쓰기 같은 빈칸 수"""
    count = 0
    for ch in text:
        if ch.isspace():
            count += 1
    return count


text = input("글을 넣어 주세요: ")
print("전체", len(text), "· 한글", count_hangul(text), "· 숫자", count_digit(text), "· 빈칸", count_space(text))
