"""ข้อ 7 — the quotient is (x − 2)(x − 3) for x ≠ −2, −3. So a = 3, and −2 is the largest negative number outside S: 9 − 4 = 5.

``p`` and ``q`` are the 2 and 3. ``check`` tests halves."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3}
ANSWER = 5
VARIANTS = [{'p': 1, 'q': 2}, {'q': 5}, {'p': 1, 'q': 4}]


def solve(p, q):
    return q * q - p * p


def check(p, q):
    X = [Fraction(k, 2) for k in range(-40, 41)]

    def inside(x):
        bottom = x * x + (p + q) * x + p * q
        return bottom != 0 and (x ** 4 - (p * p + q * q) * x * x + p * p * q * q) / bottom >= 0
    # for p = 2 the stem asks for S ∩ (2, ∞), in general (p, ∞)
    return min(x for x in X if x > p and inside(x)) ** 2 - max(x for x in X if x < 0 and not inside(x)) ** 2
