"""ข้อ 26 — 1.4 × 0.75 = 1.05: a 5% profit, so ก is false; 25% profit needs a 10.7% cut, so ข is false; an 800-baht shirt sells for
840, so ค is false: all three wrong (option 4).

The answer is the option counting true statements. ``check`` prices a 100-baht shirt."""

from fractions import Fraction

PARAMS = {'mark': 40, 'off': 25, 'cost': 800}
ANSWER = 4
VARIANTS = [{'off': 30}, {'mark': 60, 'off': 25}, {'mark': 50, 'off': 30}]


def solve(mark=40, off=25, cost=800):
    m, o = Fraction(mark).limit_denominator(1000), Fraction(off).limit_denominator(1000)
    r = (1 + m / 100) * (1 - o / 100)
    a = r == Fraction(115, 100)
    b = (1 + m / 100) * Fraction(90, 100) == Fraction(125, 100)
    c = cost * r == 880
    k = a + b + c
    return {1: 1, 2: 2, 3: 3, 0: 4}[k]


def check(mark=40, off=25, cost=800):
    p = 100 * (1 + mark / 100) * (1 - off / 100)
    a = abs(p - 115) < 1e-9
    b = abs(100 * (1 + mark / 100) * 0.9 - 125) < 1e-9
    c = abs(cost * p / 100 - 880) < 1e-9
    k = sum([a, b, c])
    return 4 if k == 0 else k
