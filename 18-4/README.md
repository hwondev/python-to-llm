# 18-4 · 더 좋은 모델이 세 번에 한 번 못 이겨요 — 두 방법 비교 도구 · 차이 ± 신뢰구간

「파이썬부터 LLM까지」 18-4편 코드예요. 18단원(확률 ② 큰 수의 법칙 · 중심극한정리 · 신뢰구간)의 마지막 편이에요.

```bash
cd 18-4
uv run hw.py                          # 18-3 과제 답 — ci(x, k) · k = 1 · 2 · 3 · 2.78
uv run luck.py                        # 80% vs 83% · 100문제 시험 1,000번 — 누가 이길까
uv run make.py                        # 시험 결과 파일 a100 · b100 · a · b .txt (한 줄에 한 문제 · 1 = 맞힘)
uv run compare.py a100.txt b100.txt   # 100문제 → 아직 몰라요
uv run compare.py a.txt b.txt         # 5,000문제 → B가 나아요
uv run grow.py                        # 문제 100 · 1,000 · 10,000 · 100,000개
uv run same.py                        # 똑같은 두 모델 — 헛경보 몇 번?
uv run pytest -q                      # test_hw.py 2개 + test_compare.py 2개
```

- `dice.py` — 17-1편에서 그대로 가져왔어요(시드 0 생성기 `rng` · `roll`).
- `ci.py` — 18-3편의 `ci`에 과제대로 `k`를 더했어요(기본값 2).
- `hw.py` — 18-3 과제 답. `cover(n, k)`: n번씩 던져 ± k 표준오차 구간이 3.5를 잡은 비율.
- `models.py` — `answers(p, n)`: 정확도 p인 가짜 모델이 n문제를 푼 결과(맞힘 1 · 틀림 0).
- `compare.py` — `compare(a, b)`: 문제마다 차이 d = a − b에 신뢰구간을 붙여 판정해요(A가 나아요 · B가 나아요 · 아직 몰라요). 파일 두 개를 주면 도구로 써요.
- `luck.py` · `make.py` · `grow.py` · `same.py` — 도구를 시험한 실험과 결과 파일.
- `test_compare.py` — 판정 세 가지 · 똑같은 두 모델이면 90~99%가 아직 몰라요.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

점수 하나로는 누가 나은지 몰라요. 차이에 범위를 붙이고, 범위가 0을 품으면 데이터를 더 모아요.
