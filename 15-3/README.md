# 15-3 · 기울기는 곱하면 돼요 — 연쇄 법칙 · 합성 함수 · 뒤에서부터 곱하기

「파이썬부터 LLM까지」 15-3편 코드예요. 15단원(미분 ① 변화율 · 연쇄 법칙 · 테일러)의 세 번째 편이에요.

```bash
cd 15-3
uv run hw.py               # 15-2 과제 답 — taylor_sin · x = 3에서 항이 몇 개 필요할까
uv run chain.py            # sin(x²)의 기울기 — 연쇄 법칙 공식 vs central
uv run layers.py           # 세 층(직선 → 사인 → 제곱) · 뒤에서부터 곱하기
uv run pytest -q           # test_hw.py 2개 + test_chain.py 3개
```

- `diff.py` — 앞 편의 `forward(f, x, h=1e-6)`와 `central(f, x, h=1e-5)`예요.
- `hw.py` — `taylor_sin(x, n)`: 사인의 테일러 급수를 항 n개까지 더해요.
- `chain.py` — `wave(x) = sin(x²)`와 연쇄 법칙으로 구한 `dwave(x) = cos(x²) · 2x`.
- `layers.py` — `layers(x)`: a = 3x + 1, b = sin a, c = b². 앞으로 값을 구하고, 뒤에서부터 기울기 2b × cos a × 3을 곱해요.
- `test_chain.py` — 공식 = central · (3x + 1)²의 기울기 · 세 층의 곱.
- `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

바깥 기울기는 꼭 안쪽 값에서 재요. cos(x) · 2x가 아니라 cos(x²) · 2x예요.
