import math
from collections import Counter

from entropy import entropy
from names import names

first = Counter(name[0] for name in names)
last = Counter(name[1] for name in names)
h_first = entropy([k / len(names) for k in first.values()])
h_last = entropy([k / len(names) for k in last.values()])

if __name__ == "__main__":
    print(f"① 알파벳 26글자 고르게  {math.log(26):.4f} 내트 = {math.log2(26):.4f} 비트")
    print(f"② 첫 글자 {len(first)}종류 {h_first:.4f}  끝 글자 {len(last)}종류 {h_last:.4f}")
