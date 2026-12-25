"""ข้อ 45 — 90% of 30 is 27 people, all of those below 49.5. s = x̄/3 and (49.5 − x̄)/s = 1.5 give 1.5x̄ = 49.5, x̄ = 33.

``cv`` is the 1/3 and ``z`` the 1.5. ``check`` finds the mean by bisection. The top of grade B comes from the same data as item 44."""
from fractions import Fraction

PARAMS = {'cv': Fraction(1, 3), 'z': Fraction(3, 2)}
ANSWER = 33
VARIANTS = [{'z': 2}, {'cv': Fraction(1, 10), 'z': 1}, {'cv': Fraction(1, 4), 'z': 4}]


def solve(cv, z):
    return Fraction(99, 2) / (1 + cv * z)


def check(cv, z):
    counts, need, top = ((9.5, 39.5, 17), (39.5, 49.5, 10), (49.5, 59.5, 3)), 27, None
    for a, b, f in counts:
        if need <= f:
            top = a + (b - a) * need / f
            break
        need -= f
    lo, hi = 1e-6, 1000.0
    for _ in range(100):
        mean = (lo + hi) / 2
        lo, hi = (mean, hi) if (top - mean) / (float(cv) * mean) > z else (lo, mean)
    return round(lo, 9)
