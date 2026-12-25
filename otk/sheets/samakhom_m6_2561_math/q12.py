"""ข้อ 12 — f(−3) = 4/2 = 2, and the limit is f′(−3) − 1 = 4, so f′(−3) = 5: g′(−3) = 2 − 15 = −13.

``k`` is the 4 on top and ``v`` the limit. ``check`` takes a line for f and reads the slope from values near −3."""
from fractions import Fraction

PARAMS = {'k': 4, 'v': 4}
ANSWER = -13
VARIANTS = [{'v': 0}, {'k': 8, 'v': 1}, {'k': -2, 'v': 3}]


def solve(k, v):
    return Fraction(k, 2) - 3 * (v + Fraction(k, 4))


def check(k, v):
    def limit(level, slope):
        h = Fraction(1, 10 ** 6)
        part = lambda x: (level + slope * (x + 3)) / (x + 3) + k / (x * x + 4 * x + 3)
        return part(-3 + h), part(-3 - h)
    # the two sides agree only for one level
    gap = lambda level: limit(level, 0)[0] - limit(level, 0)[1]
    level = -gap(Fraction(0)) / (gap(Fraction(1)) - gap(Fraction(0)))
    slope = v - sum(limit(level, 0)) / 2
    return float(level - 3 * slope)
