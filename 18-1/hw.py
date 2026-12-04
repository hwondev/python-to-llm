import math
from collections import Counter
from fractions import Fraction

from bayes import posterior
from mails import test, train


def fit(train):                                  # naive.py를 함수로 — 학습 메일 → 분류기
    labels = ["스팸", "정상"]
    prior = {c: Fraction(sum(1 for _, y in train if y == c), len(train)) for c in labels}
    counts = {c: Counter(w for t, y in train if y == c for w in t.split()) for c in labels}
    vocab = {w for t, _ in train for w in t.split()}
    total = {c: sum(counts[c].values()) + len(vocab) for c in labels}

    def classify(text):                          # 곱하기 → 사후 확률
        L = {c: Fraction(1) for c in labels}
        for w in text.split():
            if w in vocab:
                for c in labels:
                    L[c] *= Fraction(counts[c][w] + 1, total[c])
        return posterior(prior, L)

    def log_pick(text):                          # 곱하는 대신 로그를 더해 큰 쪽을 골라요
        s = {c: math.log(prior[c]) for c in labels}
        for w in text.split():
            if w in vocab:
                for c in labels:
                    s[c] += math.log((counts[c][w] + 1) / total[c])
        return max(s, key=s.get)

    return classify, log_pick


if __name__ == "__main__":
    classify, _ = fit(train + [("무료 주차 안내", "정상")])
    p = classify("당첨 안내")["스팸"]
    print(f"① 무료 주차 안내를 더하면  당첨 안내 P(스팸) = {p} = {float(p):.4f} → {'스팸' if p > 0.5 else '정상'}")
    classify, log_pick = fit(train)
    same = 0
    for text, _ in test:
        a = "스팸" if classify(text)["스팸"] > 0.5 else "정상"
        b = log_pick(text)
        same += a == b
        print(f"③ 곱하기 {a}  로그 {b}  {text}")
    print(f"   같은 답 {same}/{len(test)}")
