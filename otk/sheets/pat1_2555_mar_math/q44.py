"""ข้อ 44 — 70% of 30 is 21 people. 17 are below 39.5, and 4 of the 10 in 40–49 more: 39.5 + 10·4/10 = 43.5.

``freq`` are the 17, 10 and 3 and ``low`` is the percentage with grade C. ``check`` bisects the ogive."""
from fractions import Fraction

PARAMS = {'freq': (17, 10, 3), 'low': 70}
ANSWER = Fraction(87, 2)
VARIANTS = [{'low': 80}, {'low': 95}, {'freq': (10, 8, 2)}]
BOUNDS = (9.5, 39.5, 49.5, 59.5)


def solve(freq, low):
    need, i = Fraction(sum(freq) * low, 100), 0
    while need > freq[i]:
        need -= freq[i]
        i += 1
    start = Fraction(BOUNDS[i])
    return start + need / freq[i] * (Fraction(BOUNDS[i + 1]) - start)


def check(freq, low):
    below = lambda x: sum(f * min(1.0, max(0.0, (x - a) / (b - a))) for f, a, b in zip(freq, BOUNDS, BOUNDS[1:]))
    lo, hi = 9.5, 59.5
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if below(x) < sum(freq) * low / 100 else (lo, x)
    return round(lo, 9)
