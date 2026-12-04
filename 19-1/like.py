flips = "앞앞뒤앞앞앞뒤앞뒤앞"                    # 동전 10번 — 앞면 7 · 뒷면 3


def likelihood(p):                               # 앞면 확률이 p라면, 이 결과가 나올 확률
    out = 1.0
    for f in flips:
        out *= p if f == "앞" else 1 - p
    return out


if __name__ == "__main__":
    for p in (0.3, 0.5, 0.7, 0.9):
        print(f"p = {p}  가능도 {likelihood(p):.6f}")
