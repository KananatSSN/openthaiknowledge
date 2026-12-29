"""ข้อ 8 — the 2543 prices are 9,180, 20,600 and 38,500; the relatives 1.05, 1.03 and 1.01 average 1.03.

``check`` divides the two sets of relatives with base 2542."""
from fractions import Fraction as F

PARAMS = {'last': (9639, 21218, 38885), 'first': (9000, 20000, 35000), 'rel': (102, 103, 110)}
ANSWER = 1.03
VARIANTS = [{'last': (9180, 20600, 38500)}, {'last': (10098, 21218, 38885)}]


def solve(last=(9639, 21218, 38885), first=(9000, 20000, 35000), rel=(102, 103, 110)):
    return sum(F(p) / (q * F(r, 100)) for p, q, r in zip(last, first, rel)) / 3


def check(last=(9639, 21218, 38885), first=(9000, 20000, 35000), rel=(102, 103, 110)):
    return sum(F(p, q) / F(r, 100) for p, q, r in zip(last, first, rel)) / 3
