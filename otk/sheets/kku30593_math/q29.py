"""ข้อ 29 — the triangle on L makes 21° + 42° = 63° with L where the line leaves it; at the bend the angle is 78°, and the zigzag
rule (bend = sum of the angles to the parallels) leaves x = 78° − 63° = 15°.

The answer is x. ``solve`` uses the zigzag rule; ``check`` walks the line's headings and measures against M."""

PARAMS = {'a': 21.0, 'b': 42.0, 'bend': 78.0}
ANSWER = 15.0
VARIANTS = [{'bend': 90.0}, {'a': 30.0}, {'a': 10.0, 'b': 20.0, 'bend': 50.0}]
TOL = 1e-9


def solve(a=21.0, b=42.0, bend=78.0):
    return bend - (a + b)


def check(a=21.0, b=42.0, bend=78.0):
    import math
    h1 = -(a + b)                                 # heading leaving L, below the horizontal
    back = h1 + 180
    h2 = back + bend                              # turn back on the far side
    d = (math.cos(math.radians(h2)), math.sin(math.radians(h2)))
    return math.degrees(math.acos(abs(d[0])))
