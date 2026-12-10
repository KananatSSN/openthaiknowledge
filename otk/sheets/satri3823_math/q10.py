"""ข้อ 10 — 308 in the ratio 7 : 4 is 196 and 112: 84 more men.

The answer is the difference. ``check`` shares out by units."""

from fractions import Fraction

PARAMS = {'n': 308, 'r': (7, 4)}
ANSWER = 84
VARIANTS = [{'n': 440}, {'r': (5, 6)}, {'n': 300, 'r': (3, 2)}]


def solve(n=308, r=(7, 4)):
    v = Fraction(n * abs(r[0] - r[1]), sum(r))
    return int(v) if v.denominator == 1 else float(v)


def check(n=308, r=(7, 4)):
    u = next(u for u in range(1, n + 1) if u * sum(r) == n)
    return abs(u * r[0] - u * r[1])
