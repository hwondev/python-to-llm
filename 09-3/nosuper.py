from vector import Vector
from layers import Layer


class Shift(Layer):
    def __init__(self, b):
        self.b = b                              # super().__init__()를 빼먹었어요

    def forward(self, v):
        return v + self.b


s = Shift(Vector([1, 1]))
print(s(Vector([3, 4])))
