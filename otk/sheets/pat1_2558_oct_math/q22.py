"""ข้อ 22 — 15.87% above 85 is z = 1 and σ = 0.25x̄, so 1.25x̄ = 85, x̄ = 68, σ = 17. 47.6 is z = −1.2: 50 − 38.49 = 11.51.

Table, as printed: z 0.4, 0.9, 1.0, 1.1, 1.2, 1.3 with areas 0.1554, 0.3159, 0.3413, 0.3643, 0.3849, 0.4032. ``check`` uses
the error function, so it agrees to about 2 decimals."""
import math

PARAMS = {'cv': 0.25, 'above': 15.87, 'high': 85, 'ask': 47.6}
ANSWER = 11.51
TOL = 0.02
VARIANTS = [{'ask': 49.3}, {'ask': 83.3}, {'cv': 0.2, 'high': 60, 'ask': 37}]
TABLE = {0.4: 0.1554, 0.9: 0.3159, 1.0: 0.3413, 1.1: 0.3643, 1.2: 0.3849, 1.3: 0.4032}


def solve(cv, above, high, ask):
    z = next(z for z, area in TABLE.items() if abs(0.5 - area - above / 100) < 1e-6)
    mean = high / (1 + z * cv)
    t = (ask - mean) / (cv * mean)
    return 100 * (0.5 + math.copysign(TABLE[round(abs(t), 6)], t))


def check(cv, above, high, ask):
    share = lambda x, mean: (1 + math.erf((x - mean) / (cv * mean) / math.sqrt(2))) / 2
    lo, hi = 1.0, float(high)
    for _ in range(80):
        mean = (lo + hi) / 2
        lo, hi = (mean, hi) if 1 - share(high, mean) < above / 100 else (lo, mean)
    return 100 * share(ask, lo)
