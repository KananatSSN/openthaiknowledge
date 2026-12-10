"""ข้อ 2.9 — 1300 + 30 × 30 + 21(n − 30) = 4636 gives n − 30 = 116: 146 washes.

The answer is the washes. ``check`` adds wash by wash."""

from fractions import Fraction

PARAMS = {'fee': 1300, 'price': 30, 'first': 30, 'off': 30, 'total': 4636}
ANSWER = 146
VARIANTS = [{'total': 2830}, {'off': 20, 'total': 3880}, {'fee': 1000, 'total': 4336}]


def solve(fee=1300, price=30, first=30, off=30, total=4636):
    disc = Fraction(price * (100 - off), 100)
    v = first + (total - fee - price * first) / disc
    return int(v) if v.denominator == 1 else float(v)


def check(fee=1300, price=30, first=30, off=30, total=4636):
    cost, n = fee, 0
    while cost < total:
        n += 1
        cost += price if n <= first else price * (100 - off) / 100
    return n if abs(cost - total) < 1e-9 else None
