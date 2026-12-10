"""ข้อ 11 — g(t) = (a + t)(b + t + 1)(c + t + 2) is a monic cubic with g(1), g(4), g(7) = 99, 123, 147 on a line, so g(t) = 75 + 8t +
(t − 1)(t − 4)(t − 7) and g(10) = 171 + 162 = 333.

The answer is g(10). ``check`` fits the cubic's other coefficients with numpy."""

from fractions import Fraction

PARAMS = {'vals': (99, 123, 147)}
ANSWER = 333
VARIANTS = [{'vals': (99, 120, 150)}, {'vals': (10, 20, 50)}, {'vals': (0, 0, 0)}]
TOL = 1e-6


def solve(vals=(99, 123, 147)):
    t = (1, 4, 7)
    def lag(x):
        tot = Fraction(0)
        for i in range(3):
            term = Fraction(vals[i])
            for j in range(3):
                if j != i:
                    term *= Fraction(x - t[j], t[i] - t[j])
            tot += term
        return tot
    v = lag(10) + (10 - 1) * (10 - 4) * (10 - 7)
    return int(v) if v.denominator == 1 else float(v)


def check(vals=(99, 123, 147)):
    import numpy as np
    t = np.array([1.0, 4.0, 7.0])
    M = np.stack([t * t, t, np.ones(3)], axis=1)
    p, q, r = np.linalg.solve(M, np.array(vals, float) - t ** 3)
    v = float(1000 + p * 100 + q * 10 + r)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
