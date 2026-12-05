import random
from nn import Neuron

random.seed(0)
n = Neuron(2)                                    # 입력 두 개짜리 뉴런
print("w =", [round(w.data, 3) for w in n.w], "· b =", n.b.data)
o = n([1.5, 0.0])                                # 함수처럼 불러요
print("출력 =", round(o.data, 4))
print(f"배울 값 {len(n.parameters())}개")
