def central(f, x, h=1e-5):                       # 중심 차분 — 앞뒤로 한 걸음씩 (15-2)
    return (f(x + h) - f(x - h)) / (2 * h)
