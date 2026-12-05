# 27-1 · 미분을 거꾸로 전하면 24가 나와요 — 계산 그래프 · 연쇄 법칙 · 역전파 첫걸음

「파이썬부터 LLM까지」 27-1편 코드예요. 4부(딥러닝 바닥부터)의 맨 처음 편이자 27단원(자동 미분 엔진을 직접 만들기)의 첫 편이에요.

```bash
cd 27-1
uv run hw.py               # 26-4 과제 답 — k 2 · 4로 묶기 · 섞인 후기 → 디저트 무리
uv run graph.py            # 한 줄에 계산 하나 — xw 12 · y 14 · d 4 · L 16
uv run nudge.py            # 중심 차분 정답지 — w 24 · b 8 · x 32
uv run chain.py            # Value로 끝에서 앞으로 back → 정답지와 같아요
uv run order.py            # back 순서를 섞으면 w.grad 0 (틀려요)
uv run pytest -q           # test_hw.py 2개 + test_value.py 4개
```

- `value.py` — 숫자 하나를 감싼 마디 `Value`예요. `data` · `grad` · `prev`(나를 만든 값들) · `op` · `back`(내 grad를 앞 값들에 나눠 주는 클로저). 더하기는 그대로, 빼기는 뒤쪽 부호만, 곱하기는 상대 값을 곱해서 넘기고, grad는 덮어쓰지 않고 더해요.
- `graph.py` · `nudge.py` · `chain.py` · `order.py` — 계산 그래프, 수치 미분 정답지, 거꾸로 전하기, 순서가 왜 중요한지예요.
- 나머지 파일은 26-4까지에서 가져왔어요. `main.py`는 `uv init`이 만들어 준 첫 파일이에요.
