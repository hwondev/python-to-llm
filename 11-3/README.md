# 11-3 · 자르기만 했는데 원본이 바뀌어요 — NumPy 뷰와 복사 · shares_memory · 전치 .T · 팬시 인덱싱 · copy

「파이썬부터 LLM까지」 11-3편 코드예요. 11단원(NumPy 배열)의 세 번째 편이에요.

```bash
cd 11-3
uv run hw.py               # 11-2 과제 답 — 그냥 + 100 (넘침) vs brighten(img, 100) (255에서 멈춤)
uv run slice_time.py       # 백만 칸에서 오십만 칸 자르기 — 리스트 vs 배열(뷰) vs 배열 + copy()
uv run t_time.py           # 천 줄 천 칸 — m.T(뷰) vs m.T.copy()
uv run pytest -q           # test_brighten.py 2개 + test_view.py 4개
```

- `brighten.py` — 11-2 과제 답 (int16으로 바꿔 더하고 `np.minimum`으로 255까지, 다시 uint8)
- `slice_time.py` — 리스트를 자르면 칸을 새로 만들고, 배열을 자르면 숫자를 옮기지 않는 뷰만 만들어요
- `t_time.py` — 전치 `.T`는 보폭(strides)만 맞바꾼 뷰라 크기와 상관없이 순식간이에요
- `test_view.py` — 자르기는 뷰 · 번호 목록(팬시 인덱싱)은 복사 · `.T`는 strides를 맞바꿔요 · `copy()`는 원본과 따로
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
