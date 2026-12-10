"""ข้อ 18 — a common root t satisfies (m − n)t = −1, so t = 1/k with k = n − m an integer, and m = 65k − 1/k⁴ forces k = ±1: (64, 65) and
(−66, −67).

The answer is the sorted tuple of (m, n) for constants c₁ = 65, c₂ = c₁ + 1. ``check`` takes real roots of x⁵ + mx − c₁ for each m."""

from fractions import Fraction

PARAMS = {'c1': 65}
ANSWER = ((-66, -67), (64, 65))
VARIANTS = [{'c1': 10}, {'c1': 100}, {'c1': 3}]


def solve(c1=65):
    out = []
    for k in (1, -1):
        t = Fraction(1, k)
        m = (c1 - t ** 5) / t
        n = m + k
        out.append((int(m), int(n)))
    return tuple(sorted(out))


def check(c1=65):
    import numpy as np
    out = set()
    for m in range(-3 * c1 - 10, 3 * c1 + 10):
        for t in np.roots([1, 0, 0, 0, m, -c1]):
            if abs(t.imag) > 1e-9 or abs(t.real) < 1e-12:
                continue
            t = t.real
            n = ((c1 + 1) - t ** 5) / t
            if abs(n - round(n)) < 1e-6:
                out.add((m, int(round(n))))
    return tuple(sorted(out))
