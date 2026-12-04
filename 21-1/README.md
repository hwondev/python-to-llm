# 21-1 · 표 데이터를 직접 다뤄요 — CSV 읽기 · 열마다 배열 · 빈칸 nan · 줄 고르기

「파이썬부터 LLM까지」 21-1편 코드예요. 3부 머신러닝의 첫 단원(21단원 · 데이터 다루기)의 첫 편이에요.

```bash
cd 21-1
uv run hw.py               # 20-5 과제 답 — Adam 학습률 0.1 · 0.3 · 1.0 → 310 · 158 · 139걸음 · 기울어진 그릇 → 244걸음
uv run make_cafe.py        # 연습용 카페 기록 180줄 → cafe.csv
uv run cafe.py             # 표 읽기 · 평균 · 빈칸 nan · 줄 고르기
uv run pytest -q           # test_hw.py 2개 + test_table.py 3개
```

- `make_cafe.py` — 두 달(60일) × 메뉴 3개. 기온 평균 22도 · 표준 편차 5도, 1도 오를 때 아메리카노 +1.5 · 라떼 +0.5 · 차 −1.0잔, 주말 +8잔, 잡음 표준 편차 3. 기온 빈칸 4개는 일부러 넣었어요. 연습용 가짜 데이터예요.
- `table.py` — `read_csv`(csv.DictReader → 열마다 배열) · `to_array`(실수로 바꾸고 빈칸은 nan, 안 되면 글자 배열) · `Table`(열 이름 → 배열 · `t["cups"]` 열 하나 · `t[참거짓 배열]` 줄 고르기 · `show`).
- `cafe.py` — 180줄 · 5열 · 평균 28.6잔 · 기온 평균 nan → 빈칸 4개 · nanmean 21.7도 · 25도 이상 / 20도 미만의 차 · 아메리카노 평균.
- `hw.py` — 20-5 과제 답. `adam.py` · `beta.py` · `bowl2.py` · `momentum.py`는 20단원에서 가져왔어요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
