# 02-3 · 구구단 — for 안에 for
for a in range(2, 10):
    for b in range(1, 10):
        print(f"{a * b:3}", end="")
    print()
