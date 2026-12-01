# 11-1 · 같은 덧셈, 아흔여섯 배 — NumPy 첫 배열 · 칸마다 계산 · dtype · 메모리 한 줄

「파이썬부터 LLM까지」 11-1편 코드예요. 2부(수학과 NumPy)와 11단원의 첫 편이에요.

```bash
cd 11-1
uv add numpy               # 이 폴더에는 이미 들어 있어요 (pyproject.toml · uv.lock)
uv run hw_time.py          # 10-4 과제 답 — len을 반복 전에 한 번만 구한 merge_sort, 몇 배 빨라졌나
uv run profile_fast.py     # 고친 merge_sort를 다시 cProfile로
uv run mem.py              # 숫자 백만 개 — 리스트가 쓰는 바이트 vs 배열이 쓰는 바이트
uv run speed.py            # 백만 개에 1 더하기 · 모두 더하기 — 리스트 vs 배열 (+ 칸 세 개일 때)
uv run pytest -q           # test_merge_fast.py 2개 + test_numpy.py 3개
```

- `merge_fast.py` — 10-4 과제 답 (두 리스트의 길이를 반복 전에 `n`, `m`에 담아 두기) · `merge.py`는 10-4와 같아요
- `mem.py` — 리스트는 칸(주소)과 숫자 객체를 따로 들고, 배열은 숫자 자체를 메모리 한 줄에 담아요
- `speed.py` — 숫자가 많으면 배열이 훨씬 빠르고, 칸이 몇 개뿐이면 리스트가 더 빨라요
- `test_numpy.py` — 칸마다 더하기 · 하나라도 실수면 float64 · NumPy의 `@`가 09-4의 `Matrix`와 같은 답인지
- `vector.py` · `matrix.py` — 09-4와 같아요 · `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
