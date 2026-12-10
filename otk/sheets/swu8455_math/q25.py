"""ข้อ 25 — of 40 pupils, 3 + 4 + 8 + 1 + 9 + 5 = 30 got A, B or C: 75%.

The answer is the percentage. The bars are read from the chart. ``check`` lists the pupils."""

from fractions import Fraction

PARAMS = {'c1': (3, 4, 8, 4, 2), 'c2': (1, 9, 5, 1, 3)}
ANSWER = 75
VARIANTS = [{'c1': (3, 4, 8, 4, 6)}, {'c2': (1, 9, 5, 5, 3)}, {'c1': (5, 4, 8, 2, 1)}]


def solve(c1=(3, 4, 8, 4, 2), c2=(1, 9, 5, 1, 3)):
    total = sum(c1) + sum(c2)
    good = sum(c1[:3]) + sum(c2[:3])
    v = Fraction(100 * good, total)
    return int(v) if v.denominator == 1 else float(v)


def check(c1=(3, 4, 8, 4, 2), c2=(1, 9, 5, 1, 3)):
    pupils = [g for counts in (c1, c2) for g, n in zip("ABCDE", counts) for _ in range(n)]
    v = 100 * sum(1 for g in pupils if g in "ABC") / len(pupils)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
