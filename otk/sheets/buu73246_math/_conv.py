"""Numeric evidence for series and sequence questions, used by the checks.

``far`` evaluates a sequence at n = 10⁹; ``ratio`` and ``root`` evaluate |a_{n+1}/aₙ| and |aₙ|^{1/n} from a log-term
(ln|aₙ|, so factorials and powers do not overflow) at large n; ``integral_growth`` integrates f from 1 to 10³, 10⁶, 10¹²
by Gauss pieces and reports the last two increments (bounded growth shrinks them toward 0); ``taylor`` takes Taylor
coefficients of an analytic f by the Cauchy integral (a DFT on a circle).
"""

import cmath
import math

from otk.sheets._shared.calculus import gauss


def far(a, n=10 ** 9):
    return a(n)


def ratio(log_a, n=10 ** 8):
    return math.exp(log_a(n + 1) - log_a(n))


def root(log_a, n=10 ** 6):
    return math.exp(log_a(n) / n)


def integral_growth(f, start=1.0):
    def integral(r):
        total, lo = 0.0, start
        while lo < r:
            hi = min(r, lo * 4)
            total += gauss(f, lo, hi, 32)
            lo = hi
        return total

    values = [integral(10.0 ** p) for p in (3, 6, 12)]
    return values[1] - values[0], values[2] - values[1]


def taylor(f, center, count, rho=0.5, m=64):
    out = []
    samples = [f(center + rho * cmath.exp(2j * math.pi * j / m)) for j in range(m)]
    for k in range(count):
        c = sum(v * cmath.exp(-2j * math.pi * j * k / m) for j, v in enumerate(samples)) / m / rho ** k
        out.append(c.real)
    return tuple(out)
