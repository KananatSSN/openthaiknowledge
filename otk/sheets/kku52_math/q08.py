"""ข้อ 8 — group 2 had 10; after 4 have moved the 6 left pay 6000/6 = 1000 baht each.

The answer is the share. ``check`` tries every n."""

from fractions import Fraction

PARAMS = {'g2': 6000, 'moved': 2, 'extra': 150, 'more': 2}
ANSWER = 1000
VARIANTS = [{'more': 1}, {'extra': 250}, {'g2': 3000, 'extra': 125}]


def solve(g2=6000, moved=2, extra=150, more=2):
    import math
    n = (moved + math.sqrt(moved * moved + 4 * g2 * moved / extra)) / 2
    v = g2 / (round(n) - moved - more)
    return round(v) if v == int(v) else v


def check(g2=6000, moved=2, extra=150, more=2):
    for n in range(moved + 1, 1000):
        if g2 * n == g2 * (n - moved) + extra * n * (n - moved):
            v = Fraction(g2, n - moved - more)
            return int(v) if v.denominator == 1 else float(v)
    return None
