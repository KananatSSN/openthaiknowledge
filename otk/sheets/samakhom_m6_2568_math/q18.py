"""ข้อ 18 — the degree n has n² = n + 2, so n = 2, and matching gives P = x², P = −x² or P = 0: 100 + 100 + 0 = 200.

``x`` is the 10. ``check`` tries polynomials up to degree 3 with coefficients in halves."""
from fractions import Fraction
from itertools import product

PARAMS = {'x': 10}
ANSWER = 200
VARIANTS = [{'x': 1}, {'x': 7}, {'x': Fraction(1, 2)}]


def solve(x):
    total = 0
    for a in (1, -1):                                     # a³ = a; then 2a²b = b makes b = 0, and c = ab² + ab = 0
        total += abs(a * x * x)
    return total


def check(x):
    H = [k / 2 for k in range(-6, 7)]
    values = []
    for a, b, c, d in product(H, repeat=4):
        P = lambda t: ((a * t + b) * t + c) * t + d
        if all(P(P(t) - d) == t * t * P(t) for t in (1, -1, 2, -2, 3, -3, 0.5, 4, -4, 5)):
            values.append(abs(P(x)))
    return sum(values)
