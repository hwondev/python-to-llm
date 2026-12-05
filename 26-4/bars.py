from stay import x

for lo in range(0, 65, 5):                       # 5분 칸마다 손님 수
    n = int(((x >= lo) & (x < lo + 5)).sum())
    print(f"{lo:2d} ~ {lo + 4:2d}분 | " + "#" * n)
print(f"손님 {len(x)}명 · 가장 짧게 {x.min():.0f}분 · 가장 길게 {x.max():.0f}분")
