"""ข้อ 15 — One bee is 1 − 1/5 − 1/3 − 2/5 of the swarm.

``check`` tries the swarms; r is the bee left."""
from fractions import Fraction

PARAMS = {'r': 1}
ANSWER = 15
VARIANTS = [{'r': 2}]


def solve(r=1):
    a, b = Fraction(1, 5), Fraction(1, 3)
    return r / (1 - a - b - 3 * (b - a))


def check(r=1):
    return next(n for n in range(15, 1000, 15) if n - n // 5 - n // 3 - 3 * (n // 3 - n // 5) == r)

