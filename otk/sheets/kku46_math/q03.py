"""ข้อ 3 — |x² + x − 6| ≤ |x² − 3x + 2| is |x − 2||x + 3| ≤ |x − 2||x − 1|: x = 2, or |x + 3| ≤ |x − 1|, i.e. x ≤ −1.

The answer is (the end of the ray x ≤ e, the isolated point). ``solve`` factors; ``check`` scans exact values."""

from fractions import Fraction

PARAMS = {'a': -3, 'b': 1, 'common': 2}
ANSWER = (-1, 2)
VARIANTS = [{'a': -5}, {'common': 4}, {'a': -7, 'b': 3, 'common': 5}]


def solve(a=-3, b=1, common=2):
    e = Fraction(a + b, 2)
    return (int(e) if e.denominator == 1 else float(e), common)


def check(a=-3, b=1, common=2):
    xs = [Fraction(k, 8) for k in range(-200, 201)]
    ok = [x for x in xs if abs((x - common) * (x - a)) <= abs((x - common) * (x - b))]
    iso = [x for x in ok if x + Fraction(1, 8) not in ok and x - Fraction(1, 8) not in ok]
    e = max(x for x in ok if x not in iso)
    return (int(e) if e.denominator == 1 else float(e), int(iso[0]))
