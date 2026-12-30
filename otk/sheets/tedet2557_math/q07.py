"""ข้อ 7 — 27 + 9 = 36. The answer is the option number.

``check`` measures the largest angle; o lists the squares of the sides."""
from math import acos, degrees, sqrt

PARAMS = {'o': ((4, 9, 25), (1, 9, 12), (8, 4, 32), (3, 4, 25), (27, 9, 36))}
ANSWER = 5
VARIANTS = [{'o': ((4, 9, 25), (27, 9, 36), (8, 4, 32), (3, 4, 25), (1, 9, 12))}]


def solve(o=((4, 9, 25), (1, 9, 12), (8, 4, 32), (3, 4, 25), (27, 9, 36))):
    return next(k for k, s in enumerate(o, 1) if 2 * max(s) == sum(s))


def check(o=((4, 9, 25), (1, 9, 12), (8, 4, 32), (3, 4, 25), (27, 9, 36))):
    ok = []
    for k, s in enumerate(o, 1):
        a, b, c = sorted(map(sqrt, s))
        if a + b > c and abs(degrees(acos((a * a + b * b - c * c) / (2 * a * b))) - 90) < 1e-6:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

