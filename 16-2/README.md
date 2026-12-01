# 16-2 · 가장 가파른 길은 하나예요 — 방향 미분 · 그래디언트의 방향 · 등고선

「파이썬부터 LLM까지」 16-2편 코드예요. 16단원(미분 ② 그래디언트 · 야코비안 · 행렬 미적분)의 두 번째 편이에요.

```bash
cd 16-2
uv run hw.py               # 16-1 과제 답 — xy + yz + zx의 그래디언트 (5, 4, 3)
uv run direction.py        # 여덟 방향의 기울기 · 걸어서 잰 값 = grad · u
uv run steep.py            # 360방향 중 가장 가파른 쪽 = grad 방향 · 기울기 = grad의 길이
uv run contour.py          # 글자로 그린 등고선
uv run pytest -q           # test_hw.py 2개 + test_dir.py 3개
```

- `diff.py` · `deriv.py` · `partial.py` · `grad.py` — 15단원과 16-1편에서 그대로 가져왔어요.
- `hw.py` — 변수가 세 개인 함수 `f(p) = xy + yz + zx`와 그 그래디언트.
- `direction.py` — `unit(deg)`: 각도를 길이 1인 방향으로, `slope_along(f, p, u)`: 방향 u로 걸을 때의 기울기(방향 미분).
- `steep.py` — 1° 간격으로 360방향을 모두 재서 가장 가파른 방향을 찾아요.
- `contour.py` — 높이가 1 오를 때마다 글자를 바꿔 등고선을 그려요.
- `test_dir.py` — 방향 미분 = grad · u · 가장 가파른 기울기 = grad의 길이 · 등고선 방향의 기울기 = 0.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

방향 u(길이 1)로의 기울기는 ∇f · u예요. 그래서 ∇f 방향이 가장 가파르고, ∇f에 수직인 등고선 방향은 기울기가 0이에요.
