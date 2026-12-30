"""ข้อ 20 — A child and a woman together do as much as a man, so the three do as much as two men: 3 days.

``check`` tries the work of a child; n is the 6."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 3
VARIANTS = [{'n': 8}]


def solve(n=6):
    return n / 2


def check(n=6):
    out = set()
    man = Fraction(1, n)
    for k in range(1, 10):
        child = man * k / 10
        woman = 3 * child + man - 4 * child
        out.add(1 / (child + woman + man))
    return float(out.pop()) if len(out) == 1 else None

