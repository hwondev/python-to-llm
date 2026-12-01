# 15-1 · 간격을 줄이면 순간이 보여요 — 미분 · 변화율 · 전진 차분

「파이썬부터 LLM까지」 15-1편 코드예요. 15단원(미분 ① 변화율 · 연쇄 법칙 · 테일러)의 첫 편이에요.

```bash
cd 15-1
uv run hw.py               # 14-6 과제 답 — nearest · 지도 위의 가장 가까운 이웃
uv run speed.py            # 떨어지는 물체 5t² · 2초에서 평균 속력 → 20 m/s
uv run check.py            # forward로 잰 기울기 vs 공식 (x² · x³ · sin · exp)
uv run error.py            # x³을 2에서 · h를 줄이면 오차도 줄어요
uv run pytest -q           # test_hw.py 2개 + test_diff.py 3개
```

- `hw.py` — `nearest(word, k=2)`: `pca` 좌표에서 그 단어와 다른 단어 사이의 거리를 재고, 자기 자신은 `np.inf`로 빼고 가장 가까운 단어를 돌려줘요.
- `words.py` · `pca.py` — 14-6편에서 그대로 가져왔어요.
- `speed.py` — `s(t) = 5 * t**2`, 2초에서 2 + h초까지의 평균 속력을 h = 1 … 0.0001로 찍어요.
- `diff.py` — `forward(f, x, h=1e-6)`: 전진 차분 `(f(x + h) - f(x)) / h`.
- `check.py` — 공식을 아는 함수 네 개로 `forward`를 확인해요.
- `error.py` — h = 0.1, 0.01, 0.001에서 잰 기울기와 참값 12의 차이.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

h를 너무 작게 잡으면 실수의 반올림 오차 때문에 오히려 틀어져요(15-4편에서 자세히).
