"""ข้อ 21 — 210 − 5.5m = ±90 at 240/11 and 600/11 minutes.

``check`` measures both hands; h is the hour 7."""
from fractions import Fraction
from cmath import rect
from math import radians

PARAMS = {'h': 7}
ANSWER = 8
VARIANTS = [{'h': 4}]


def solve(h=7):
    times = [Fraction(n, 11) for n in (60, 120, 240, 300, 600)]
    return sum(k for k, t in enumerate(times, 1) if t in (Fraction(60 * h - 180, 11), Fraction(60 * h + 180, 11)))


def check(h=7):
    total = 0
    for k, n in enumerate((60, 120, 240, 300, 600), 1):
        t = n / 11
        short, long = rect(1, radians(30 * (h + t / 60))), rect(1, radians(6 * t))
        total += k * (abs((short * long.conjugate()).real) < 1e-9)
    return total

