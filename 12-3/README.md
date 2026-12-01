# 12-3 · 줄 하나 안 바꿨더니 — 소거를 직접 · 피벗 · 뒤로 대입 · 줄 바꾸기 · n³

「파이썬부터 LLM까지」 12-3편 코드예요. 12단원(선형대수)의 세 번째 편이에요.

```bash
cd 12-3
uv run hw.py               # 12-2 과제 답 — classify(A, b) → 하나 · 없음 · 끝없이
uv run swap.py             # 피벗 0 · 피벗 1e-17 — 줄을 안 바꾸면 · 바꾸면 · np.linalg.solve
uv run count.py            # 소거의 곱셈 수 vs n³/3 · n = 200에서 손 풀이기 vs solve
uv run pytest -q           # test_classify.py 2개 + test_elim.py 3개
```

- `classify.py` — 12-2 과제 답. 두 열이 같은 방향인지(2 × 2 행렬식이 0인지) 보고, 같으면 b도 견줘요. 0만 있는 열이 있는 A는 빼요.
- `elim.py` — 연립방정식 풀이기.
  - `eliminate(A, b)` — 앞으로 소거. 그 열에서 가장 큰 칸을 피벗으로 골라 줄을 바꾸고(부분 피벗팅), 위 삼각 U와 c를 돌려줘요.
  - `back_sub(U, c)` — 뒤로 대입. 맨 아래 줄부터 거꾸로.
  - `solve_by_hand(A, b)` — 둘을 이어 붙인 것.
- `naive.py` — 줄을 바꾸지 않는 소거(비교용).
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
