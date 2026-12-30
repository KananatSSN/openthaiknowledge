"""ข้อ 23 — (1 + p/100)(1 − q/100) = 2 gives p = 100(100 + q)/(100 − q).

``check`` tests the options for several q; times is the 2."""
from fractions import Fraction

PARAMS = {'times': 2}
ANSWER = (5,)
VARIANTS = [{'times': 1}]


def solve(times=2):
    # p = 100(100(times − 1) + q)/(100 − q) has the form of the last option only for times = 2
    return (5,) if times == 2 else ()


def check(times=2):
    good = {1, 2, 3, 4, 5}
    for q in (10, 20, 50):
        options = (100 + q, 100 - q, Fraction(100 - q, 100 + q), Fraction(100 + q, 100 - q), Fraction(100 * (100 + q), 100 - q))
        good &= {k for k, p in enumerate(options, 1) if (100 + p) * (100 - q) == 10000 * times}
    return tuple(sorted(good))

