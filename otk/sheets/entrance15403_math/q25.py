"""ข้อ 25 — cos A = 18/(3√2 · 2√5) = 3/√10, about 18.4°.

``check`` takes the difference of the two directions."""
from math import acos, atan2, ceil, degrees, hypot

PARAMS = {'c': (4, 2)}
ANSWER = '2'
VARIANTS = [{'c': (4, 0)}]


def solve(c=(4, 2)):
    a = degrees(acos((3 * c[0] + 3 * c[1]) / (hypot(3, 3) * hypot(*c))))
    ends = (15, 30, 45, 60, 90)
    return str(next(i for i, e in enumerate(ends, 1) if a <= e + 1e-9))


def check(c=(4, 2)):
    a = round(abs(degrees(atan2(3, 3) - atan2(c[1], c[0]))), 9)
    return str(min(ceil(a / 15), 5))
