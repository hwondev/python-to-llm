from compare import compare
from models import answers


def wins(pa, pb, n, reps=1_000):                 # B가 나아요가 나온 횟수
    return sum(compare(answers(pa, n), answers(pb, n))[3] == "B가 나아요" for _ in range(reps))


if __name__ == "__main__":
    print(f"① 80% vs 90% · 100문제 × 1,000번  B가 나아요 {wins(0.80, 0.90, 100)}번")
    need = round(5_000 * (0.03 / 0.01) ** 2)     # 차이가 1/3 → 문제는 3² = 9배
    print(f"② 차이 0.03 → 5,000문제 · 차이 0.01 → {need:,}문제")
    print(f"   80% vs 81% · {need:,}문제 × 200번  B가 나아요 {wins(0.80, 0.81, need, 200)}번")
