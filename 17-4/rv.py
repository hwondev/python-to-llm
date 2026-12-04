from collections import Counter
from fractions import Fraction

die = {x: Fraction(1, 6) for x in range(1, 7)}   # 확률변수 X: 값 → 확률

pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
sums = Counter(a + b for a, b in pairs)
total = {s: Fraction(sums[s], 36) for s in range(2, 13)}   # 두 눈의 합 S


def show(name, dist):                            # 값:확률을 한 줄로
    print(name, "  ".join(f"{x}:{p}" for x, p in dist.items()))


if __name__ == "__main__":
    show("X", die)
    show("S", total)
    print("확률의 합", sum(die.values()), sum(total.values()))
