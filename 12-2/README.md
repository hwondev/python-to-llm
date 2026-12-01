# 12-2 · 못 찾은 걸까, 없는 걸까 — 연립방정식의 그림 · 답 하나 · 없음 · 끝없이 · np.linalg.solve

「파이썬부터 LLM까지」 12-2편 코드예요. 12단원(선형대수)의 두 번째 편이에요.

```bash
cd 12-2
uv run hw.py               # 12-1 과제 답 — 마구 넣어 보기로 A @ x = b 풀기
uv run cases.py            # 답 하나 · 없음 · 끝없이 — np.linalg.solve와 LinAlgError
uv run grow.py             # 미지수 1~6개 — 마구 넣어 보기 vs solve
uv run pytest -q           # test_brute.py 2개 + test_solve.py 2개
```

- `brute.py` — 12-1 과제 답. x의 두 숫자를 -5부터 5까지 모두 넣어 보고, A @ x가 b와 같은 것을 모아요.
- `cases.py` — 세 가지 연립방정식을 solve에 넣어 봐요. 열이 겹친 특이 행렬은 LinAlgError: Singular matrix.
- `grow.py` — 미지수가 하나 늘 때마다 넣어 볼 수가 11배씩 늘어요.
- `test_solve.py` — solve의 답을 allclose로 확인하고, 특이 행렬에서 에러가 나는지 pytest.raises로 확인해요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

걸린 시간은 컴퓨터와 그때의 상태에 따라 달라요.
