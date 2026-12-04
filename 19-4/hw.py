import zero
from cross import cross_entropy

fair = [1 / 6] * 6
bent = [0.5, 0.2, 0.1, 0.1, 0.05, 0.05]          # 19-2의 찌그러진 주사위

half = {c: (zero.seen[c] + 0.5) / (len(zero.front) + 0.5 * len(zero.letters)) for c in zero.letters}

if __name__ == "__main__":
    print(f"① 공정한 데이터 · 찌그러진 모델 {cross_entropy(fair, bent):.4f}  거꾸로 {cross_entropy(bent, fair):.4f}")
    print(f"② 0.5씩 더하기  앞 30개 {zero.avg_surprise(half, zero.front):.4f}  뒤 30개 {zero.avg_surprise(half, zero.back):.4f}")
