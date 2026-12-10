"""ข้อ 1.5 — ∛192 = 4∛3, ∛375 = 5∛3, ∛1029 = 7∛3, so the first part is −1/7; (3√5)² − (2√3)² = 33: total 230/7.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'c': (192, 375, 1029), 'p': (3, 5, 2, 3)}
ANSWER = 230 / 7
VARIANTS = [{'p': (2, 5, 2, 3)}, {'c': (24, 375, 1029)}, {'p': (3, 7, 1, 3)}]
TOL = 1e-9


def solve(c=(192, 375, 1029), p=(3, 5, 2, 3)):
    def cube_part(n):
        k = 1
        for m in range(1, 100):
            if n % (m ** 3) == 0:
                k = m
        return k, n // k ** 3
    (k1, r1), (k2, r2), (k3, r3) = (cube_part(x) for x in c)
    assert r1 == r2 == r3
    v = Fraction(k1 - k2, k3) + p[0] ** 2 * p[1] - p[2] ** 2 * p[3]
    return float(v)


def check(c=(192, 375, 1029), p=(3, 5, 2, 3)):
    cr = lambda n: n ** (1 / 3)
    return (cr(c[0]) - cr(c[1])) / cr(c[2]) + (p[0] * p[1] ** 0.5 - p[2] * p[3] ** 0.5) * (p[0] * p[1] ** 0.5 + p[2] * p[3] ** 0.5)
