from vector import Vector


class Layer:
    def __init__(self):
        self.calls = 0                          # 몇 번 불렸는지 세요

    def __call__(self, v):
        self.calls += 1
        return self.forward(v)

    def forward(self, v):
        raise NotImplementedError("forward를 만들어 주세요")


class Scale(Layer):
    def __init__(self, k):
        super().__init__()                      # 부모의 __init__부터
        self.k = k

    def forward(self, v):
        return v * self.k


class Shift(Layer):
    def __init__(self, b):
        super().__init__()
        self.b = b

    def forward(self, v):
        return v + self.b


class ReLU(Layer):
    def forward(self, v):                       # 음수는 0으로, 나머지는 그대로
        return Vector([max(0, a) for a in v])


class Chain(Layer):
    def __init__(self, layers):
        super().__init__()
        self.layers = layers

    def forward(self, v):
        for layer in self.layers:
            v = layer(v)                        # 앞 층의 결과가 다음 층으로
        return v


class Clip(Layer):
    def __init__(self, lo, hi):
        super().__init__()
        self.lo = lo
        self.hi = hi

    def forward(self, v):                       # lo보다 작으면 lo, hi보다 크면 hi
        return Vector([min(max(a, self.lo), self.hi) for a in v])


class Linear(Layer):
    def __init__(self, W, b):
        super().__init__()
        self.W = W                              # 행렬
        self.b = b                              # 벡터

    def forward(self, v):
        return self.W @ v + self.b


if __name__ == "__main__":
    v = Vector([1, -2, 3])
    net = Chain([Scale(2), Shift(Vector([1, 1, 1])), ReLU()])
    print(net(v))
    print(net.calls, net.layers[0].calls)
