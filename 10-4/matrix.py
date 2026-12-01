from vector import Vector


class Matrix:
    def __init__(self, rows):
        self.rows = [list(row) for row in rows]
        for row in self.rows:
            if len(row) != len(self.rows[0]):
                raise ValueError("줄마다 칸 수가 같아야 해요")
        self.shape = (len(self.rows), len(self.rows[0]))

    def __repr__(self):
        return f"Matrix({self.rows})"

    def __eq__(self, other):
        return self.rows == other.rows

    def transpose(self):
        cols = []
        for j in range(self.shape[1]):
            cols.append([row[j] for row in self.rows])
        return Matrix(cols)

    def __matmul__(self, other):
        if isinstance(other, Vector):            # 행렬 @ 벡터: 줄마다 내적
            return Vector([Vector(row) @ other for row in self.rows])
        cols = [self @ Vector(col) for col in other.transpose().rows]
        return Matrix([c.items for c in cols]).transpose()   # 행렬 @ 행렬: 열마다 행렬 @ 벡터


def identity(n):                                 # 대각선 칸만 1, 나머지는 0
    return Matrix([[1 if i == j else 0 for j in range(n)] for i in range(n)])
