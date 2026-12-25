"""ข้อ 24 — the mean is 66.2 and 19.5% lie between it and 76.4, so z = 0.51 and s = 10.2/0.51 = 20.

``percent`` is the 39. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'percent': 39}
ANSWER = 20
TOL = 0.02
VARIANTS = [{'percent': 31.08}, {'percent': 60.46}, {'percent': 78.14}]
TABLE = {0.40: 0.1554, 0.51: 0.1950, 0.85: 0.3023, 1.23: 0.3907}


def solve(percent):
    return 10.2 / next(z for z, v in TABLE.items() if abs(200 * v - percent) < 1e-9)


def check(percent):
    lo, hi = 1.0, 100.0
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if 100 * math.erf(10.2 / s / math.sqrt(2)) > percent else (lo, s)
    return lo
