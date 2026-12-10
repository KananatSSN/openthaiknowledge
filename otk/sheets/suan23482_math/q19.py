"""ข้อ 19 — C pays 120,000 = 60% of the tag (tag 200,000) and 120% of B's cost (100,000), which is A's price at 100% profit on a cost of
50,000: the tag is 150,000 above A's cost.

The answer is tag − A's cost. ``check`` tries A's cost."""

from fractions import Fraction

PARAMS = {'c': 120000, 'pa': 100, 'off': 40, 'pb': 20}
ANSWER = 150000
VARIANTS = [{'c': 90000}, {'off': 25}, {'pa': 25}]


def solve(c=120000, pa=100, off=40, pb=20):
    tag = Fraction(c * 100, 100 - off)
    b_cost = Fraction(c * 100, 100 + pb)
    a_cost = b_cost * 100 / (100 + pa)
    v = tag - a_cost
    return int(v) if v.denominator == 1 else float(v)


def check(c=120000, pa=100, off=40, pb=20):
    for a in range(1, c):
        b = a * (100 + pa) / 100
        if abs(b * (100 + pb) / 100 - c) < 1e-6:
            tag = c / (1 - off / 100)
            v = tag - a
            return int(round(v)) if abs(v - round(v)) < 1e-6 else v
    return None
