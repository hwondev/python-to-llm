def normalize_rows(X):                           # 11-4 과제 답 — 줄마다 합이 1이 되게
    return X / X.sum(axis=1, keepdims=True)      # 줄의 합을 (n, 1)로 남겨서 나눠요
