from collections import Counter
from fractions import Fraction

from bayes import posterior
from mails import train

labels = ["스팸", "정상"]
prior = {c: Fraction(sum(1 for _, y in train if y == c), len(train)) for c in labels}
counts = {c: Counter(w for t, y in train if y == c for w in t.split()) for c in labels}
vocab = {w for t, _ in train for w in t.split()}           # 한 번이라도 나온 단어


def like(word, c):                               # P(단어 | 정답) — 1을 더해 0을 막아요
    return Fraction(counts[c][word] + 1, sum(counts[c].values()) + len(vocab))


def classify(text):                              # 단어마다 가능도를 곱해 사후 확률로
    L = {c: Fraction(1) for c in labels}
    for w in text.split():
        if w in vocab:                           # 처음 보는 단어는 건너뛰어요
            for c in labels:
                L[c] *= like(w, c)
    return posterior(prior, L)


if __name__ == "__main__":
    print("사전   " + "  ".join(f"{c} {p}" for c, p in prior.items()))
    print("단어 수", {c: sum(counts[c].values()) for c in labels}, "  단어 종류", len(vocab))
    for w in ("무료", "회의"):
        print(f"P({w} | 스팸) = {like(w, '스팸')}   P({w} | 정상) = {like(w, '정상')}")
