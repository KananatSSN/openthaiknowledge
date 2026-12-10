"""ข้อ 2.4 — x³ + 9x² − 54x − 216 = (x − 6)(x + 3)(x + 12), so a − c = 6 − (−12) = 18.

The answer is a − c for the cubic's coefficients. ``solve`` tests integer divisors of the constant; ``check`` uses numpy roots."""

PARAMS = {'coef': (1, 9, -54, -216)}
ANSWER = 18
VARIANTS = [{'coef': (1, 0, -7, 6)}, {'coef': (1, -2, -5, 6)}, {'coef': (1, 6, 11, 6)}]
TOL = 1e-6


def solve(coef=(1, 9, -54, -216)):
    c3, c2, c1, c0 = coef
    roots = []
    for d in range(1, abs(c0) + 1):
        if c0 % d == 0:
            for r in (d, -d):
                if c3 * r ** 3 + c2 * r * r + c1 * r + c0 == 0:
                    roots.append(r)
    assert len(roots) == 3
    return max(roots) - min(roots)


def check(coef=(1, 9, -54, -216)):
    import numpy as np
    r = sorted(np.roots(coef).real)
    v = r[-1] - r[0]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
