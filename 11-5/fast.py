from matrix import Matrix


def matmul_fast(A, B):                           # 프로파일을 보고 고친 행렬 곱
    if A.shape[1] != B.shape[0]:
        raise ValueError("왼쪽의 칸 수와 오른쪽의 줄 수가 같아야 해요")
    cols = B.transpose().rows                    # 열은 한 번만 꺼내 둬요
    out = []
    for row in A.rows:                           # Vector를 새로 만들지 않고 바로 곱해요
        out.append([sum([a * b for a, b in zip(row, col)]) for col in cols])
    return Matrix(out)
