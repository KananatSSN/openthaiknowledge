"""ข้อ 19 — (x³ − y³)/(x² + xy + y²) = x − y sums to 0 round the cycle, so Σx³/Q = Σy³/Q = 9 and the target is 18·9 + 19·9 = 333.

The answer is the value. ``check`` scales a random triple to make the first sum 18 and evaluates the second."""

from fractions import Fraction

PARAMS = {'given': 18, 'p': 18, 'q': 19}
ANSWER = 333
VARIANTS = [{'given': 10}, {'p': 1, 'q': 2}, {'given': 4, 'p': 5, 'q': 7}]
TOL = 1e-6


def solve(given=18, p=18, q=19):
    v = Fraction(given, 2) * (p + q)
    return int(v) if v.denominator == 1 else float(v)


def check(given=18, p=18, q=19):
    Q = lambda a, b: a * a + a * b + b * b
    x, y, z = 1.3, 2.9, 0.7
    first = sum((a ** 3 + b ** 3) / Q(a, b) for a, b in ((x, y), (y, z), (z, x)))
    k = given / first
    x, y, z = x * k, y * k, z * k
    v = sum((p * a ** 3 + q * b ** 3) / Q(a, b) for a, b in ((x, y), (y, z), (z, x)))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
