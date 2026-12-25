"""ข้อ 23 — boys: s = 4 and mean 25; girls: mean (1230 − 750)/20 = 24 and s = 3. (a − 24)/3 = (a − 25)/4 gives a = 21, b = −1.

``mean`` is the 24.6. The answer is (a, b). ``check`` finds a by bisection."""
from fractions import Fraction

PARAMS = {'mean': Fraction(123, 5)}
ANSWER = (21, -1)
VARIANTS = [{'mean': Fraction(119, 5)}, {'mean': Fraction(127, 5)}, {'mean': 27}]


def solve(mean):
    girls = (50 * mean - 750) / Fraction(20)
    s = girls / 8
    a = (4 * girls - 25 * s) / (4 - s)
    return a, (a - 25) / 4


def check(mean):
    boys = 4 / 0.16
    girls = (50 * float(mean) - 30 * boys) / 20
    s = 0.125 * girls
    gap = lambda a: (a - girls) / s - (a - boys) / 4
    up = gap(1000) > gap(-1000)
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if (gap(a) < 0) == up else (lo, a)
    return lo, (lo - boys) / 4
