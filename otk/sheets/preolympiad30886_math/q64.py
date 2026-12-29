"""ข้อ 64 — Through (3, 0) and (0, 5): 5x + 3y = 15, written twice in ค.

Intercepts p and q; the answer is the coefficients (A, B) of Ax + By = 15 in lowest form with A > 0.
``check`` tests the printed options, or the general line, at the two points."""
import math

PARAMS = {'p': 3, 'q': 5}
ANSWER = (5, 3)
VARIANTS = [{'p': 5, 'q': 3}, {'p': -5, 'q': 3}, {'p': -3, 'q': 5}]


def solve(p=3, q=5):
    s = 1 if q > 0 else -1
    g = math.gcd(p, q)
    return (s * q // g, s * p // g)


def check(p=3, q=5):
    options = ((3, 5, -15), (3, -5, 15), (5, 3, -15), (5, -3, 15))
    return next((a, b) for a, b, c in options if a * p + c == 0 and b * q + c == 0)
