def forward(f, x, h=1e-6):                       # 전진 차분 — 조금 앞으로 가서 기울기 재기
    return (f(x + h) - f(x)) / h
