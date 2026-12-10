"""ข้อ 5 — with L = log₃ log₃ x: log₂₇ log₃ x = L/3 and log₃ log₂₇ x = L − 1, so (4/3)L = 8, L = 6, log₃ x = 729 and
log_x 27 = 3/729 = 1/3⁵.

The answer is log_x 27. ``check`` bisects on t = log₃ x."""

from fractions import Fraction

PARAMS = {'rhs': 7}
ANSWER = 1 / 3 ** 5
VARIANTS = [{'rhs': 3}, {'rhs': 11}, {'rhs': 15}]
TOL = 1e-12


def solve(rhs=7):
    L = Fraction(3 * (rhs + 1), 4)
    t = 3 ** float(L)
    return 3 / t


def check(rhs=7):
    import math
    f = lambda t: math.log(t, 27) + math.log(t / 3, 3) - rhs   # t = log₃ x
    lo, hi = 3.0001, 1e12
    for _ in range(400):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return 3 / lo
