class Vector:
    def __init__(me, x, y):
        me.x = x
        me.y = y

    def length(me):
        return (me.x ** 2 + me.y ** 2) ** 0.5


print(Vector(3, 4).length())
