def loss(x, w, b, t):
    d = x * w + b - t
    return d * d


def central(f, v, h=1e-5):                       # 16-1의 중심 차분
    return (f(v + h) - f(v - h)) / (2 * h)


print("L =", loss(3.0, 4.0, 2.0, 10.0))
print("w로 미분 ≈", round(central(lambda w: loss(3.0, w, 2.0, 10.0), 4.0), 3))
print("b로 미분 ≈", round(central(lambda b: loss(3.0, 4.0, b, 10.0), 2.0), 3))
print("x로 미분 ≈", round(central(lambda x: loss(x, 4.0, 2.0, 10.0), 3.0), 3))
