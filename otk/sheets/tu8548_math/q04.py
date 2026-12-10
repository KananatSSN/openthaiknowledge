"""ข้อ 4 — e₁ = 4, e₂ = 1, e₃ = −6; the squares have Σ = 14, Σpairs = 49 and product 36, so m = −14, n = 49, p = 36 and 2m + n + p = 57.

The answer is 2m + n + p. ``check`` squares numpy's roots."""

PARAMS = {'coef': (-4, 1, 6)}
ANSWER = 57
VARIANTS = [{'coef': (-6, 11, -6)}, {'coef': (-4, 1, 7)}, {'coef': (0, -7, 6)}]
TOL = 1e-6


def solve(coef=(-4, 1, 6)):
    e1, e2, e3 = -coef[0], coef[1], -coef[2]
    s1 = e1 * e1 - 2 * e2
    s2 = e2 * e2 - 2 * e1 * e3
    s3 = e3 * e3
    return 2 * (-s1) + s2 + s3


def check(coef=(-4, 1, 6)):
    import numpy as np
    r = np.roots([1, *coef]) ** 2
    m = -np.sum(r)
    n = r[0] * r[1] + r[1] * r[2] + r[2] * r[0]
    p = np.prod(r)
    v = float(np.real(2 * m + n + p))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
