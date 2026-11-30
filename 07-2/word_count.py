# 07-2 · 07-1 과제 답 — 낱말마다 몇 번 나오는지 세기
def word_count(text):
    """text를 낱말로 나눠, 낱말마다 나온 횟수를 딕셔너리로"""
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts

if __name__ == "__main__":
    print(word_count("나는 오늘 파이썬을 배운다 나는 내일도 파이썬을 배운다"))
