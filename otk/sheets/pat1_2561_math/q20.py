"""ข้อ 20 — 0.3085 above 17 means z = 0.5; 0.5328 = 0.1915 + 0.3413 between 14 and 17 puts 14 at z = −1.
So σ = 2, μ = 16 and the coefficient of variation is 0.125.

Table, as printed: z 0.35, 0.5, 0.85, 1.00, 1.20 with areas 0.1368, 0.1915, 0.3023, 0.3413, 0.3849.
``check`` ignores the table and inverts the normal curve (error function) by bisection, so it agrees to 3 decimals."""
import math
from fractions import Fraction

PARAMS = {'hi': 17, 'lo': 14, 'above': 0.3085, 'between': 0.5328}
ANSWER = Fraction(1, 8)
TOL = 2e-3
VARIANTS = [{'above': 0.1151, 'between': 0.7262}, {'above': 0.1587, 'between': 0.6436}, {'hi': 60, 'lo': 45, 'between': 0.3283}]
TABLE = {0.1368: Fraction(7, 20), 0.1915: Fraction(1, 2), 0.3023: Fraction(17, 20), 0.3413: Fraction(1), 0.3849: Fraction(6, 5)}


def solve(hi, lo, above, between):
    right = round(0.5 - above, 4)
    z_hi, z_lo = TABLE[right], -TABLE[round(between - right, 4)]
    sigma = (hi - lo) / (z_hi - z_lo)
    return sigma / (hi - z_hi * sigma)


def check(hi, lo, above, between):
    phi = lambda z: (1 + math.erf(z / math.sqrt(2))) / 2

    def inverse(p):
        a, b = -6.0, 6.0
        for _ in range(80):
            m = (a + b) / 2
            a, b = (m, b) if phi(m) < p else (a, m)
        return a
    z_hi, z_lo = inverse(1 - above), inverse(1 - above - between)
    sigma = (hi - lo) / (z_hi - z_lo)
    return sigma / (hi - z_hi * sigma)
