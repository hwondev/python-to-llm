from matrix import Matrix


def square(n):                                   # n × n 행렬 (칸 값은 0~9)
    return Matrix([[(i * n + j) % 10 for j in range(n)] for i in range(n)])
