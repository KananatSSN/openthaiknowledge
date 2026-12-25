"""ข้อ 19 — 145 and 165 have z = ∓1, so the mean is 155, s = 10 and s/mean = 2/31.

``above`` is the 84.13% above ``lo``; 100 less that is above ``hi``. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math
from fractions import Fraction

PARAMS = {'lo': 145, 'hi': 165, 'above': 84.13}
ANSWER = Fraction(2, 31)
TOL = 1e-4
VARIANTS = [{'lo': 140, 'hi': 180}, {'above': 86.86}, {'lo': 150, 'above': 87.29}]
TABLE = {1.0: 0.3413, 1.12: 0.3686, 1.14: 0.3729, 1.16: 0.377}


def solve(lo, hi, above):
    z = next(k for k, v in TABLE.items() if abs(50 + 100 * v - above) < 1e-9)
    return (hi - lo) / (2 * z) / ((lo + hi) / 2)


def check(lo, hi, above):
    a, b = 0.0, 5.0
    for _ in range(100):
        z = (a + b) / 2
        a, b = (z, b) if 50 * (1 + math.erf(z / math.sqrt(2))) < above else (a, z)
    # mean − z·s = lo and mean + z·s = hi
    s = (hi - lo) / (2 * a)
    return s / (lo + a * s)
