# 05-1 · 04단원 과제 답 — 받침 있는 글자 세기
def count_if(text, test):
    """글자마다 test(글자)를 물어서, 참인 글자 수를 돌려줘요."""
    count = 0
    for ch in text:
        if test(ch):
            count += 1
    return count


def has_batchim(ch):
    """받침이 있는 한글 음절이면 True"""
    if not ("가" <= ch <= "힣"):
        return False
    return (ord(ch) - 44032) % 28 != 0


if __name__ == "__main__":    # 06-3 · 직접 실행할 때만 — import할 때는 건너뛰어요
    text = "오늘은 함수를 배워요"
    print("받침 있음", count_if(text, has_batchim))
    print("받침 없음", count_if(text, lambda ch: "가" <= ch <= "힣" and not has_batchim(ch)))
