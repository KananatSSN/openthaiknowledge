"""ข้อ 16 — y″ + y′/x − (k/x²)y = 0 (k = 2), Cauchy–Euler: r(r − 1) + r − k = r² − k, roots ±√k: y = C₁x^{√2} + C₂x^{−√2}.

The answer is the sorted roots (−√2, √2). ``check`` integrates with RK4 and reads the exponents off samples in ln x
(``_euler``).
"""

import math

from ._euler import exponents

PARAMS = {"k": 2.0}
ANSWER = (-math.sqrt(2), math.sqrt(2))
VARIANTS = [{"k": 4.0}, {"k": 0.5}, {"k": 9.0}]
TOL = 1e-6


def solve(k=2.0):
    return (-math.sqrt(k), math.sqrt(k))


def check(k=2.0):
    return tuple(sorted(z.real for z in exponents(1.0, -k)))
