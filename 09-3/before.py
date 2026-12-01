from vector import Vector


class Scale:
    def __init__(self, k):
        self.k = k
        self.calls = 0

    def __call__(self, v):
        self.calls += 1
        return v * self.k


class Shift:
    def __init__(self, b):
        self.b = b
        self.calls = 0

    def __call__(self, v):
        self.calls += 1
        return v + self.b


if __name__ == "__main__":
    s = Scale(2)
    print(s(Vector([1, 2])))
    print(s.calls)
