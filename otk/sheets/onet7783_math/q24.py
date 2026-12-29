"""ข้อ 24 — The means are 16.2/0.081 = 200 and 11.2/0.064 = 175 per barber: 4 · 25 = 100 customers.

``check`` finds each total as the one that gives the coefficient."""
from fractions import Fraction

PARAMS = {'barbers': 4, 'april': (1620, 81), 'september': (1120, 64)}
ANSWER = 100
VARIANTS = [{'barbers': 6}, {'september': (1280, 80)}, {'april': (1800, 60)}]


def solve(barbers=4, april=(1620, 81), september=(1120, 64)):
    # pairs hold 100·s and 1000·CV
    first, second = (Fraction(s, 100) / Fraction(cv, 1000) for s, cv in (april, september))
    return barbers * (first - second)


def check(barbers=4, april=(1620, 81), september=(1120, 64)):
    def total(s, cv):
        return next(t for t in range(1, 10000) if 10 * s * barbers == cv * t)
    return total(*april) - total(*september)
