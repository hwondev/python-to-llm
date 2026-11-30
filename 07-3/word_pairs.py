# 07-3 · 07-2 과제 답 — 이어지는 낱말 짝 세기
def word_pairs(text):
    """text에서 바로 이어지는 낱말 짝마다 나온 횟수"""
    words = text.split()
    counts = {}
    for a, b in zip(words, words[1:]):
        counts[(a, b)] = counts.get((a, b), 0) + 1
    return counts

if __name__ == "__main__":
    pairs = word_pairs("나는 오늘 파이썬을 배운다 나는 내일도 파이썬을 배운다")
    print(pairs[("파이썬을", "배운다")], f"짝 {len(pairs)}종류")
    print(pairs)
