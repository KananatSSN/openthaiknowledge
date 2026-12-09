"""ข้อ 17 — a sum of squares is 0 only if each is: x + y = 4, x + z = 1, x − z = −1, so x = 0, z = 1, y = 4 and x² + y² − z² = 15.

The answer is the value. ``solve`` solves the linear system; ``check`` searches integers −10…10 for the zero of the sum.
"""

PARAMS = {"c": (4, 1, -1)}
ANSWER = 15
VARIANTS = [{"c": (0, 0, 0)}, {"c": (5, 3, 1)}, {"c": (2, 4, 2)}]


def solve(c=(4, 1, -1)):
    x = (c[1] + c[2]) / 2
    z = c[1] - x
    y = c[0] - x
    return round(x * x + y * y - z * z)


def check(c=(4, 1, -1)):
    R = range(-10, 11)
    hits = [x * x + y * y - z * z for x in R for y in R for z in R
            if (x + y - c[0]) ** 2 + (x + z - c[1]) ** 2 + (x - z - c[2]) ** 2 == 0]
    return hits[0] if len(hits) == 1 else None
