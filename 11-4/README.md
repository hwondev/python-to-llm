# 11-4 · 네 칸은 되고 세 칸은 안 돼요 — NumPy 브로드캐스팅 · 규칙 · None · keepdims · 배치 Linear

「파이썬부터 LLM까지」 11-4편 코드예요. 11단원(NumPy 배열)의 네 번째 편이에요.

```bash
cd 11-4
uv run hw.py               # 11-3 과제 답 — flip(뷰 · strides (3, -1)) · crop(복사)
uv run batch_time.py       # Linear 128 → 64 · 입력 만 개 — 하나씩 vs 한꺼번에(X @ W.T + b)
uv run pytest -q           # test_flip.py 2개 + test_broadcast.py 4개
```

- `flip.py` — 11-3 과제 답 (`img[:, ::-1]`은 뷰, `crop`은 자른 뒤 `copy()`)
- `batch_time.py` — 09-4의 `W @ x + b`를 입력마다 부르는 것과, 입력을 한 배열에 담아 `X @ W.T + b` 한 번으로 계산하는 것 (b는 브로드캐스팅으로 줄마다 더해져요)
- `test_broadcast.py` — 한 줄은 줄마다 더해져요 · `(3, 4)`와 `(3,)`은 에러, `col[:, None]`으로 세우면 돼요 · 구구단 표 `n[:, None] * n` · `broadcast_to`는 보폭 0인 뷰
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
