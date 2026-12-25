"""ข้อ 41 — 88.49 is z = 1.2 in mathematics: 63 + 6 = 69. In English z = (69 − 72)/3 = −1: 50 − 34.13 = 15.87.

Table, as printed: z 0.9, 1.0, 1.1, 1.2, 1.3 with areas 0.3159, 0.3413, 0.3643, 0.3849, 0.4032. ``maths`` and ``english`` are
(mean, s.d.). ``check`` uses the error function, so it agrees to about 2 decimals."""
import math

PARAMS = {'maths': (63, 5), 'english': (72, 3), 'pct': 88.49}
ANSWER = 15.87
TOL = 0.02
VARIANTS = [{'english': (75, 5)}, {'english': (66, 3)}, {'pct': 81.59, 'english': (72, 5)}]
TABLE = {0.9: 0.3159, 1.0: 0.3413, 1.1: 0.3643, 1.2: 0.3849, 1.3: 0.4032}


def solve(maths, english, pct):
    z = next(z for z, area in TABLE.items() if abs(pct / 100 - 0.5 - area) < 1e-6)
    e = (maths[0] + z * maths[1] - english[0]) / english[1]
    return 50 + math.copysign(100 * TABLE[round(abs(e), 1)], e)


def check(maths, english, pct):
    below = lambda x, m, s: 50 * (1 + math.erf((x - m) / s / math.sqrt(2)))
    lo, hi = 0.0, 200.0
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if below(x, *maths) < pct else (lo, x)
    return below(lo, *english)
