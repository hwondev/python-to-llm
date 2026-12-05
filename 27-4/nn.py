import random
from value import Value


class Neuron:
    def __init__(self, n_in):
        self.w = [Value(random.uniform(-1, 1)) for _ in range(n_in)]   # 입력마다 무게
        self.b = Value(0.0)                                               # 편향

    def __call__(self, xs):                      # 무게 × 입력을 모두 더하고 편향 → tanh
        z = sum((wi * xi for wi, xi in zip(self.w, xs)), self.b)
        return z.tanh()

    def parameters(self):                        # 배울 값 모두
        return self.w + [self.b]


class Layer:
    def __init__(self, n_in, n_out):             # 같은 입력을 받는 뉴런 n_out개
        self.neurons = [Neuron(n_in) for _ in range(n_out)]

    def __call__(self, xs):
        return [n(xs) for n in self.neurons]     # 뉴런마다 출력 하나 → 리스트

    def parameters(self):
        return [p for n in self.neurons for p in n.parameters()]


class MLP:
    def __init__(self, n_in, sizes):             # sizes = 층마다 뉴런 수
        dims = [n_in] + sizes
        self.layers = [Layer(dims[i], dims[i + 1]) for i in range(len(sizes))]

    def __call__(self, xs):
        for layer in self.layers:                # 앞 층 출력이 다음 층 입력
            xs = layer(xs)
        return xs

    def parameters(self):
        return [p for layer in self.layers for p in layer.parameters()]
