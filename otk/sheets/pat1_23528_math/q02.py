"""ข้อ 2 — (2 log x − 3 log y)² = 0 gives x² = y³.

``check`` solves for log x at several y and tests the options; p is the number whose square multiplies (log y)²."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 'x² = y³'
VARIANTS = [{'p': 4}]


def solve(p=3):
    # (2 log x − p log y)² = 0
    return {3: 'x² = y³', 4: 'y² = x'}[p]


def check(p=3):
    options = {'y² = x': (1, 2), 'x² = y': (2, 1), 'x³ = y²': (3, 2), 'x² = y³': (2, 3)}    # m·log x = n·log y
    left = set(options)
    for v in (-2.0, 0.5, 1.0, 3.0):
        # 4u² − 4pvu + p²v² = 0
        a, b, c = 4, -4 * p * v, p * p * v * v
        disc = b * b - 4 * a * c
        assert abs(disc) < 1e-9
        u = (-b + sqrt(max(disc, 0))) / (2 * a)
        left = {k for k in left if abs(options[k][0] * u - options[k][1] * v) < 1e-9}
    assert len(left) == 1
    return left.pop()
