from pm import steps_needed, with_eigs

for b in (1, 2, 2.7, 2.97):                      # 큰 고유값은 3 · 둘째를 3에 가깝게
    k = steps_needed(with_eigs(3, b))
    print(f"고유값 3, {b:<4}   비율 {b / 3:.2f}   {k:>5}번")
