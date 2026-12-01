import numpy as np

for t in [np.int8, np.int16, np.int32, np.int64, np.float16, np.float32, np.float64]:
    a = np.zeros(1_000_000, dtype=t)             # 같은 백만 칸, 종류만 바꿔서
    print(f"{t.__name__:8} 칸 하나 {a.itemsize}바이트   백만 칸 {a.nbytes:>9,}바이트")
