"""ข้อ 15 — a < 0 < b: the slope a − b and the intercept ab are negative. The answer is the option number.

``check`` takes numbers for a and b; o lists the signs of the slope and the intercept in the options."""
from math import isqrt

PARAMS = {'o': ((1, 1), (-1, 1), (0, 1), (-1, -1), (1, -1))}
ANSWER = 4
VARIANTS = [{'o': ((1, 1), (-1, -1), (0, 1), (-1, 1), (1, -1))}]


def solve(o=((1, 1), (-1, 1), (0, 1), (-1, -1), (1, -1))):
    return o.index((-1, -1)) + 1


def check(o=((1, 1), (-1, 1), (0, 1), (-1, -1), (1, -1))):
    sign = lambda x: (x > 0) - (x < 0)
    seen = {(sign(a - b), sign(a * b)) for a in range(-5, 6) for b in range(-5, 6) if a and b and isqrt(a * a) == -a and isqrt(b * b) == b}
    return o.index(seen.pop()) + 1 if len(seen) == 1 else None

