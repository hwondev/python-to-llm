def flip(img):                                   # 11-3 과제 답 — 좌우로 뒤집기
    return img[:, ::-1]                          # 열 쪽만 거꾸로 읽는 뷰


def crop(img, top, left, h, w):                  # 그 부분을 복사해서 돌려주기
    return img[top:top + h, left:left + w].copy()
