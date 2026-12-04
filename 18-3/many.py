from ci import ci
from dice import roll


def line(lo, hi, left=2.5, right=4.5, width=40):  # 구간을 글자 한 줄로 그려요
    pos = lambda v: min(max(round((v - left) / (right - left) * width), 0), width)
    row = [" "] * (width + 1)
    for i in range(pos(lo), pos(hi) + 1):
        row[i] = "─"
    row[pos(3.5)] = "┼" if lo <= 3.5 <= hi else "│"   # 진짜 평균 3.5 자리
    return "".join(row)


if __name__ == "__main__":
    hit = 0
    for i in range(1, 101):                      # 실험 100번 — 매번 주사위 30번
        lo, hi = ci(roll(30))
        ok = lo <= 3.5 <= hi
        hit += ok
        if i <= 10 or not ok:                    # 앞의 10번과 놓친 실험만 그려요
            print(f"{i:>3} {line(lo, hi)} {'✓' if ok else '✗'}")
    print(f"100번 중 {hit}번 3.5를 잡았어요")
