"""ข้อ 1.21 — 750g − 250b = 15000 with g − b = 10 gives 500g = 12500: the girls averaged 25.

The answer is the girls' average. ``check`` tries averages."""

from fractions import Fraction

PARAMS = {'n': 1000, 'girls': 750, 'gap_total': 15000, 'gap_avg': 10}
ANSWER = 25
VARIANTS = [{'gap_total': 20000}, {'girls': 600, 'gap_total': 6000}, {'gap_avg': 20}]


def solve(n=1000, girls=750, gap_total=15000, gap_avg=10):
    b_n = n - girls
    g = Fraction(gap_total - b_n * gap_avg, girls - b_n)
    return int(g) if g.denominator == 1 else float(g)


def check(n=1000, girls=750, gap_total=15000, gap_avg=10):
    b_n = n - girls
    for i in range(0, 4000):
        g = Fraction(i, 4)
        if girls * g - b_n * (g - gap_avg) == gap_total:
            return int(g) if g.denominator == 1 else float(g)
    return None
