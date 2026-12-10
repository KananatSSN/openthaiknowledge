"""ข้อ 1.17 — 3 3/7 − 2 4/5 − 6/35 = 120/35 − 98/35 − 6/35 = 16/35 hour.

The answer is the time in hours. ``check`` works in seconds."""

from fractions import Fraction

PARAMS = {'total': (3, 3, 7), 'eng': (2, 4, 5), 'math': (0, 6, 35)}
ANSWER = 16 / 35
VARIANTS = [{'total': (3, 4, 7)}, {'eng': (2, 1, 5)}, {'math': (0, 1, 35)}]
TOL = 1e-9


def solve(total=(3, 3, 7), eng=(2, 4, 5), math=(0, 6, 35)):
    m = lambda t: t[0] + Fraction(t[1], t[2])
    return float(m(total) - m(eng) - m(math))


def check(total=(3, 3, 7), eng=(2, 4, 5), math=(0, 6, 35)):
    sec = lambda t: (t[0] + t[1] / t[2]) * 3600
    return (sec(total) - sec(eng) - sec(math)) / 3600
