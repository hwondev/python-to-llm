# 06-3 · 버그 2 — 받침 있는 글자 세기 (pdb로 찾기)
from batchim import has_batchim


def count_batchim(text):
    count = 0
    for ch in text:
        if has_batchim(ch):    # 처음엔 한글인지 확인하지 않아서 빈칸 · !도 셌어요
            count += 1
    return count


print(count_batchim("강아지"))
print(count_batchim("강 아지!"))
