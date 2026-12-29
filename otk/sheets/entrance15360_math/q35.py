"""ข้อ 35 — the vectors lie on the unit circle, from (1, 0) almost to (0, 1); the first chord is 1 and the rest add about 0.513.

``check`` uses the chord 2 sin(half the angle between them)."""
from math import acos, hypot, sin, sqrt

PARAMS = {'last': 99}
ANSWER = 1.5133042384792432
VARIANTS = [{'last': 1}, {'last': 9}]
TOL = 1e-6


def solve(last=99):
    def v(n):
        return 1 / n, sqrt(1 - 1 / n ** 2)
    return sum(hypot(v(n + 1)[0] - v(n)[0], v(n + 1)[1] - v(n)[1]) for n in range(1, last + 1))


def check(last=99):
    return sum(2 * sin((acos(1 / (n + 1)) - acos(1 / n)) / 2) for n in range(1, last + 1))
