"""ข้อ 45 — f(x) = ((x − 1)/(x + 1))² and 4 + 2√3 = (1 + √3)², so x = −(2 + √3)/√3 and the value is 2 + √3 ≈ 3.73.

This x is below −1, against the printed x ≥ 1 (there f < 1, so no value exists); ``check`` bisects on x < −1."""
from math import sqrt

PARAMS = {'r': 3}
ANSWER = 3.73
VARIANTS = [{'r': 2}]


def solve(r=3):
    return round(2 + sqrt(r), 2)


def check(r=3):
    target = 1 + r + 2 * sqrt(r)
    lo, hi = -1000.0, -1.0 - 1e-9
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if ((x * x - 3 * x + 2) / (x * x - x - 2)) ** 2 < target else (lo, x)
    return round(-sqrt(r) * lo, 2)
