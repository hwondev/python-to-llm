class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def length(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def plus(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def scaled(self, k):
        return Vector(self.x * k, self.y * k)

    def text(self):
        return f"Vector({self.x}, {self.y})"


if __name__ == "__main__":
    v = Vector(3, 4)
    w = Vector(1, 2)
    print(v.length())
    print(v.plus(w).text())
    print(v.scaled(2).text())
    print(v.text())
    print(v)
