"""ข้อ 4 — The quotient is 1 + sin B cos B with tan B = 2, so 1 + 2/5 = 1.4.

``check`` uses the sides of a right triangle; t is the number under the 1 in tan A = 1/t."""
from math import hypot

PARAMS = {'t': 2}
ANSWER = 1.4
VARIANTS = [{'t': 3}]


def solve(t=2):
    return 1 + t / (1 + t * t)


def check(t=2):
    # BC = 1, CA = t
    ab = hypot(1, t)
    s, c = t / ab, 1 / ab
    return (s ** 3 - c ** 3) / (s - c)
