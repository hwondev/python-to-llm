# 13-5 · 직각으로 세우면, 흔들리지 않아요 — 그람 슈미트 · QR · 13단원 마무리

「파이썬부터 LLM까지」 13-5편 코드예요. 13단원(사영과 최소제곱)의 마지막 편이에요.

```bash
cd 13-5
uv run hw.py               # 13-4 과제 답 — 짝수 자리로 맞추고 홀수 자리로 재기 · 차수 1~7 표
uv run ortho.py            # 점 세 개의 A를 QR로 — Q.T @ Q = I · R은 위 삼각 · 같은 C, D
uv run stable.py           # 까다로운 9차 곡선 — 정규방정식 vs 우리 QR vs lstsq
uv run pytest -q           # test_hw.py 1개 + test_gs.py 3개
```

- `gs.py`
  - `gram_schmidt(A, passes=2)` — 앞 방향들로 내린 그림자를 빼고 길이를 1로. 남은 v와 내적하는 수정 그람 슈미트이고, 반올림 찌꺼기까지 걸러 내려고 두 번 빼요.
  - `qr(A)` — `Q`와 `R = Q.T @ A`(위 삼각).
  - `back_sub(U, c)` — 뒤로 대입(12-3과 같아요).
  - `lstsq_qr(A, b)` — 최소제곱을 `R @ x = Q.T @ b`로 풀어요. `A.T @ A`를 만들지 않아요.
- `fit.py`는 13-4에서 가져왔고, `main.py`는 `uv init`이 만들어 준 첫 파일이에요.

열들이 서로 독립일 때 써요. 독립이 아닌 열은 남은 길이가 0에 가까워서 그 열의 방향이 뜻을 잃어요. 실제로 최소제곱을 풀 때는 `np.linalg.lstsq`를 써요.
