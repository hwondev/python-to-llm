# 11-2 · 에러 없이 틀린 답 — NumPy dtype · 정수 넘침 · float32 · astype · reshape · strides

「파이썬부터 LLM까지」 11-2편 코드예요. 11단원(NumPy 배열)의 두 번째 편이에요.

```bash
cd 11-2
uv run hw_time.py          # 11-1 과제 답 — 제곱의 합, 리스트 vs 배열 (숫자 백만 개)
uv run overflow.py         # 숫자 천만 개 — 배열 쪽 답이 int64를 넘쳐서 틀려요 (에러 없이)
uv run sizes.py            # 같은 백만 칸, 종류만 바꿔서 — 칸 하나 크기와 nbytes
uv run pytest -q           # test_sumsq.py 2개 + test_shape.py 3개
```

- `sumsq.py` — 11-1 과제 답 (`sum_sq_list`는 리스트 컴프리헨션 + `sum`, `sum_sq_array`는 `(a * a).sum()`)
- `overflow.py` — 천만 개의 제곱의 합은 int64의 가장 큰 값(922경쯤)을 넘어요. 파이썬 int는 끝이 없어서 리스트 쪽은 맞아요
- `sizes.py` — int8 · int16 · int32 · int64 · float16 · float32 · float64의 칸 크기 (이름 끝 숫자 ÷ 8 = 바이트)
- `test_shape.py` — reshape는 숫자를 옮기지 않아요 · `strides == (4 * 8, 8)` · int8의 120 + 10은 −126
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
