"""ข้อ 29 — f′ = (x − 2)³(x + 1)²·x(8x − 10), which changes sign at 0, 5/4 and 2 but not at −1.

``e`` holds the powers 4, 3 and 1. ``solve`` uses the quadratic that is left; ``check`` multiplies out and looks for sign changes of f′."""
import math
from fractions import Fraction

PARAMS = {'e': (4, 3, 1)}
ANSWER = (0, Fraction(5, 4), 2)
VARIANTS = [{'e': (2, 3, 1)}, {'e': (4, 2, 1)}, {'e': (3, 1, 2)}]


def solve(e):
    p, q, r = e
    a, b, c = p + q + r, -3 * q - r, -p + 2 * q - 2 * r   # p(x² − 1) + q(x − 2)(x − 1) + r(x − 2)(x + 1)
    d = math.sqrt(b * b - 4 * a * c)
    even = [x for x, k in zip((2, -1, 1), e) if k % 2 == 0]
    return tuple(sorted([(-b - d) / (2 * a), (-b + d) / (2 * a)] + even))


def check(e):
    poly = [1]
    for root, k in zip((2, -1, 1), e):
        for _ in range(k):
            poly = [u - root * v for u, v in zip([0] + poly, poly + [0])]
    # poly runs from the constant up
    slope = lambda x: sum(i * c * x ** (i - 1) for i, c in enumerate(poly) if i)
    X = [Fraction(j, 101) + Fraction(1, 1009) for j in range(-303, 404)]
    out = []
    for a, b in zip(X, X[1:]):
        if slope(a) * slope(b) < 0:
            left = slope(a) > 0
            for _ in range(24):
                m = (a + b) / 2
                a, b = (m, b) if (slope(m) > 0) == left else (a, m)
            out.append(float(a))
    return tuple(out)
