# 04-3 · 04-2 과제 답 — 글자 범위를 받아서 세기
def count_between(text, lo="가", hi="힣"):
    """lo 이상 hi 이하인 글자 수 (기본값은 한글 음절 가~힣)"""
    count = 0
    for ch in text:
        if lo <= ch <= hi:
            count += 1
    return count


text = input("글을 넣어 주세요: ")
print("한글", count_between(text))
print("숫자", count_between(text, "0", "9"))
print("숫자", count_between(text, hi="9", lo="0"))
