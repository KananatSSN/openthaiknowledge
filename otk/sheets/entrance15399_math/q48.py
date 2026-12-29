"""ข้อ 48 — Means √(11 − 2) = 3 and √(19 − 3) = 4; V = √2/3 = 0.47 and √3/4 = 0.43.

``check`` bisects for the means and squares the ratios."""
from math import sqrt

PARAMS = {'v2': 3}                              # the second variance
ANSWER = '2'
VARIANTS = [{'v2': 14}]
_O = {(True, True): '1', (False, True): '2', (True, False): '3', (False, False): '4'}


def solve(v2=3):
    a, b = sqrt(11 - 2), sqrt(19 - v2)
    return _O[a > b, sqrt(2) / a > sqrt(v2) / b]


def check(v2=3):
    def mean(total, v):                         # Σx² = 5(v + mean²)
        lo, hi = 0.0, 50.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if 5 * (v + m * m) < total else (lo, m)
        return lo
    a, b = mean(55, 2), mean(95, v2)
    return _O[a > b, 2 * b * b > v2 * a * a]
