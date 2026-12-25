"""ข้อ 27 — 4 of 160 is 2.5%, z = 1.96, so σ = 24.5/1.96 = 12.5. 55 is z = −0.4 and 50 − 15.54 = 34.46.

Table, as printed: z 0.3, 0.4, 0.5, 1.0, 1.1, 1.96, 2.0 with areas 0.1179, 0.1554, 0.1915, 0.3413, 0.3643, 0.4750, 0.4773.
``check`` uses the error function, so it agrees to about 2 decimals."""
import math

PARAMS = {'n': 160, 'above': 4, 'mean': 60, 'high': 84.5, 'ask': 55}
ANSWER = 34.46
TOL = 0.02
VARIANTS = [{'ask': 53.75}, {'ask': 72.5}, {'n': 200, 'above': 5, 'mean': 50, 'high': 74.5, 'ask': 46.25}]
TABLE = {0.3: 0.1179, 0.4: 0.1554, 0.5: 0.1915, 1.0: 0.3413, 1.1: 0.3643, 1.96: 0.4750, 2.0: 0.4773}


def solve(n, above, mean, high, ask):
    z = next(z for z, area in TABLE.items() if abs(0.5 - area - above / n) < 1e-6)
    sd = (high - mean) / z
    t = (ask - mean) / sd
    return 100 * (0.5 + math.copysign(TABLE[round(abs(t), 4)], t))


def check(n, above, mean, high, ask):
    share = lambda x, sd: (1 + math.erf((x - mean) / sd / math.sqrt(2))) / 2
    lo, hi = 0.01, 100.0
    for _ in range(80):
        sd = (lo + hi) / 2
        lo, hi = (sd, hi) if 1 - share(high, sd) < above / n else (lo, sd)
    return 100 * share(ask, lo)
