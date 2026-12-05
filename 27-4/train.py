import random
from nn import MLP

random.seed(0)
net = MLP(2, [4, 4, 1])
xs = [[2.0, 1.0], [1.0, 2.5], [-1.0, -1.5], [-2.0, 0.5]]   # 점 네 개
ys = [1.0, 1.0, -1.0, -1.0]                                 # 정답 +1 · -1
for step in range(1, 41):
    preds = [net(x)[0] for x in xs]
    L = sum((p - y) ** 2 for p, y in zip(preds, ys))        # 제곱 오차 합
    L.backward()                                            # grad 지우기도 여기서
    for p in net.parameters():
        p.data -= 0.05 * p.grad
    if step in (1, 2, 5, 10, 20, 40):
        print(f"{step:>2}번 · L {L.data:.4f}")
print("예측", [round(net(x)[0].data, 3) for x in xs])
