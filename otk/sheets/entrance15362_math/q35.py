"""ข้อ 35 — the 78.81st percentile is z = 0.80 in both rooms, and the deviations are ca and ca + 5, so the gap is 0.8 · 5.

``check`` finds the two scores by halving the normal curve's area."""
from math import erf, sqrt

PARAMS = {'gap': 5, 'pr': 78.81}
ANSWER = 4
TOL = 1e-3
VARIANTS = [{'gap': 10}, {'pr': 75.80}]
_TABLE = {0.70: 0.2580, 0.80: 0.2881, 0.90: 0.3159}


def solve(gap=5, pr=78.81):
    z = next(z for z, a in _TABLE.items() if abs(a + 0.5 - pr / 100) < 1e-9)
    return z * gap


def check(gap=5, pr=78.81):
    def score(mean, s):
        lo, hi = mean - 9 * s, mean + 9 * s
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if (1 + erf((x - mean) / s / sqrt(2))) / 2 < pr / 100 else (lo, x)
        return lo
    a, c = 60, 0.2
    return score(a, a * (c + gap / a)) - score(a, a * c)
