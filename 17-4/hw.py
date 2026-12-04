from fractions import Fraction
from itertools import product

from dice import rng
from expect import E
from var import Var

heads = {}                                       # 동전 세 개 → 앞면 개수의 분포
for c in product([0, 1], repeat=3):              # 0 = 뒷면 · 1 = 앞면 · 8가지
    heads[sum(c)] = heads.get(sum(c), 0) + Fraction(1, 8)


def gain_E(prize):                               # 1,000원 내는 게임의 기댓값
    return sum(Fraction(1, 6) * (prize.get(x, 0) - 1000) for x in range(1, 7))


if __name__ == "__main__":
    print("분포  " + "  ".join(f"{k}:{p}" for k, p in sorted(heads.items())))
    print("E =", E(heads), "  Var =", Var(heads))
    h = rng.integers(0, 2, size=(100_000, 3)).sum(axis=1)   # 십만 번 · 세 개씩
    print(f"던져서  평균 {h.mean():.4f}  분산 {h.var():.4f}")
    print("5 → 0원 · 6 → 6,000원  기댓값", gain_E({6: 6000}))
