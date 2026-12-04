from line import loss, make_points
from sgd import sgd

x, y = make_points(1000)
for batch in (1, 10, 100, 1000):                 # 똑같이 점 1000개를 볼 때까지만 걸어요
    steps = 1000 // batch
    w, b = sgd(x, y, 0.1, batch, steps)
    print(f"묶음 {batch:>4}  {steps:>4}걸음  w = {w:.4f}  b = {b:.4f}  손실 {loss(w, b, x, y):.4f}")
