"""ข้อ 22 — the long hand turns 6° and the short one ½° a minute, so the angle grows 5½° a minute: 2θ/11.

The answer is the factor of θ. The dial has ``hours`` = 12 hours. ``check`` turns the hands for θ = 30°."""
from fractions import Fraction

PARAMS = {'hours': 12}
ANSWER = Fraction(2, 11)
VARIANTS = [{'hours': 24}, {'hours': 10}, {'hours': 6}]


def solve(hours):
    return Fraction(hours, 6 * (hours - 1))


def check(hours):
    lo, hi = 0.0, 20.0
    for _ in range(100):
        t = (lo + hi) / 2
        long_hand, short_hand = 360 * t / 60, 360 * t / (60 * hours)
        lo, hi = (t, hi) if long_hand - short_hand < 30 else (lo, t)
    return lo / 30
