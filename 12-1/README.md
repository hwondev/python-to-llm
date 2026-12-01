# 12-1 · 하나의 행렬 곱, 네 가지 얼굴 — 행 그림 · 열 그림 · 내적 · 바깥곱 · 12단원 선형대수 시작

「파이썬부터 LLM까지」 12-1편 코드예요. 12단원(선형대수)의 첫 편이에요.

```bash
cd 12-1
uv run hw.py               # 11-5 과제 답 — @ 없이 A @ x ((A * x).sum(axis=1))
uv run faces_time.py       # n = 200 — 네 가지 얼굴과 A @ B를 재고, 넘파이에 몇 번 부탁하는지 세기
uv run pytest -q           # test_colsum.py 2개 + test_faces.py 4개
```

- `colsum.py` — 11-5 과제 답. `A * x`로 열마다 x의 숫자를 곱하고, 줄마다 더하면 `A @ x`와 같아요(열 그림).
- `faces.py` — 같은 행렬 곱을 네 가지로 계산해요.
  - `by_cells` — 칸마다: (A의 줄) · (B의 열) 내적
  - `by_columns` — 열마다: A @ (B의 열)을 나란히
  - `by_rows` — 줄마다: (A의 줄) @ B를 쌓기
  - `by_outers` — (A의 열) × (B의 줄) 바깥곱을 모두 더하기
- `test_faces.py` — 네 방법 모두 `A @ B`와 같은지, 정사각형이 아닌 행렬로 확인해요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
