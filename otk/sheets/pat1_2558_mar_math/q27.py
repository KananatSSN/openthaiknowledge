"""ข้อ 27 — 18.41% below 55.5 is z = −0.9, so σ = 4.5/0.9 = 5; 64 is z = 0.8 and 50 − 28.81 = 21.19%.

Table, as printed: z 0.7, 0.8, 0.9, 1.0 with areas 0.2580, 0.2881, 0.3159, 0.3413. ``check`` uses the error function, so it
agrees to about 2 decimals."""
import math

PARAMS = {'median': 60, 'low': 55.5, 'below': 18.41, 'high': 64}
ANSWER = 21.19
TOL = 0.02
VARIANTS = [{'median': 50, 'low': 45.5, 'high': 53.5}, {'low': 55, 'below': 15.87, 'high': 64.5},
            {'low': 56.5, 'below': 24.2, 'high': 65}]
TABLE = {0.7: 0.2580, 0.8: 0.2881, 0.9: 0.3159, 1.0: 0.3413}


def solve(median, low, below, high):
    z = next(z for z, area in TABLE.items() if abs(0.5 - area - below / 100) < 1e-6)
    sd = (median - low) / z
    return 100 * (0.5 - TABLE[round((high - median) / sd, 6)])


def check(median, low, below, high):
    share = lambda x, sd: (1 + math.erf((x - median) / sd / math.sqrt(2))) / 2
    lo, hi = 0.01, 100.0
    for _ in range(80):
        sd = (lo + hi) / 2
        lo, hi = (sd, hi) if share(low, sd) < below / 100 else (lo, sd)
    return 100 * (1 - share(high, lo))
