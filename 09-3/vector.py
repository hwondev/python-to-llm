class Vector:
    def __init__(self, items):
        self.items = list(items)                # 복사해서 들고 있어요

    def __repr__(self):
        return f"Vector({self.items})"

    def __eq__(self, other):
        return self.items == other.items

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        return self.items[i]

    def check(self, other):
        if len(self) != len(other):
            raise ValueError(f"길이가 달라요: {len(self)}, {len(other)}")

    def __add__(self, other):
        self.check(other)
        return Vector([a + b for a, b in zip(self.items, other.items)])

    def __sub__(self, other):
        self.check(other)
        return Vector([a - b for a, b in zip(self.items, other.items)])

    def __mul__(self, k):
        return Vector([a * k for a in self.items])

    def __rmul__(self, k):
        return self * k

    def __matmul__(self, other):                # 내적: 칸끼리 곱해서 모두 더하기
        self.check(other)
        return sum([a * b for a, b in zip(self.items, other.items)])

    def length(self):
        return (self @ self) ** 0.5
