"""ข้อ 36 — the average of price relatives in 2546 is 111, so in 2545 it is 110 and a/2000 = 3.30 − 1.20 − 1.00.

``check`` tries every whole a."""
from fractions import Fraction as F

PARAMS = {'base': (2000, 1500, 1250), 'mid': (1800, 1250), 'last': (2360, 1875, 1125), 'more': 1}
ANSWER = 2200
VARIANTS = [{'more': 2}, {'last': (2400, 1875, 1125)}]


def solve(base=(2000, 1500, 1250), mid=(1800, 1250), last=(2360, 1875, 1125), more=1):
    now = sum(F(p, b) for p, b in zip(last, base))
    return base[0] * (now - F(3 * more, 100) - sum(F(p, b) for p, b in zip(mid, base[1:])))


def check(base=(2000, 1500, 1250), mid=(1800, 1250), last=(2360, 1875, 1125), more=1):
    def index(prices):
        return F(100, 3) * sum(F(p, b) for p, b in zip(prices, base))
    return next(a for a in range(1, 9999) if index(last) - index((a, *mid)) == more)
