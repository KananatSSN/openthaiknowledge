"""ข้อ 19 — income rises 800 per 10,000 of sales: 11,000 + 0.08s = 25,000 gives s = 175,000.

The answer is the sales for the wanted income. ``solve`` fits the line through two table rows; ``check``
bisects on the line through the last two rows."""

from fractions import Fraction

PARAMS = {'table': ((0, 11000), (10000, 11800), (20000, 12600), (30000, 13400)), 'want': 25000}
ANSWER = 175000
VARIANTS = [{'want': 15000}, {'table': ((0, 8000), (5000, 8500), (10000, 9000)), 'want': 20000},
            {'table': ((1000, 9100), (2000, 9200)), 'want': 10000}]


def solve(table=PARAMS['table'], want=25000):
    (x0, y0), (x1, y1) = table[0], table[1]
    m = Fraction(y1 - y0, x1 - x0)
    return x0 + (want - y0) / m


def check(table=PARAMS['table'], want=25000):
    (x0, y0), (x1, y1) = table[-2], table[-1]
    f = lambda s: y0 + (y1 - y0) * (s - x0) / (x1 - x0)
    assert all(abs(f(x) - y) < 1e-9 for x, y in table)
    lo, hi = -1e9, 1e9
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < want else (lo, mid)
    return round(lo, 6)
