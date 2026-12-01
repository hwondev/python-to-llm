import math

for x in (0.5, 1.0, 2.0, 3.0):
    one = x
    two = x - x**3 / 6
    three = x - x**3 / 6 + x**5 / 120
    print(f"x = {x}   한 항 {one:7.4f}   두 항 {two:7.4f}   세 항 {three:7.4f}   sin {math.sin(x):7.4f}")
