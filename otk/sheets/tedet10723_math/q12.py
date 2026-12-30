"""ข้อ 12 — a < 0 and 3b = 5a; with a − 2b = 7 this gives a = −3 and b = −5.

``check`` searches the integers; c is the 7."""
from fractions import Fraction

PARAMS = {'c': 7}
ANSWER = 15
VARIANTS = [{'c': 14}]


def solve(c=7):
    a = Fraction(-3 * c, 7)
    return a * a * 5 / 3


def check(c=7):
    ok = [a * b for a in range(-60, 0) for b in range(-60, 61) if a - 2 * b == c and 3 * a + 2 * a - 3 * b == 0]
    return ok[0] if len(ok) == 1 else None

