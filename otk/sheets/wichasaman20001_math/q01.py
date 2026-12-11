"""ข้อ 1 — P(x) = 2(x + 1)(x + 2)(x + 3), and a + b + c = P(1) − 2 = 2 · 2 · 3 · 4 − 2 = 46.

The answer is a + b + c for P = k(x − r₁)(x − r₂)(x − r₃). ``check`` expands the product's coefficients."""

PARAMS = {'k': 2, 'roots': (-1, -2, -3)}
ANSWER = 46
VARIANTS = [{'k': 3}, {'roots': (1, 2, 3)}, {'k': -1, 'roots': (0, 4, -5)}]


def solve(k=2, roots=(-1, -2, -3)):
    p = k
    for r in roots:
        p *= 1 - r
    return p - k


def check(k=2, roots=(-1, -2, -3)):
    coeffs = [k]                                     # highest degree first
    for r in roots:
        coeffs = [c - r * prev for c, prev in zip(coeffs + [0], [0] + coeffs)]
    return sum(coeffs[1:])
