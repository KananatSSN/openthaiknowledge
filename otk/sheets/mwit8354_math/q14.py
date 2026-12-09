"""ข้อ 15 — a sum of squares is 0 only if each is: x + y = 1, x + z = 4, x − z = −1 (the last operator read as −, as in 8519), so x = 3/2,
y = −1/2, z = 5/2 and x² + y² − z² = −15/4.

The answer is the value. ``solve`` solves the system exactly; ``check`` searches halves −10…10.
"""

from fractions import Fraction

PARAMS = {"c": (1, 4, -1)}
ANSWER = -15 / 4
VARIANTS = [{"c": (4, 1, -1)}, {"c": (0, 0, 0)}, {"c": (3, 2, 1)}]
TOL = 1e-12
NOTE = "The last operator is written as a dot; read as − (with + the answer would be 35/4)."


def solve(c=(1, 4, -1)):
    x = Fraction(c[1] + c[2], 2)
    z, y = c[1] - x, c[0] - x
    return float(x * x + y * y - z * z)


def check(c=(1, 4, -1)):
    R = [Fraction(k, 2) for k in range(-20, 21)]
    hits = [x * x + y * y - z * z for x in R for y in R for z in R
            if (x + y - c[0]) ** 2 + (x + z - c[1]) ** 2 + (x - z - c[2]) ** 2 == 0]
    return float(hits[0]) if len(hits) == 1 else None
