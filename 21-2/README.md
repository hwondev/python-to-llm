# 21-2 · 묶고 합치기를 직접 — group · join · 합 vs 평균 · 두 달 매출

「파이썬부터 LLM까지」 21-2편 코드예요. 21단원(데이터 다루기)의 두 번째 편이에요.

```bash
cd 21-2
uv run hw.py               # 21-1 과제 답 — 주말 아메리카노 51.2잔 · 평일 38.6잔 · 기온 빈칸 4줄
uv run sales.py            # 메뉴마다 평균 · 요일마다 합 vs 평균 · 가격표 합치기 · 매출
uv run pytest -q           # test_hw.py 2개 + test_table.py 3개
```

- `table.py` — 21-1의 `Table` · `read_csv`에 `group(t, key, col, fn=np.mean)`(값마다 줄을 나눠 fn으로 요약 → 딕셔너리)과 `join(left, right, on)`(값 → 오른쪽 줄 번호 딕셔너리 + 팬시 인덱싱으로 줄 맞추기 · 짝이 없으면 KeyError)을 더했어요.
- `prices.csv` — 메뉴 가격표(americano 4000 · latte 4500 · tea 3500 · juice 5000).
- `sales.py` — 메뉴마다 평균 42.0 · 26.2 · 17.7잔, 요일마다 합(금요일 641 — 기록 8번뿐) vs 평균(26.7 — 월요일과 비슷), 매출 = 잔 수 × 가격, 두 달 매출 20,876,500원.
- `cafe.csv` · `make_cafe.py` — 21-1에서 가져온 연습용 데이터. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
