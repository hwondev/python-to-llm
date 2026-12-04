# 21-4 · 두 달 기록을 리포트 한 장으로 — 기온 구간 · 한 도마다 · 특징 X와 타깃 y

「파이썬부터 LLM까지」 21-4편 코드예요. 21단원(데이터 다루기)의 마지막 편이에요.

```bash
cd 21-4
uv run hw.py               # 21-3 과제 답 — 같은 요일로 채우기 · 차 기온 모델(w −0.97 · 시험 오차 5.65잔)
uv run report.py           # 카페 리포트 — 메뉴마다 · 주말 vs 평일 · 기온 구간 · 한 도마다
uv run xy.py               # 특징 X(기온 · 주말) (60, 2) · 타깃 y(잔 수) (60,)
uv run pytest -q           # test_hw.py 2개 + test_report.py 3개
```

- `report.py` — `load()`(읽기 → `fill_by`로 빈칸 → 가격표 `join` → 새 열 sales · weekend · band(`np.digitize(temp, [20, 25])`)) 그리고 섹션 함수 `menus` · `weekend` · `bands` · `slopes`(21-3의 `fit`으로 메뉴마다 기울기).
- `xy.py` — `make_xy(t, menu)`: `np.column_stack([temp, weekend])` → X, 잔 수 → y. 다음 단원(선형 회귀)의 재료예요.
- `table.py` · `fill.py` · `leak.py` · `prices.csv` · `cafe.csv` · `make_cafe.py` — 21-3에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

한 도마다 기울기(+1.77 · +0.84 · −0.92)가 데이터를 만들 때 숨긴 규칙(1.5 · 0.5 · −1.0)보다 셋 다 플러스 쪽으로 밀린 건(아메리카노 · 라떼는 더 가파르게, 차는 덜 가파르게), 주말이 평일보다 3도쯤 따뜻해서 주말 효과(+8잔)가 기온 효과에 섞였기 때문이에요.
