"""ข้อ 24 — 34.13% between 45 and 54 is z = 1, σ = 9. P₃₃ has area 0.17, z = −0.44: 45 − 3.96 = 41.04, and 41.04·5/3 = 68.40.

Table, as printed: z 0.33, 0.36, 0.41, 0.44, 0.50, 1.0 with areas 0.1293, 0.1406, 0.1591, 0.1700, 0.1915, 0.3413. The choices
print the score with a % sign (the test is out of 100). ``check`` uses the error function, so it agrees to about 2 decimals."""
import math
from fractions import Fraction

PARAMS = {'median': 45, 'high': 54, 'pct': 33, 'times': Fraction(5, 3)}
ANSWER = 68.4
TOL = 0.05
VARIANTS = [{'pct': 30.85}, {'pct': 37.07, 'times': 1}, {'median': 60, 'high': 65, 'pct': 34.09}]
TABLE = {0.33: 0.1293, 0.36: 0.1406, 0.41: 0.1591, 0.44: 0.1700, 0.50: 0.1915, 1.0: 0.3413}


def solve(median, high, pct, times):
    z = next(z for z, area in TABLE.items() if abs(0.5 - pct / 100 - area) < 1e-6)
    return times * (median - z * (high - median))


def check(median, high, pct, times):
    def score(share, sd):
        lo, hi = median - 10 * sd, median + 10 * sd
        for _ in range(80):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if (1 + math.erf((x - median) / sd / math.sqrt(2))) / 2 < share else (lo, x)
        return lo
    lo, hi = 0.01, 100.0
    for _ in range(80):
        sd = (lo + hi) / 2
        lo, hi = (sd, hi) if math.erf((high - median) / sd / math.sqrt(2)) / 2 > 0.3413 else (lo, sd)
    return times * score(pct / 100, lo)
