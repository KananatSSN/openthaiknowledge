"""ข้อ 10 — (x + a) + (b − x) = 6 with a = b.

``check`` tries whole a and several x; s is the 6."""
from fractions import Fraction

PARAMS = {'s': 6}
ANSWER = 9
VARIANTS = [{'s': 10}]


def solve(s=6):
    return Fraction(s, 2) ** 2


def check(s=6):
    out = {a * a for a in range(1, 50) for x in range(-60, 60) if x + a > 0 and x - a < 0 and abs(x + a) + abs(x - a) == s}
    return out.pop() if len(out) == 1 else None

