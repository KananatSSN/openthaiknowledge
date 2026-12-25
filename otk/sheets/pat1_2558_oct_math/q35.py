"""ข้อ 35 — L(n) = (log₂ a)/n², so 385/log₂ a = 77, log₂ a = 5 and a = 32.

There are N terms with sum ``total``. ``check`` finds a by bisection on the printed sum."""
import math
from fractions import Fraction

PARAMS = {'N': 10, 'total': 77}
ANSWER = 32
TOL = 1e-6
VARIANTS = [{'total': 55}, {'N': 4, 'total': 10}, {'N': 7, 'total': 35}]


def solve(N, total):
    return 2 ** Fraction(N * (N + 1) * (2 * N + 1), 6 * total)


def check(N, total):
    s = lambda a: sum(math.log(2 ** n) / math.log(a ** (1 / n)) for n in range(1, N + 1))
    lo, hi = 1.0001, 1e6
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if s(a) > total else (lo, a)
    return lo
