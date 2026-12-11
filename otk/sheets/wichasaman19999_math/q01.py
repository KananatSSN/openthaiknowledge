"""ข้อ 1 — the cubic is x(x + 3)(x − 2), so f(−1) = (−1)(2)(−3) = 6.

The answer is f(x0) for the monic cubic with the given roots. ``solve`` multiplies the factors;
``check`` builds a, b, c by Vieta's formulas and evaluates the expanded cubic."""

PARAMS = {'roots': (-3, 0, 2), 'x0': -1}
ANSWER = 6
VARIANTS = [{'x0': 3}, {'roots': (-1, 1, 4)}, {'roots': (2, 5, -6), 'x0': 0}]


def solve(roots=(-3, 0, 2), x0=-1):
    p = 1
    for r in roots:
        p *= x0 - r
    return p


def check(roots=(-3, 0, 2), x0=-1):
    r1, r2, r3 = roots
    a, b, c = -(r1 + r2 + r3), r1 * r2 + r1 * r3 + r2 * r3, -r1 * r2 * r3
    return x0 ** 3 + a * x0 ** 2 + b * x0 + c
