def matvec(A, x):                                # 11-5 과제 답 — @ 없이 A @ x
    return (A * x).sum(axis=1)                   # 열마다 x의 숫자를 곱하고 줄마다 더하기
