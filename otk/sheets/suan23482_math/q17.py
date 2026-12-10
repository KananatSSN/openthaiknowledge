"""ข้อ 17 — together the pipes fill 2/7 + 1/4 = 15/28 a minute, so 3/4 takes 21/15 = 1 2/5 minutes.

The answer is the minutes. ``check`` fills in small time steps."""

from fractions import Fraction

PARAMS = {'t1': (7, 2), 't2': 4, 'f': (3, 4)}
ANSWER = 1.4
VARIANTS = [{'t2': 6}, {'f': (1, 2)}, {'t1': (5, 1)}]
TOL = 1e-9


def solve(t1=(7, 2), t2=4, f=(3, 4)):
    rate = 1 / Fraction(*t1) + Fraction(1, t2)
    return float(Fraction(*f) / rate)


def check(t1=(7, 2), t2=4, f=(3, 4)):
    rate = 1 / (t1[0] / t1[1]) + 1 / t2
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * rate < f[0] / f[1] else (lo, m)
    return lo
