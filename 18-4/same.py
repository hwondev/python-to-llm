from collections import Counter

from compare import compare
from models import answers

if __name__ == "__main__":                       # 똑같은 두 모델(둘 다 80%)을 1,000문제로 1,000번 비교
    c = Counter(compare(answers(0.80, 1_000), answers(0.80, 1_000))[3] for _ in range(1_000))
    for verdict in ("A가 나아요", "아직 몰라요", "B가 나아요"):
        print(f"{verdict}  {c[verdict]:>4}번")
