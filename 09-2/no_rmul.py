class Vector:
    def __init__(self, items):
        self.items = list(items)

    def __repr__(self):
        return f"Vector({self.items})"

    def __mul__(self, k):
        return Vector([a * k for a in self.items])


v = Vector([3, 4])
print(v * 2)
print(2 * v)
