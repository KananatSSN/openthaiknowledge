"""ข้อ 35 — 0.9773 below 74 is z = 2 and 0.0668 below 53 is z = −1.5, so 3.5σ = 21, σ = 6 and the mean is 62.

Table, as printed: z 0.5, 1, 1.5, 2, 2.5 with areas 0.1915, 0.3413, 0.4332, 0.4773, 0.4938. ``check`` inverts the normal
curve through the error function, so it agrees to about 3 decimals."""
import math

PARAMS = {'hi': 74, 'below_hi': 0.9773, 'lo': 53, 'below_lo': 0.0668}
ANSWER = 62
TOL = 1e-3
VARIANTS = [{'hi': 80, 'below_hi': 0.8413}, {'below_lo': 0.3085}, {'hi': 60, 'below_hi': 0.6915, 'lo': 40}]
TABLE = {0.1915: 0.5, 0.3413: 1, 0.4332: 1.5, 0.4773: 2, 0.4938: 2.5}


def solve(hi, below_hi, lo, below_lo):
    z = lambda p: TABLE[round(abs(p - 0.5), 4)] * (1 if p > 0.5 else -1)
    u, v = z(below_hi), z(below_lo)
    return hi - u * (hi - lo) / (u - v)


def check(hi, below_hi, lo, below_lo):
    def z(p):
        a, b = -6.0, 6.0
        for _ in range(80):
            m = (a + b) / 2
            a, b = (m, b) if (1 + math.erf(m / math.sqrt(2))) / 2 < p else (a, m)
        return a
    u, v = z(below_hi), z(below_lo)
    return (lo * u - hi * v) / (u - v)
