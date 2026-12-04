from gd import descend


def steep(k):                                    # k(x − 3)² 의 기울기 · 굽은 정도(2계 도함수)는 2k
    return lambda x: 2 * k * (x - 3)


if __name__ == "__main__":
    for k in (1, 5):
        limit = 2 / (2 * k)                      # 학습률 × 굽은 정도가 2보다 작아야 해요
        path = descend(steep(k), 0.0, 0.3, 10)
        print(f"k = {k}  굽은 정도 {2 * k:>2}  한계 {limit:.1f}  학습률 0.3 → x = {path[10]:.4f}")
