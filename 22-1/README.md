# 22-1 · 특징 둘로 숨긴 규칙 다시 찾기 — 다중 선형 회귀 · 1 열 붙이기 · 기울기 읽기

「파이썬부터 LLM까지」 22-1편 코드예요. 22단원(선형 회귀)의 첫 편이에요.

```bash
cd 22-1
uv run hw.py               # 21-4 과제 답 — 경계 [18, 22, 26] 구간 4개 · 가격 열은 4000. 하나뿐
uv run linreg.py           # 메뉴마다 기온 · 주말 기울기와 절편 (americano +1.55 · +8.01 · 6.09)
uv run compare.py          # 시험 오차 — 기온만 vs 기온 + 주말 (앞 40일로 배우고 뒤 20일로 시험)
uv run pytest -q           # test_hw.py 2개 + test_linreg.py 3개
```

- `linreg.py` — `add_ones(X)`(맨 끝에 1 열 → 절편 자리) · `fit(X, y)`(`np.linalg.lstsq` 최소제곱, 특징 몇 개든 같은 코드 · `[특징마다 기울기 …, 절편]`) · `predict(coef, X)`(`add_ones(X) @ coef`).
- `compare.py` — `rmse`와 특징 하나(`X[tr, :1]`) vs 둘의 시험 오차 비교.
- `report.py` · `xy.py` · `table.py` · `fill.py` · `leak.py` · `prices.csv` · `cafe.csv` · `make_cafe.py` — 21-4에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

기온과 주말을 함께 넣으면 기온만 쓴 기울기(+1.77 · +0.84 · −0.92)가 +1.55 · +0.67 · −1.17로 바뀌어요. 주말 덕이 기온 덕에서 빠졌기 때문이에요. 기울기는 다른 특징이 같을 때 그 특징 하나가 1 늘면 예측이 얼마나 바뀌는지로 읽어요.
