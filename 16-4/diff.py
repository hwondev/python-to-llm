def forward(f, x, h=1e-6):                       # 전진 차분 — 조금 앞으로 가서 기울기 재기
    return (f(x + h) - f(x)) / h


def central(f, x, h=1e-5):                       # 중심 차분 — 앞뒤로 한 걸음씩
    return (f(x + h) - f(x - h)) / (2 * h)
