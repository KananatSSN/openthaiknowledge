"""f(x, y) = 2x³ + 6xy − 24x + y² (scaled by a in the y² term: a y²) of ข้อ 57–60.

f_x = 6x² + 6y − 24, f_y = 6x + 2a y: y = −3x/a, x² − 3x/a − 4 = 0.
"""

import math


def critical(a=1.0):
    d = math.sqrt(9 / (a * a) + 16)
    xs = sorted(((3 / a - d) / 2, (3 / a + d) / 2))
    return tuple((x, -3 * x / a) for x in xs)


def f(a, x, y):
    return 2 * x ** 3 + 6 * x * y - 24 * x + a * y * y
