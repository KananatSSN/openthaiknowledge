"""ข้อ 23 — running opposite ways at v and 3v they meet every 400/(4v); at the 10th meeting Kung has run 3/4 of 10 laps: 3000 m.

The answer is Kung's distance. ``check`` steps time in small exact intervals."""

from fractions import Fraction

PARAMS = {'lap': 400, 'k': 3, 'meet': 10}
ANSWER = 3000
VARIANTS = [{'k': 4}, {'meet': 7}, {'lap': 300}]


def solve(lap=400, k=3, meet=10):
    v = Fraction(lap * meet * k, k + 1)
    return int(v) if v.denominator == 1 else float(v)


def check(lap=400, k=3, meet=10):
    t, n, v = Fraction(0), 0, 1
    dt = Fraction(lap, (k + 1) * v * 8)
    while n < meet:
        t += dt
        if (k * v * t + v * t) % lap == 0:
            n += 1
    d = k * v * t
    return int(d) if d.denominator == 1 else float(d)
