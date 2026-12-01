import sys
import numpy as np

nums = list(range(1_000_000))
a = np.array(nums)
cells = sys.getsizeof(nums)                      # 리스트의 칸들 (칸마다 주소 하나)
objs = sum(sys.getsizeof(x) for x in nums)       # 칸이 가리키는 숫자 객체들
print(f"리스트  칸 {cells:,}바이트 + 숫자 객체 {objs:,}바이트")
print(f"배열    숫자 {a.nbytes:,}바이트 (숫자 하나에 {a.itemsize}바이트)")
