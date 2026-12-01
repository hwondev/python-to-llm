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

    def dot(self, other):
        return self.x * other.x + self.y * other.y

    def text(self):
        return f"Vector({self.x}, {self.y})"


if __name__ == "__main__":
    print(Vector(1, 2).dot(Vector(3, 4)))
    print(Vector(1, 0).dot(Vector(0, 1)))
