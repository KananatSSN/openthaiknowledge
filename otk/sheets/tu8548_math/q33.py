"""ข้อ 33 — with t = √(2x − 7) the radicands are ((t + 3)/2)² and ((t + 5)/2)², so t + 4 = 9, t = 5 and a = 16; with u = 7ˣ the
second equation is u⁴ − 56u³ + 344u² − 49 = 0, which u = 7 solves: b = 1 and a + b = 17.

The answer is a + b. ``check`` finds a by bisection and b by trying integers."""

from fractions import Fraction

PARAMS = {'rhs': 9}
ANSWER = 17
VARIANTS = [{'rhs': 7}, {'rhs': 11}, {'rhs': 14}]
TOL = 1e-6
NOTE = "Variants change the first equation's right side (it must exceed 4 + √... so t > 0); b stays 1."


def solve(rhs=9):
    t = rhs - 4
    a = Fraction(t * t + 7, 2)
    b = next(x for x in range(-5, 6) if 7 ** (4 * x) - 8 * 7 ** (3 * x + 1) + 8 * 7 ** (2 * x + 2) - 48 * 49 ** x - 49 == 0)
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(rhs=9):
    import math
    f = lambda x: math.sqrt((x + 1 + 3 * math.sqrt(2 * x - 7)) / 2) + math.sqrt((x + 9 + 5 * math.sqrt(2 * x - 7)) / 2) - rhs
    lo, hi = 3.5, 1e5
    for _ in range(300):
        m = (lo + hi) / 2
        if f(m) < 0:
            lo = m
        else:
            hi = m
    g = lambda x: 7.0 ** (4 * x) - 8 * 7.0 ** (3 * x + 1) + 8 * 7.0 ** (2 * x + 2) - 48 * 49.0 ** x - 49
    b = [x for x in range(-5, 6) if abs(g(x)) < 1e-6]
    v = lo + b[0]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
