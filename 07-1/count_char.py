# 07-1 · 06-3 과제 답 — 이름 목록에서 글자 하나 세기
from bigram import names


def count_char(names, ch):
    """names의 모든 이름에서 글자 ch가 나온 횟수"""
    count = 0
    for name in names:
        for c in name:
            if c == ch:
                count += 1
    return count


if __name__ == "__main__":
    print("서", count_char(names, "서"))
    print("준", count_char(names, "준"))
