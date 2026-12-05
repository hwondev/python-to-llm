import random
from nn import MLP

random.seed(0)
net = MLP(2, [4, 4, 1])                          # 입력 2 → 4 → 4 → 1
for i, layer in enumerate(net.layers, 1):
    print(f"{i}층 · 뉴런 {len(layer.neurons)}개 · 배울 값 {len(layer.parameters())}개")
print(f"모두 {len(net.parameters())}개")
out = net([1.5, 0.0])
print("출력 =", round(out[0].data, 4))
