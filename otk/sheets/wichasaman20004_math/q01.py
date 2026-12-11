"""ข้อ 1 — a < 0 makes b = 3|a| = −3a; b − a = −4a = 12 gives a = −3, b = 9 and a + 2b = 15.

The answer is a + 2b for b = k|a|, b − a = d, a < 0. ``check`` searches a on a grid of fractions."""

from fractions import Fraction

PARAMS = {'k': 3, 'd': 12}
ANSWER = 15
VARIANTS = [{'d': 20}, {'k': 2, 'd': 9}, {'k': 5, 'd': 4}]


def solve(k=3, d=12):
    a = Fraction(-d, k + 1)
    return a + 2 * (-k * a)


def check(k=3, d=12):
    hits = [a + 2 * k * abs(a) for a in (Fraction(-n, 12) for n in range(1, 2000)) if k * abs(a) - a == d]
    return hits[0] if len(hits) == 1 else None
