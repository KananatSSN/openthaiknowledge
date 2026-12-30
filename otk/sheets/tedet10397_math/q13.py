"""ข้อ 13 — 5.5 million more every year. The answer is the option number.

``check`` goes year by year in hundreds of thousands."""
from fractions import Fraction
from math import floor

PARAMS = {'o': [2566, 2567, 2568, 2569, 2570]}
ANSWER = 2
VARIANTS = [{'o': [2567, 2568, 2569, 2570, 2566]}]


def solve(o=[2566, 2567, 2568, 2569, 2570]):
    step = Fraction(80 - 25, 2563 - 2553)
    return o.index(2563 + floor((100 - 80) / step) + 1) + 1


def check(o=[2566, 2567, 2568, 2569, 2570]):
    money, year = 800, 2563
    while money <= 1000:
        money += 55
        year += 1
    return next(k for k, x in enumerate(o, 1) if x == year)

