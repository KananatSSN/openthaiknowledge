"""ข้อ 29 — f = a(x³ − 3x) + 2 with 2 + 2a = 3(2 − 2a), so a = 1/2 and f(4) = 28.

``check`` tries a in eighths and scans for the turning values."""
from fractions import Fraction as F

PARAMS = {'times': 3, 'at': 4}
ANSWER = 28
VARIANTS = [{'at': 2}, {'times': 7}]


def solve(times=3, at=4):
    a = F(times - 1, times + 1)
    return a * (at ** 3 - 3 * at) + 2


def check(times=3, at=4):
    for k in range(1, 80):
        def f(x, a=F(k, 8)):
            return a * (x ** 3 - 3 * x) + 2
        xs = [F(i, 4) for i in range(-8, 9)]
        high = [f(x) for x in xs if f(x - F(1, 8)) < f(x) > f(x + F(1, 8))]
        low = [f(x) for x in xs if f(x - F(1, 8)) > f(x) < f(x + F(1, 8))]
        if len(high) == len(low) == 1 and high[0] == times * low[0]:
            return f(at)
