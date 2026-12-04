# 21-3 · 시험 오차 0.00잔의 함정 — 빈칸 빼기 · 채우기 · 데이터 누수

「파이썬부터 LLM까지」 21-3편 코드예요. 21단원(데이터 다루기)의 세 번째 편이에요.

```bash
cd 21-3
uv run hw.py               # 21-2 과제 답 — 25도 이상 메뉴마다 평균 · 라떼 5000원 → 21,664,000원
uv run fill.py             # 빈칸 빼기 180 → 176줄 · 전체 평균(21.7) vs 같은 날로 채우기
uv run leak.py             # 앞 40일로 배우고 뒤 20일로 시험 · temp 오차 3.30잔 vs sales 오차 0.00잔
uv run pytest -q           # test_hw.py 2개 + test_fill.py 3개
```

- `fill.py` — `fill_mean(col)`(빈칸 → `np.nanmean`, `np.where`로) · `fill_by(t, key, col)`(빈칸 → 같은 key 값의 평균, 21-2의 `group`으로).
- `leak.py` — `fit(x, y)`(13-4의 최소제곱 직선 · `np.linalg.lstsq`) · `rmse`(시험 오차). 매출 열 `sales = cups × price`는 정답(cups)에서 계산한 열이라 입력에 정답이 숨어 있어요 — 데이터 누수.
- `table.py` · `prices.csv` · `cafe.csv` · `make_cafe.py` — 21-2에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

같은 날로 채우면 진짜 기온이 돌아오는 건, 이 표에서 하루가 메뉴별로 세 줄이라 같은 날 다른 줄에 기온이 남아 있기 때문이에요. 보통 채운 값은 추측이에요.
