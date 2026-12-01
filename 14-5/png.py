import struct
import zlib

import numpy as np


def save_png(path, img):                         # 흑백 그림을 PNG 파일로 (표준 라이브러리만)
    g = (np.clip(img, 0, 1) * 255).round().astype(np.uint8)   # 0~1 → 0~255 정수
    h, w = g.shape
    raw = b"".join(b"\x00" + g[i].tobytes() for i in range(h))  # 줄마다 앞에 0 한 바이트

    def chunk(tag, data):                        # 길이 · 이름 · 내용 · 검사 숫자
        crc = zlib.crc32(tag + data)
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    head = struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)   # 가로 · 세로 · 8비트 흑백
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")             # PNG 파일의 첫 8바이트
        f.write(chunk(b"IHDR", head))
        f.write(chunk(b"IDAT", zlib.compress(raw)))   # 픽셀 — zlib로 압축
        f.write(chunk(b"IEND", b""))
