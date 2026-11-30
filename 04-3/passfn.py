# 04-3 · 함수를 인자로 넘기기 — 세는 틀은 하나, 묻는 함수만 바꿔요
def count_if(text, test):
    """글자마다 test(글자)를 물어서, 참인 글자 수를 돌려줘요."""
    count = 0
    for ch in text:
        if test(ch):
            count += 1
    return count


def is_hangul(ch):
    """한글 음절(가~힣)이면 True"""
    return "가" <= ch <= "힣"


def is_space(ch):
    """빈칸이면 True"""
    return ch.isspace()


text = "파이썬 3.12로 글자 세기 2026"
print("한글", count_if(text, is_hangul))
print("숫자", count_if(text, str.isdigit))
print("빈칸", count_if(text, is_space))
print("빈칸 빼고", count_if(text, lambda ch: not ch.isspace()))
