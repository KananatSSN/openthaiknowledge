"""ข้อ 1.12 — 250 T-shirts and 250 skirts cost 26250 and sell for 78750: a profit of 52500, 200% of cost.

The answer is the profit percentage. ``check`` adds item by item."""

from fractions import Fraction

PARAMS = {'items': ((25, 100), (80, 215)), 'k': 250}
ANSWER = 200
VARIANTS = [{'items': ((25, 100), (80, 200))}, {'k': 100}, {'items': ((35, 150), (60, 200))}]


def solve(items=((25, 100), (80, 215)), k=250):
    c = sum(a for a, b in items) * k
    r = sum(b for a, b in items) * k
    v = Fraction(100 * (r - c), c)
    return int(v) if v.denominator == 1 else float(v)


def check(items=((25, 100), (80, 215)), k=250):
    c = r = 0
    for a, b in items:
        for _ in range(k):
            c += a
            r += b
    v = 100 * (r - c) / c
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
