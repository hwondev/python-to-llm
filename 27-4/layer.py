import random
from nn import Layer

random.seed(0)
layer = Layer(2, 3)                              # 입력 2 → 뉴런 3개
outs = layer([1.5, 0.0])
print(f"출력 {len(outs)}개 =", [round(o.data, 4) for o in outs])
print(f"배울 값 {len(layer.parameters())}개")
