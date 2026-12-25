"""ข้อ 46 — 9.48% above ก. is the area 0.4052, z = 1.31; 10.64% below ข. is 0.3936, z = −1.24. 2.55σ = 51, σ = 20.

Table, as printed: z 0.24, 0.27, 1.24, 1.31 with areas 0.0948, 0.1064, 0.3936, 0.4052. ``above`` and ``below`` are the
percentages and ``gap`` the 51. ``check`` uses the error function, so it agrees to about 2 decimals."""
import math

PARAMS = {'above': 9.48, 'below': 10.64, 'gap': 51}
ANSWER = 20
TOL = 0.05
VARIANTS = [{'gap': 25.5}, {'above': 10.64, 'gap': 24.8}, {'above': 40.52, 'gap': 30}]
TABLE = {0.24: 0.0948, 0.27: 0.1064, 1.24: 0.3936, 1.31: 0.4052}


def solve(above, below, gap):
    z = lambda pct: next(z for z, area in TABLE.items() if abs(0.5 - pct / 100 - area) < 1e-6)
    return gap / (z(above) + z(below))


def check(above, below, gap):
    def z(pct):                                          # with pct per cent beyond it
        lo, hi = 0.0, 6.0
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if 50 * math.erfc(m / math.sqrt(2)) > pct else (lo, m)
        return lo
    return gap / (z(above) + z(below))
