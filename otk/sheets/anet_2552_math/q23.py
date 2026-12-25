"""ข้อ 23 — the mean is 74.4 and 86 has z = 1.16, so s = 10. 54 has z = −2.04: 50 − 47.93 = 2.07%.

``x`` is the 54. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'x': 54}
ANSWER = 2.07
TOL = 0.02
VARIANTS = [{'x': 64.4}, {'x': 43.5}, {'x': 62.8}]
TABLE = {1.0: 0.3413, 1.16: 0.3770, 2.04: 0.4793, 3.09: 0.4990}


def solve(x):
    s = (86 - 74.4) / next(z for z, v in TABLE.items() if abs(v - (0.5 - 0.123)) < 1e-9)
    return 50 - 100 * TABLE[round((74.4 - x) / s, 2)]


def check(x):
    above = lambda z: 50 * (1 - math.erf(z / math.sqrt(2)))
    lo, hi = 0.0, 5.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if above(z) > 12.3 else (lo, z)
    return above((74.4 - x) * lo / (86 - 74.4))
