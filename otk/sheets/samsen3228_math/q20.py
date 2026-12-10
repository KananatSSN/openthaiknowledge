"""ข้อ 20 — 40 pupils; grades 1 or 0 belong to 4 + 2 + 1 + 3 = 10, so 30 qualify: 75%.

The answer is the percentage. The bars are read from the graph. Counts are for grades 4, 3, 2, 1, 0. ``check`` lists pupils."""

from fractions import Fraction

PARAMS = {'c1': (3, 4, 8, 4, 2), 'c2': (1, 9, 5, 1, 3)}
ANSWER = 75
VARIANTS = [{'c1': (3, 4, 8, 4, 6)}, {'c2': (1, 9, 5, 5, 3)}, {'c1': (5, 4, 8, 2, 1)}]


def solve(c1=(3, 4, 8, 4, 2), c2=(1, 9, 5, 1, 3)):
    total = sum(c1) + sum(c2)
    bad = c1[3] + c1[4] + c2[3] + c2[4]
    v = Fraction(100 * (total - bad), total)
    return int(v) if v.denominator == 1 else float(v)


def check(c1=(3, 4, 8, 4, 2), c2=(1, 9, 5, 1, 3)):
    pupils = [g for counts in (c1, c2) for g, n in zip((4, 3, 2, 1, 0), counts) for _ in range(n)]
    v = 100 * sum(1 for g in pupils if g >= 2) / len(pupils)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
