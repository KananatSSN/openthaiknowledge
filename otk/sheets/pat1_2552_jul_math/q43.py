"""ข้อ 43 — 50 − 13.14 = 36.86% gives z = 1.12 for x, so y has z = 1.10: 50 + 36.43 = 86.43%.

``above`` and ``gap`` are the 13.14% and 0.02. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'above': 13.14, 'gap': 0.02}
ANSWER = 86.43
TOL = 0.05
VARIANTS = [{'above': 12.3}, {'above': 12.3, 'gap': 0.04}, {'above': 12.71}]
TABLE = {1.0: 0.3413, 1.1: 0.3643, 1.12: 0.3686, 1.14: 0.3729, 1.16: 0.377}


def solve(above, gap):
    z = next(k for k, v in TABLE.items() if abs(v - (0.5 - above / 100)) < 1e-9)
    return 50 + 100 * TABLE[round(z - gap, 2)]


def check(above, gap):
    under = lambda z: 50 * (1 + math.erf(z / math.sqrt(2)))
    lo, hi = 0.0, 5.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if under(z) < 100 - above else (lo, z)
    return under(lo - gap)
