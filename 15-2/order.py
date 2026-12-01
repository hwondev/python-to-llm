from diff import forward
from hw import central, cube

print("h        forward 차이   central 차이")
for h in (0.1, 0.01, 0.001):
    print(f"{h:<7}  {forward(cube, 2.0, h) - 12:.2e}       {central(cube, 2.0, h) - 12:.2e}")
