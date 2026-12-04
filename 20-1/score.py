import math
from collections import Counter

from bigram import at, chars, model, pairs
from names import names


def avg_surprise(table, data):                   # 다음 글자 하나당 평균 놀람
    total, steps = 0.0, 0
    for name in data:
        for a, b in pairs(name):
            p = table[at[a]][at[b]]
            if p == 0:
                return math.inf
            total += math.log(1 / p)
            steps += 1
    return total / steps


def perplexity(s):                               # 평균 놀람 → 몇 갈래만큼 헷갈리나
    return math.exp(s)


if __name__ == "__main__":
    n = len(chars)
    even = [[1 / n] * n for _ in range(n)]
    seen = Counter(b for name in names for a, b in pairs(name))      # 앞 글자를 안 보는 모델: 글자가 나오는 비율만
    single = [[seen[ch] / sum(seen.values()) for ch in chars]] * n
    for label, table in (("고르게", even), ("한 글자", single), ("바이그램", model(names))):
        s = avg_surprise(table, names)
        print(f"{label:<5} 평균 놀람 {s:.4f}  퍼플렉서티 {perplexity(s):.2f}")
