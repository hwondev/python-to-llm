# 26-1 · 정답 없이 묶기 — k-means를 넘파이로 · 붙이기와 옮기기

「파이썬부터 LLM까지」 26-1편 코드예요. 26단원(정답 없이 묶기)의 첫 번째 편이에요.

```bash
cd 26-1
uv run hw.py               # 25-4 과제 답 — g 0.5 → 서포트 벡터 10개 · 길 안 365칸 · g 1.0 → 422칸 · 엇갈린 네 무리 → 12개 · 385칸
uv run look.py             # 손님 30명 지도 · 정답 칸 없음
uv run steps.py            # k-means 한 걸음씩 — 비용 306.9 → 58.1 · 6번째에 멈춤
uv run groups.py           # 세 무리 지도 · 가운데 A B C
uv run pytest -q           # test_hw.py 2개 + test_kmeans.py 3개
```

- `customers.py` — 손님 30명의 [한 달 평균 방문 횟수, 한 번에 쓰는 돈(천 원)]이에요. 만들 때만 세 종류를 쓰고, k-means에게는 알려 주지 않아요.
- `look.py` — `show(X, lab, C)`가 13줄 × 33칸 글자 지도로 점(`*` 또는 `a` `b` `c`)과 가운데(`A` `B` `C`)를 찍어요.
- `kmeans.py` — `assign`(가장 가까운 가운데에 붙이기) · `update`(무리 평균으로 가운데 옮기기) · `cost`(거리 제곱의 합) · `kmeans`(바뀐 점이 없을 때까지 되풀이)예요.
- `steps.py` · `groups.py` — `kmeans(X, 3)`을 걸음마다 찍고, 끝난 무리를 지도로 그려요.
- 나머지 파일은 25-4에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

손님 데이터는 연습용으로 만든 가짜 데이터예요.
